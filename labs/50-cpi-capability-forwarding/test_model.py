import unittest
from model import *
class TestCaps(unittest.TestCase):
    def setUp(self):
        self.available={'vault':Cap(False,True),'vault_authority':Cap(True,False),'user':Cap(True,False),'fee_account':Cap(False,True)}
        self.required={'vault':Cap(False,True),'vault_authority':Cap(True,False)}
    def test_minimal(self): self.assertEqual(build_cpi('token',self.available,self.required),self.required)
    def test_untrusted_negative_control(self):
        self.assertTrue(can_debit(build_cpi('evil',self.available,self.required,unsafe=True)))
        with self.assertRaises(ValueError): build_cpi('evil',self.available,self.required)
    def test_allowlist_alone_not_least_privilege(self):
        self.assertTrue(can_debit(build_cpi('token',self.available,self.required,unsafe=True)))
        self.assertFalse(can_debit(build_cpi('token',self.available,self.required)))
    def test_missing(self):
        with self.assertRaises(ValueError): build_cpi('token',{},self.required)
    def test_signer_escalation(self):
        with self.assertRaises(ValueError): build_cpi('token',{'x':Cap(False,True)},{'x':Cap(True,True)})
    def test_writable_escalation(self):
        with self.assertRaises(ValueError): build_cpi('token',{'x':Cap(True,False)},{'x':Cap(True,True)})
    def test_readonly_downgrade(self): self.assertEqual(build_cpi('token',{'x':Cap(True,True)},{'x':Cap()}),{'x':Cap()})
    def test_output_not_alias(self):
        out=build_cpi('token',self.available,self.required);out.clear();self.assertEqual(len(self.required),2)
    def test_rejection_preserves_inputs(self):
        before=(dict(self.available),dict(self.required))
        with self.assertRaises(ValueError): build_cpi('bad',self.available,self.required)
        self.assertEqual(before,(self.available,self.required))
    def test_exhaustive_privilege_lattice(self):
        for s in [False,True]:
            for w in [False,True]:
                for rs in [False,True]:
                    for rw in [False,True]:
                        a=Cap(s,w);r=Cap(rs,rw)
                        if (rs and not s) or (rw and not w):
                            with self.assertRaises(ValueError): build_cpi('token',{'x':a},{'x':r})
                        else: self.assertEqual(build_cpi('token',{'x':a},{'x':r}),{'x':r})
