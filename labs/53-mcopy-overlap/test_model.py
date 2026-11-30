import unittest
from model import *
class TestCopy(unittest.TestCase):
    def setUp(self): self.m=bytes(range(32))
    def test_right_overlap(self):
        got,_=mcopy(self.m,1,0,8,100);self.assertEqual(got[:9],bytes([0,0,1,2,3,4,5,6,7]))
    def test_unsafe_right_overlap(self):
        got,_=mcopy(self.m,1,0,8,100,unsafe=True);self.assertEqual(got[:9],bytes(9))
    def test_left_overlap(self):
        got,_=mcopy(self.m,0,1,8,100);self.assertEqual(got[:9],bytes([1,2,3,4,5,6,7,8,8]))
    def test_zero_length_huge_offsets(self): self.assertEqual(mcopy(self.m,U256,U256,0,3),(self.m,0))
    def test_source_expands(self):
        got,left=mcopy(self.m,0,64,1,12);self.assertEqual(len(got),96);self.assertEqual(got[0],0);self.assertEqual(left,0)
    def test_destination_expands(self):
        got,left=mcopy(self.m,32,0,1,9);self.assertEqual(len(got),64);self.assertEqual(got[32],0);self.assertEqual(left,0)
    def test_exact_gas_and_shortfall(self):
        self.assertEqual(mcopy(self.m,0,0,32,6)[1],0)
        with self.assertRaises(MemoryError): mcopy(self.m,0,0,32,5)
    def test_model_capacity(self):
        with self.assertRaises(ValueError): mcopy(self.m,4096,0,1,100000)
    def test_inputs_and_fixture_unchanged(self):
        for n in (-1,True,U256+1):
            with self.assertRaises(ValueError): mcopy(self.m,n,0,1,100)
        self.assertEqual(self.m,bytes(range(32)))
    def test_small_domain_snapshot_oracle(self):
        for dst in range(9):
            for src in range(9):
                for n in range(9):
                    want=bytearray(self.m);want[dst:dst+n]=self.m[src:src+n]
                    self.assertEqual(mcopy(self.m,dst,src,n,100)[0],bytes(want))
