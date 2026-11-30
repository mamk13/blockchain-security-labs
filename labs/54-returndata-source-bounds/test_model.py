import unittest
from model import *
class TestReturn(unittest.TestCase):
    def setUp(self): self.f=Frame();self.f.complete_call(b'abc');self.m=b'Z'*32
    def test_exact_interval(self): self.assertEqual(self.f.copy(self.m,1,0,3,6)[0][:5],b'ZabcZ')
    def test_zero_at_end(self): self.assertEqual(self.f.copy(self.m,U256,3,0,3),(self.m,0))
    def test_zero_past_end(self):
        with self.assertRaises(IndexError): self.f.copy(self.m,0,4,0,3)
    def test_overlong_source(self):
        with self.assertRaises(IndexError): self.f.copy(self.m,0,2,2,100)
    def test_unsafe_zero_fill(self): self.assertEqual(self.f.copy(self.m,0,2,2,100,unsafe=True)[0][:2],b'c\0')
    def test_subsequent_call_replaces(self):
        self.f.complete_call(b'x');self.assertEqual(self.f.data,b'x')
        with self.assertRaises(IndexError): self.f.copy(self.m,0,1,1,100)
    def test_failed_call_has_data(self):
        self.f.complete_call(b'why',success=False);self.assertEqual(self.f.copy(self.m,0,0,3,6)[0][:3],b'why')
    def test_creation_success_clears(self): self.f.complete_call(b'ignored',creation=True);self.assertEqual(self.f.data,b'')
    def test_empty_call_clears(self): self.f.complete_call(b'');self.assertEqual(self.f.data,b'')
    def test_gas_reject_preserves(self):
        with self.assertRaises(MemoryError): self.f.copy(self.m,32,0,3,8)
        self.assertEqual(self.m,b'Z'*32);self.assertEqual(self.f.data,b'abc')
    def test_subtraction_bound_oracle(self):
        for off in range(6):
            for n in range(6):
                if off+n<=3: self.assertEqual(self.f.copy(self.m,0,off,n,100)[0][:n],b'abc'[off:off+n])
                else:
                    with self.assertRaises(IndexError): self.f.copy(self.m,0,off,n,100)
