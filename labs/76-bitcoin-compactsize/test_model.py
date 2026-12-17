import unittest
from model import encode,prefix,admit_count
class Tests(unittest.TestCase):
 def test_vectors(self):
  for n,h in [(0,'00'),(252,'fc'),(253,'fdfd00'),(65535,'fdffff'),(65536,'fe00000100'),(1<<32,'ff0000000001000000')]:self.assertEqual(encode(n).hex(),h);self.assertEqual(prefix(bytes.fromhex(h)),(n,len(bytes.fromhex(h))))
 def test_many_roundtrips(self):
  for n in list(range(1024))+[2**k+d for k in range(10,64) for d in [-1,0,1]]:self.assertEqual(prefix(encode(n)),(n,len(encode(n))))
 def test_truncation(self):
  for n in [253,65536,1<<32]:
   for k in range(len(encode(n))):self.assertRaises(ValueError,prefix,encode(n)[:k])
 def test_nonminimal(self):
  for raw in [bytes.fromhex('fd0100'),bytes.fromhex('feff000000'),bytes.fromhex('ffffffffff00000000')]:self.assertRaises(ValueError,prefix,raw)
 def test_negative_control(self):self.assertEqual(prefix(bytes.fromhex('fd0100'),canonical=False),(1,3))
 def test_cap(self):self.assertEqual(admit_count(encode(100),100),(100,1));self.assertRaises(ValueError,admit_count,encode(101),100)
 def test_prefix_remainder(self):self.assertEqual(prefix(b'\x01abc'),(1,1));self.assertEqual(admit_count(b'\x01abc',10),(1,1))
 def test_type_and_max(self):
  self.assertEqual(prefix(encode((1<<64)-1))[0],(1<<64)-1)
  for n in [-1,1<<64,True,1.2]:self.assertRaises(ValueError,encode,n)
  self.assertRaises(ValueError,admit_count,b'\0',True)
