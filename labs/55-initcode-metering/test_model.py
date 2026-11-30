import unittest
from model import *
class TestInit(unittest.TestCase):
    def test_rounding_boundaries(self):
        for n,w in [(0,0),(1,1),(31,1),(32,1),(33,2)]: self.assertEqual(prepare(n,'create',100,[])[0],2*w)
    def test_create2_subtotal(self): self.assertEqual(prepare(33,'create2',16,[]),(16,0))
    def test_exact_limit(self): self.assertEqual(prepare(MAX_INITCODE,'create',3072,[]),(3072,0))
    def test_tx_size_invalid(self):
        with self.assertRaises(TransactionInvalid): prepare(MAX_INITCODE+1,'tx',10000,[])
    def test_instruction_size_abort(self):
        for k in ('create','create2'):
            with self.assertRaises(InstructionAbort): prepare(MAX_INITCODE+1,k,100000,[])
    def test_unsafe_floor_undercharges(self): self.assertEqual(prepare(33,'create',2,[],unsafe=True),(2,0))
    def test_unsafe_accepts_oversize(self):
        trace=[];prepare(MAX_INITCODE+1,'create',100000,trace,unsafe=True);self.assertEqual(len(trace),1)
    def test_short_gas_no_constructor(self):
        for kind in ('tx','create','create2'):
            trace=[]
            with self.assertRaises(ValueError): prepare(33,kind,1,trace)
            self.assertEqual(trace,[])
    def test_invalid_input_no_marker(self):
        for n in (-1,True,1.5):
            trace=[]
            with self.assertRaises(ValueError): prepare(n,'tx',100,trace)
            self.assertEqual(trace,[])
    def test_monotone_words(self):
        for n in range(129): self.assertEqual(prepare(n,'create',1000,[])[0],2*len(range(0,n,32)))
