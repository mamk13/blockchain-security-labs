import unittest
from model import settle, GAS_PER_BLOB as G

def run(**changes):
    a=dict(balance=10**9,value=30,limit=100,used=60,cap=20,tip=2,base=10,count=2,blob_cap=8,blob_base=3)
    a.update(changes); return settle(**a)

class Tests(unittest.TestCase):
    def test_negative_control_forgets_blob_affordability(self):
        s=run(balance=3000,vulnerable=True); self.assertLess(s.remaining,0)
    def test_combined_affordability(self):
        with self.assertRaises(ValueError): run(balance=3000)
    def test_blob_cap_checked_independently(self):
        with self.assertRaises(ValueError): run(blob_cap=2)
    def test_negative_control_refunds_failed_blob(self):
        self.assertEqual(run(success=False,vulnerable=True).blob_charge,0)
        self.assertEqual(run(success=False).blob_charge,2*G*3)
    def test_caps_are_not_prices(self):
        a=run(); self.assertEqual(a.maximum,2000+2*G*8); self.assertEqual(a.blob_charge,2*G*3)
    def test_blob_fee_has_no_priority_component(self):
        self.assertEqual(run(tip=0).blob_charge,run(tip=10).blob_charge)
    def test_failure_restores_value_not_fees(self):
        a=run(); b=run(success=False); self.assertEqual(b.remaining-a.remaining,30)
        self.assertEqual((a.execution_charge,a.blob_charge),(b.execution_charge,b.blob_charge))
    def test_count_policy_is_explicit(self):
        for n in (0,7):
            with self.assertRaises(ValueError): run(count=n)
        self.assertEqual(run(count=7,max_blobs=9).blob_charge,7*G*3)
    def test_exact_maximum_balance_and_one_less(self):
        maximum=run().maximum+30
        self.assertGreaterEqual(run(balance=maximum).remaining,0)
        with self.assertRaises(ValueError): run(balance=maximum-1)
    def test_matrix(self):
        for n in range(1,7):
            for blob_base in range(5):
                for used in (0,1,60,100):
                    for success in (False,True):
                        a=run(count=n,blob_base=blob_base,success=success,used=used)
                        self.assertEqual(10**9-a.remaining,a.execution_charge+a.blob_charge+(30 if success else 0))
                        self.assertLessEqual(a.execution_charge+a.blob_charge,a.maximum)
    def test_malformed_fixture(self):
        for args in ({'count':True},{'blob_base':-1},{'used':101},{'cap':9},{'tip':21}):
            with self.assertRaises(ValueError): run(**args)

if __name__=='__main__': unittest.main()
