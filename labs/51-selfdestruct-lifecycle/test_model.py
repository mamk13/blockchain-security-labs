import unittest
from copy import deepcopy
from model import *
class TestDestruct(unittest.TestCase):
    def world(self,fresh=False): return World({'a':Account(7,1,b'code',{'x':3},'tx' if fresh else 'old')})
    def test_old_keeps_identity(self):
        w=self.world();w.destroy('a','b','tx');w.finish();self.assertEqual(w.accounts['a'].code,b'code');self.assertEqual(w.accounts['a'].storage,{'x':3});self.assertEqual(w.accounts['a'].nonce,1)
    def test_old_transfers(self):
        w=self.world();w.destroy('a','b','tx');self.assertEqual(w.accounts['a'].balance,0);self.assertEqual(w.accounts['b'].balance,7)
    def test_old_self_no_burn(self):
        w=self.world();w.destroy('a','a','tx');w.finish();self.assertEqual(w.accounts['a'].balance,7);self.assertEqual(w.burned,0)
    def test_fresh_self_burn(self):
        w=self.world(True);w.destroy('a','a','tx');self.assertEqual(w.burned,7);w.finish();self.assertNotIn('a',w.accounts)
    def test_fresh_deletion_is_deferred(self):
        w=self.world(True);w.destroy('a','b','tx');self.assertEqual(w.accounts['a'].code,b'code');self.assertEqual(w.accounts['a'].nonce,1);w.finish();self.assertNotIn('a',w.accounts)
    def test_unsafe_old_deletion(self):
        w=self.world();w.destroy('a','b','tx',unsafe=True);w.finish();self.assertNotIn('a',w.accounts)
    def test_multiple_transfers_no_double_credit(self):
        w=self.world();w.destroy('a','b','tx');w.destroy('a','b','tx');self.assertEqual(w.accounts['b'].balance,7)
    def test_zero_balance_still_deletes_fresh(self):
        w=self.world(True);w.accounts['a'].balance=0;w.destroy('a','b','tx');w.finish();self.assertNotIn('a',w.accounts)
    def test_rejected_missing_unchanged(self):
        w=self.world();before=deepcopy(w.__dict__)
        with self.assertRaises(ValueError):w.destroy('missing','b','tx')
        self.assertEqual(w.__dict__,before)
    def test_small_domain_conservation(self):
        for fresh in [False,True]:
            for self_target in [False,True]:
                for n in range(16):
                    w=self.world(fresh);w.accounts['a'].balance=n;w.destroy('a','a' if self_target else 'b','tx');w.finish()
                    self.assertEqual(sum(a.balance for a in w.accounts.values())+w.burned,n)
