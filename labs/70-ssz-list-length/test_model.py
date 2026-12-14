import unittest
from hashlib import sha256
from model import list_root,data_root,ZERO
A=b'a'*32;B=b'b'*32
class TestList(unittest.TestCase):
    def test_manual_singleton(self):
        self.assertEqual(list_root([A],1),sha256(A+b'\x01'+bytes(31)).digest())
    def test_empty_manual(self):self.assertEqual(list_root([],1),sha256(bytes(64)).digest())
    def test_trailing_zero_negative_control(self):
        self.assertEqual(list_root([A],4,mix_length=False),list_root([A,ZERO],4,mix_length=False))
        self.assertNotEqual(list_root([A],4),list_root([A,ZERO],4))
    def test_empty_not_one_zero(self):self.assertNotEqual(list_root([],4),list_root([ZERO],4))
    def test_schema_capacity(self):
        self.assertEqual(list_root([A],3),list_root([A],4))
        self.assertNotEqual(list_root([A],2),list_root([A],4))
    def test_over_limit(self):
        with self.assertRaises(ValueError):list_root([A]*4,3)
    def test_bad_width(self):
        for v in [b'',b'a'*31,b'a'*33,bytearray(A)]:
            with self.assertRaises(ValueError):list_root([v],4)
    def test_order(self):self.assertNotEqual(list_root([A,B],2),list_root([B,A],2))
    def test_limits(self):
        for n in [0,-1,True,65]:
            with self.assertRaises(ValueError):list_root([],n)
    def test_all_zero_lengths(self):
        for limit in range(1,33):
            roots=[list_root([ZERO]*n,limit) for n in range(limit+1)]
            self.assertEqual(len(set(roots)),limit+1)
            self.assertEqual(len({data_root([ZERO]*n,limit) for n in range(limit+1)}),1)
