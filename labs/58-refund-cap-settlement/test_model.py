import unittest
from model import settle,can_execute
class Tests(unittest.TestCase):
 def test_cap(self):self.assertEqual(settle(100000,50000,19900).applied,10000)
 def test_old_half_negative_control(self):self.assertEqual(settle(100000,50000,19900,vulnerable=True).applied,19900)
 def test_small_counter(self):self.assertEqual(settle(60000,50000,3).charged,49997)
 def test_floor_division(self):self.assertEqual(settle(50004,50004,99999).applied,10000)
 def test_unused_is_not_refund(self):
  b=settle(100000,50000,19900);self.assertEqual((b.unused,b.applied,b.released_units),(50000,10000,60000))
 def test_refund_cannot_run_operation(self):
  self.assertFalse(can_execute(100,101,5000));self.assertTrue(can_execute(100,101,5000,vulnerable=True))
 def test_exact_execution_boundary(self):self.assertTrue(can_execute(100,100,0))
 def test_invalid_values(self):
  for n in (-1,True,1.5):
   for args in ((n,0,0),(1,n,0),(1,0,n)):
    with self.assertRaises(ValueError):settle(*args)
 def test_gross_over_limit(self):
  with self.assertRaises(ValueError):settle(9,10,1000)
 def test_small_domain_conservation(self):
  for limit in range(31):
   for gross in range(limit+1):
    for counter in range(31):
     b=settle(limit,gross,counter)
     self.assertEqual(b.charged+b.released_units,limit)
     self.assertLessEqual(b.applied,counter);self.assertLessEqual(5*b.applied,gross)
     self.assertEqual(b.applied,min(counter,gross//5))
if __name__=='__main__':unittest.main()
