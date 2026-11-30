import unittest
from model import *
class TestRuntime(unittest.TestCase):
    def test_empty_runtime(self):
        r={};self.assertEqual(admit(100,b'',0,r,'new'),0);self.assertEqual(r,{'new':b''})
    def test_exact_limit(self): self.assertEqual(admit(1,b'\0'*MAX_CODE,200*MAX_CODE,{},'new'),0)
    def test_oversize_rejected(self):
        r={'old':b'old'}
        with self.assertRaises(ValueError): admit(1,b'\0'*(MAX_CODE+1),10000000,r,'new')
        self.assertEqual(r,{'old':b'old'})
    def test_unsafe_checks_wrong_artifact(self):
        r={};admit(1,b'\0'*(MAX_CODE+1),10000000,r,'new',unsafe=True);self.assertIn('new',r)
    def test_large_init_small_runtime(self): self.assertEqual(admit(49152,b'\0',200,{},'new'),0)
    def test_ef_prefix(self):
        for code in (b'\xef',b'\xef\0',b'\xef'*32):
            with self.assertRaises(ValueError): admit(10,code,100000,{},'new')
    def test_nonprefix_ef_allowed(self): self.assertEqual(admit(10,b'\0\xef',400,{},'new'),0)
    def test_fe_prefix_is_admitted_not_executed(self): self.assertEqual(admit(10,b'\xfe',200,{},'new'),0)
    def test_unsafe_publishes_before_deposit_check(self):
        r={}
        with self.assertRaises(MemoryError): admit(1,b'abc',599,r,'new',unsafe=True)
        self.assertEqual(r,{'new':b'abc'})
    def test_shortfall_preserves_registry(self):
        r={'old':b'old'}
        with self.assertRaises(MemoryError): admit(10,b'abc',599,r,'new')
        self.assertEqual(r,{'old':b'old'})
    def test_all_first_bytes(self):
        for first in range(256):
            r={}
            if first==239:
                with self.assertRaises(ValueError): admit(1,bytes([first]),200,r,'new')
            else: self.assertEqual(admit(1,bytes([first]),200,r,'new'),0)
    def test_existing_registry_entry_unchanged(self):
        r={'new':b'old'}
        with self.assertRaises(ValueError): admit(1,b'abc',10000,r,'new')
        self.assertEqual(r,{'new':b'old'})
