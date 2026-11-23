import unittest
from model import Account, Authorization as A, World, LIMIT

class Tests(unittest.TestCase):
    def test_negative_control_erases_authority(self):
        w=World(); w.transact([A('alice',1,0,'impl')],fail=True,vulnerable=True)
        self.assertIsNone(w.accounts['alice'].target)
        self.assertEqual(w.accounts['payer'].nonce,0)
    def test_failure_keeps_authority_not_execution(self):
        w=World(); w.transact([A('alice',1,0,'impl')],fail=True)
        self.assertEqual((w.accounts['alice'].nonce,w.accounts['alice'].target),(1,'impl'))
        self.assertEqual(w.accounts['payer'].nonce,1); self.assertEqual(w.storage,{})
    def test_success_execution(self):
        w=World(); w.transact([A('alice',1,0,'impl')]); self.assertEqual(w.storage,{'executed':1})
    def test_bad_tuple_does_not_abort_later(self):
        w=World(); got=w.transact([A('alice',1,9,'bad'),A('alice',1,0,'ok')])
        self.assertEqual(got,['alice']); self.assertEqual(w.accounts['alice'].target,'ok')
    def test_last_valid_not_last_tuple(self):
        w=World(); w.transact([A('alice',1,0,'a'),A('alice',1,1,'b'),A('alice',1,1,'c')])
        self.assertEqual((w.accounts['alice'].nonce,w.accounts['alice'].target),(2,'b'))
    def test_self_sponsored_order(self):
        w=World(); self.assertEqual(w.transact([A('alice',1,0,'bad'),A('alice',1,1,'ok')],sender='alice'),['alice'])
        self.assertEqual(w.accounts['alice'].nonce,2)
    def test_clear_also_persists(self):
        w=World(); w.transact([A('alice',1,0,'a')]); w.transact([A('alice',1,1,None)],fail=True)
        self.assertEqual((w.accounts['alice'].code,w.accounts['alice'].target),('empty',None))
    def test_replay_cannot_replace(self):
        w=World(); a=A('alice',1,0,'a'); w.transact([a]); self.assertEqual(w.transact([a]),[])
    def test_ordinary_code_excluded(self):
        w=World(); w.accounts['alice']=Account(code='ordinary'); self.assertEqual(w.transact([A('alice',1,0,'a')]),[])
    def test_domain_nonce_signature_matrix(self):
        for chain in (0,1,2):
            for nonce in (-1,0,1,LIMIT):
                for sig in (False,True):
                    w=World(); got=w.transact([A('alice',chain,nonce,'a',sig)],fail=True)
                    expected=sig and chain in (0,1) and nonce==0
                    self.assertEqual(bool(got),expected)
                    self.assertEqual(w.accounts['alice'].target,'a' if expected else None)

if __name__=='__main__': unittest.main()
