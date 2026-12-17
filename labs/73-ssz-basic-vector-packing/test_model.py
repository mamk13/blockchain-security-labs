import unittest
from hashlib import sha256
from model import root
class Tests(unittest.TestCase):
 def test_single_chunk(self):self.assertEqual(root([1,258],2),bytes.fromhex('01000201')+bytes(28))
 def test_negative_control(self):self.assertNotEqual(root([1,2],2),root([1,2],2,pack=False))
 def test_sixteen_boundary(self):self.assertEqual(root([1]*16,16),b'\x01\0'*16)
 def test_seventeen_boundary(self):self.assertEqual(root([1]*17,17),sha256(b'\x01\0'*16+b'\x01\0'+bytes(30)).digest())
 def test_all_sizes(self):
  for n in range(1,65):
   raw=b''.join(i.to_bytes(2,'little') for i in range(n));width=32*(1<<((len(raw)+31)//32-1).bit_length());padded=raw.ljust(width,b'\0');row=[padded[i:i+32] for i in range(0,width,32)]
   while len(row)>1:row=[sha256(row[i]+row[i+1]).digest() for i in range(0,len(row),2)]
   self.assertEqual(root(range(n),n),row[0])
 def test_order(self):self.assertNotEqual(root([1,2],2),root([2,1],2))
 def test_type_and_range(self):
  for x in [-1,65536,True,1.0]:
   with self.assertRaises(ValueError):root([x],1)
 def test_exact_shape(self):
  for v,n in [([],0),([1],2),([1]*65,65),([1],True)]:
   with self.assertRaises(ValueError):root(v,n)
