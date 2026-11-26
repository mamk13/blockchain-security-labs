import unittest
from dataclasses import replace
from model import *
class TestIdentity(unittest.TestCase):
    def setUp(self): self.a=TokenAccount('vault','token','asset','alice',10);self.p=Policy()
    def test_valid(self): self.assertEqual(withdraw(self.a,self.p,{'alice'},4).amount,6)
    def test_fake_program_negative_control(self):
        fake=replace(self.a,program_owner='evil')
        self.assertEqual(withdraw(fake,self.p,{'alice'},4,unsafe=True).amount,6)
        with self.assertRaises(ValueError): withdraw(fake,self.p,{'alice'},4)
    def test_uninitialized(self):
        with self.assertRaises(ValueError): withdraw(replace(self.a,initialized=False),self.p,{'alice'},1)
    def test_each_identity_dimension(self):
        for changes in [dict(key='other'),dict(mint='other'),dict(authority='other'),dict(program_owner='other')]:
            with self.subTest(changes=changes),self.assertRaises(ValueError): withdraw(replace(self.a,**changes),self.p,{'alice','other'},1)
    def test_signer_is_not_authority(self):
        with self.assertRaises(ValueError): withdraw(self.a,self.p,{'bob'},1)
    def test_boundary_amounts(self):
        for n in [0,-1,11,U64+1,True]:
            with self.subTest(n=n),self.assertRaises(ValueError): withdraw(self.a,self.p,{'alice'},n)
    def test_drain_exact(self): self.assertEqual(withdraw(self.a,self.p,{'alice'},10).amount,0)
    def test_original_is_unchanged(self):
        b=withdraw(self.a,self.p,{'alice'},4);self.assertEqual(self.a.amount,10);self.assertNotEqual(b,self.a)
    def test_reject_preserves_input(self):
        before=repr(self.a)
        with self.assertRaises(ValueError): withdraw(self.a,self.p,set(),1)
        self.assertEqual(repr(self.a),before)
    def test_small_domain_conservation(self):
        for balance in range(16):
            for n in range(1,balance+1):
                b=withdraw(replace(self.a,amount=balance),self.p,{'alice'},n)
                self.assertEqual(b.amount+n,balance)
