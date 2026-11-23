import unittest
from model import settle

class Tests(unittest.TestCase):
    def test_negative_control_exceeds_cap(self):
        s=settle(10000,0,100,100,12,5,10,vulnerable=True); self.assertEqual(s.effective,15); self.assertLess(s.release,0)
    def test_priority_clipped(self):
        s=settle(10000,0,100,60,12,5,10); self.assertEqual((s.effective,s.burned,s.priority,s.release),(12,600,120,480))
    def test_cap_not_price(self):
        s=settle(10000,0,100,60,20,2,10); self.assertEqual(s.effective,12); self.assertEqual(s.release,1280)
    def test_failed_execution_still_pays(self):
        a=settle(10000,30,100,60,20,2,10,success=False); self.assertEqual(a.remaining,9280)
    def test_value_only_moves_on_success(self):
        a=settle(10000,30,100,60,20,2,10); self.assertEqual(a.remaining,9250)
    def test_affordability_uses_max_not_estimate(self):
        with self.assertRaises(ValueError): settle(1200,1,100,1,20,2,10)
    def test_base_above_cap(self):
        with self.assertRaises(ValueError): settle(10000,0,100,60,9,2,10)
    def test_tip_above_cap(self):
        with self.assertRaises(ValueError): settle(10000,0,100,60,12,13,10)
    def test_invalid_units_and_gas(self):
        for args in [(True,0,1,1,1,0,0),(100,0,1,2,1,0,0),(100,0,1,1,-1,0,0),(2**256,0,1,1,1,0,0)]:
            with self.assertRaises(ValueError): settle(*args)
    def test_small_fee_domain_conservation(self):
        for base in range(6):
            for cap in range(base,8):
                for tip in range(cap+1):
                    for used in range(5):
                        s=settle(1000,3,4,used,cap,tip,base)
                        self.assertLessEqual(s.effective,cap); self.assertGreaterEqual(s.release,0)
                        self.assertEqual(s.reserve-s.release,s.burned+s.priority)
                        self.assertEqual(1000-s.remaining,s.burned+s.priority+3)

if __name__=='__main__': unittest.main()
