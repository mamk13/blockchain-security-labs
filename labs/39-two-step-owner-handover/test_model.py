import itertools
import unittest
from model import Handover, Immediate

class HandoverTests(unittest.TestCase):
    def test_wrong_candidate_negative_control(self):
        bad, good = Immediate('Alice'), Handover('Alice')
        bad.nominate('Alice', 'Typo')
        good.nominate('Alice', 'Typo')
        with self.assertRaises(ValueError):
            bad.set_limit('Alice', 20)
        good.set_limit('Alice', 20)
        self.assertEqual(good.owner, 'Alice')

    def test_pending_has_no_authority(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Bob')
        with self.assertRaises(ValueError):
            h.set_limit('Bob', 20)
        self.assertEqual(h.limit, 10)

    def test_accept_changes_authority_and_clears_pending(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Bob')
        h.accept('Bob')
        h.set_limit('Bob', 20)
        with self.assertRaises(ValueError):
            h.set_limit('Alice', 30)
        self.assertEqual((h.owner, h.pending, h.limit), ('Bob', None, 20))

    def test_replaced_nominee_cannot_accept(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Bob')
        h.nominate('Alice', 'Carol')
        with self.assertRaises(ValueError):
            h.accept('Bob')
        h.accept('Carol')
        self.assertEqual(h.owner, 'Carol')

    def test_cancellation(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Bob')
        h.nominate('Alice', None)
        with self.assertRaises(ValueError):
            h.accept('Bob')
        self.assertEqual(h.owner, 'Alice')

    def test_accept_cannot_repeat(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Bob')
        h.accept('Bob')
        with self.assertRaises(ValueError):
            h.accept('Bob')

    def test_unauthorized_nomination_preserves_state(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Bob')
        before = vars(h).copy()
        with self.assertRaises(ValueError):
            h.nominate('Bob', 'Carol')
        self.assertEqual(vars(h), before)

    def test_invalid_inputs_preserve_state(self):
        h = Handover('Alice')
        for candidate in ('', 1, True):
            before = vars(h).copy()
            with self.assertRaises(ValueError):
                h.nominate('Alice', candidate)
            self.assertEqual(vars(h), before)
        with self.assertRaises(ValueError):
            h.accept(None)
        with self.assertRaises(ValueError):
            h.set_limit('Alice', 101)

    def test_self_nomination(self):
        h = Handover('Alice')
        h.nominate('Alice', 'Alice')
        h.accept('Alice')
        self.assertEqual((h.owner, h.pending), ('Alice', None))

    def test_short_sequences_against_transition_specification(self):
        actions = [('nominate', a, b) for a in ('A', 'B') for b in ('A', 'B', None)]
        actions += [('accept', a, None) for a in ('A', 'B')]
        for sequence in itertools.product(actions, repeat=3):
            h = Handover('A')
            owner, pending = 'A', None
            for method, caller, candidate in sequence:
                before = vars(h).copy()
                allowed = caller == (owner if method == 'nominate' else pending)
                try:
                    if method == 'nominate':
                        h.nominate(caller, candidate)
                    else:
                        h.accept(caller)
                except ValueError:
                    self.assertFalse(allowed)
                    self.assertEqual(vars(h), before)
                else:
                    self.assertTrue(allowed)
                    if method == 'nominate':
                        pending = candidate
                    else:
                        owner, pending = caller, None
                self.assertEqual((h.owner, h.pending), (owner, pending))

if __name__ == '__main__':
    unittest.main()
