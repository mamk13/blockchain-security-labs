import itertools,unittest
from model import admit,gas_used
class Tests(unittest.TestCase):
 def test_empty(self):self.assertEqual(gas_used(b'',21000,0),21000)
 def test_zero_and_nonzero_tokens(self):
  p=admit(b'\x00\x01',21100);self.assertEqual((p.tokens,p.intrinsic,p.floor),(5,21020,21050))
 def test_equal_length_different_cost(self):self.assertEqual((admit(b'\0'*100,30000).floor,admit(b'x'*100,30000).floor),(22000,25000))
 def test_floor_admission_not_old_intrinsic(self):
  with self.assertRaises(ValueError):admit(b'x'*100,22600)
  self.assertEqual(admit(b'x'*100,22600,vulnerable=True).required,22600)
 def test_exact_admission(self):self.assertEqual(admit(b'x'*100,25000).required,25000)
 def test_floor_is_max_not_addition(self):self.assertEqual(gas_used(b'x'*100,30000,1000),25000)
 def test_execution_dominates(self):self.assertEqual(gas_used(b'x'*100,30000,5000),27600)
 def test_refund_adjusted_fixture_still_floored(self):
  self.assertEqual(gas_used(b'x'*100,30000,0),25000);self.assertEqual(gas_used(b'x'*100,30000,0,vulnerable=True),22600)
 def test_limit_not_estimate(self):
  with self.assertRaises(ValueError):gas_used(b'x'*100,25000,3000)
 def test_input_boundaries(self):
  for n in (-1,True,1.5):
   with self.assertRaises(ValueError):admit(b'',n)
   with self.assertRaises(ValueError):gas_used(b'',30000,n)
  with self.assertRaises(ValueError):admit(bytearray(),21000)
 def test_small_domain_oracle(self):
  for n in range(7):
   for values in itertools.product((0,1),repeat=n):
    data=bytes(values);tokens=data.count(0)+4*(len(data)-data.count(0))
    for net in (0,1,6*tokens,6*tokens+1):
     self.assertEqual(gas_used(data,100000,net),21000+max(4*tokens+net,10*tokens))
if __name__=='__main__':unittest.main()
