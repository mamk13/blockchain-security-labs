import unittest
from copy import deepcopy
from model import *
class TestCreate(unittest.TestCase):
    def test_absent(self):
        s={};create(s,'x',3);self.assertEqual(s['x'],Slot(1,b'fixture-runtime',3))
    def test_prefund(self):
        s={'x':Slot(balance=5)};create(s,'x',3);self.assertEqual(s['x'].balance,8)
    def test_unsafe_prefund_rejection(self):
        with self.assertRaises(ValueError): create({'x':Slot(balance=5)},'x',0,unsafe=True)
    def test_nonce_blocks_even_no_code(self):
        with self.assertRaises(ValueError):create({'x':Slot(nonce=1)},'x',0)
    def test_code_blocks_even_no_nonce(self):
        with self.assertRaises(ValueError):create({'x':Slot(code=b'c')},'x',0)
    def test_recursive_same_destination_rejected(self):
        s={'x':Slot(balance=5)};before=deepcopy(s)
        with self.assertRaises(ValueError):create(s,'x',2,reenter=True)
        self.assertEqual(s,before)
    def test_unsafe_recursive_creation(self):
        s={};create(s,'x',0,reenter=True,unsafe=True);self.assertEqual(s['x'].code,b'fixture-runtime')
    def test_constructor_failure_restores_prefund(self):
        s={'x':Slot(balance=5),'other':Slot(balance=9)};before=deepcopy(s)
        with self.assertRaises(ValueError):create(s,'x',2,fail=True)
        self.assertEqual(s,before)
    def test_failure_removes_new_destination(self):
        s={}
        with self.assertRaises(ValueError):create(s,'x',2,fail=True)
        self.assertEqual(s,{})
    def test_invalid_endowment(self):
        for n in [-1,True,1.5]:
            with self.assertRaises(ValueError):create({},'x',n)
    def test_exhaustive_occupancy(self):
        for nonce in [0,1,2]:
            for code in [b'',b'x']:
                for balance in [0,1,100]:
                    s={'x':Slot(nonce,code,balance)};before=deepcopy(s)
                    if nonce or code:
                        with self.assertRaises(ValueError):create(s,'x',7)
                        self.assertEqual(s,before)
                    else:create(s,'x',7);self.assertEqual(s['x'].balance,balance+7)
