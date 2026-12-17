import unittest
from model import encode,prefix,exact
class Tests(unittest.TestCase):
 def test_vectors(self):
  for n,h in [(0,'00'),(63,'fc'),(64,'0101'),(16383,'fdff'),(16384,'02000100'),(1<<30,'0300000040'),((1<<32)-1,'03ffffffff')]:self.assertEqual(encode(n).hex(),h);self.assertEqual(exact(bytes.fromhex(h)),n)
 def test_many_roundtrips(self):
  for n in list(range(2048))+[2**k+d for k in range(11,32) for d in [-1,0,1]]:self.assertEqual(exact(encode(n)),n)
 def test_truncation(self):
  for n in [64,16384,1<<30]:
   raw=encode(n)
   for k in range(len(raw)):
    with self.assertRaises(ValueError):exact(raw[:k])
 def test_minimality(self):
  for raw in [b'\x01\0',b'\x02\0\0\0',b'\x03\0\0\0\0']:
   with self.assertRaises(ValueError):exact(raw)
 def test_negative_control(self):self.assertEqual(prefix(b'\x01\0',canonical=False),(0,2))
 def test_envelope(self):self.assertEqual(prefix(b'\x04tail'),(1,1));self.assertRaises(ValueError,exact,b'\x04tail')
 def test_mode_width(self):self.assertRaises(ValueError,prefix,b'\x07'+bytes(5))
 def test_input_range(self):
  for n in [-1,1<<32,True,1.5]:self.assertRaises(ValueError,encode,n)
