import copy
import itertools
import unittest
from model import Escrow, UnguardedBatch, BlanketPause

class PauseTests(unittest.TestCase):
    def test_unguarded_batch_negative_control(self):
        bad, good = UnguardedBatch(), Escrow()
        for e in (bad, good):
            e.pause('guardian')
        bad.batch_credit([('Alice', 5)])
        with self.assertRaises(ValueError):
            good.batch_credit([('Alice', 5)])
        self.assertEqual((bad.reserve, good.reserve), (85, 80))

    def test_blanket_pause_negative_control(self):
        bad, good = BlanketPause(), Escrow()
        for e in (bad, good):
            e.pause('guardian')
        with self.assertRaises(ValueError):
            bad.withdraw('Alice', 10)
        good.withdraw('Alice', 10)
        self.assertEqual(good.claims['Alice'], 40)

    def test_funding_paths_blocked_without_mutation(self):
        e = Escrow()
        e.pause('guardian')
        for action in (lambda: e.credit('Alice', 1), lambda: e.batch_credit([('Bob', 1)])):
            before = copy.deepcopy(vars(e))
            with self.assertRaises(ValueError):
                action()
            self.assertEqual(vars(e), before)

    def test_guardian_cannot_resume(self):
        e = Escrow()
        e.pause('guardian')
        with self.assertRaises(ValueError):
            e.resume('guardian')
        self.assertTrue(e.paused)

    def test_admin_resumes_and_funding_recovers(self):
        e = Escrow()
        e.pause('admin')
        e.resume('admin')
        e.batch_credit([('Alice', 4), ('Bob', 6)])
        self.assertEqual(e.reserve, 90)

    def test_unauthorized_controls_preserve_state(self):
        e = Escrow()
        for method in (e.pause, e.resume):
            before = copy.deepcopy(vars(e))
            with self.assertRaises(ValueError):
                method('Alice')
            self.assertEqual(vars(e), before)

    def test_failed_batch_is_all_or_nothing(self):
        e = Escrow()
        before = copy.deepcopy(vars(e))
        with self.assertRaises(ValueError):
            e.batch_credit([('Alice', 2), ('Bob', -1)])
        self.assertEqual(vars(e), before)

    def test_claim_cannot_be_replayed_or_redirected(self):
        e = Escrow()
        e.pause('guardian')
        e.withdraw('Alice', 50)
        for caller in ('Alice', 'Mallory'):
            before = copy.deepcopy(vars(e))
            with self.assertRaises(ValueError):
                e.withdraw(caller, 1)
            self.assertEqual(vars(e), before)
        self.assertEqual(e.paid, {'Alice': 50})

    def test_invalid_amounts(self):
        e = Escrow()
        for n in (0, -1, True, 1.5, 51):
            with self.assertRaises(ValueError):
                e.withdraw('Alice', n)
        self.assertEqual(e.reserve, 80)

    def test_conservation_across_short_sequences(self):
        actions = ['pause', 'resume', 'credit', 'batch', 'withdraw']
        for sequence in itertools.product(actions, repeat=4):
            e = Escrow()
            for action in sequence:
                before = copy.deepcopy(vars(e))
                try:
                    if action == 'pause': e.pause('guardian')
                    elif action == 'resume': e.resume('admin')
                    elif action == 'credit': e.credit('Alice', 3)
                    elif action == 'batch': e.batch_credit([('Bob', 2)])
                    else: e.withdraw('Alice', 7)
                except ValueError:
                    self.assertEqual(vars(e), before)
                self.assertEqual(e.reserve, sum(e.claims.values()))
                self.assertTrue(all(n >= 0 for n in e.claims.values()))

if __name__ == '__main__':
    unittest.main()
