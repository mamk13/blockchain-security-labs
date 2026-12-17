import unittest,itertools
from hashlib import sha256
from model import encode,decode,root
class Tests(unittest.TestCase):
 def test_empty(self):self.assertEqual(encode([],64),b'\x01');self.assertEqual(decode(b'\x01',64),())
 def test_fixture(self):self.assertEqual(encode([True,False,True],64),b'\x0d');self.assertEqual(root([True,False,True],64),sha256(b'\x05'+bytes(31)+b'\x03'+bytes(31)).digest())
 def test_byte_boundary(self):self.assertEqual(encode([False]*8,64),b'\0\x01');self.assertEqual(len(decode(b'\0\x01',64)),8)
 def test_all_small_patterns(self):
  for n in range(9):
   for bits in itertools.product([False,True],repeat=n):self.assertEqual(decode(encode(bits,64),64),bits)
 def test_negative_control(self):self.assertNotEqual(root([False],64),root([False],64,include_delimiter=True))
 def test_length_not_padding(self):self.assertNotEqual(root([],64),root([False],64))
 def test_malformed(self):
  for v in [b'',b'\0',b'\x01\0',bytes(10)]:
   with self.assertRaises(ValueError):decode(v,64)
 def test_limits_and_types(self):
  for bits,limit in [([False]*65,64),([1],64),([],0),([],True)]:
   with self.assertRaises(ValueError):encode(bits,limit)
  with self.assertRaises(ValueError):decode(b'\x80',6)
