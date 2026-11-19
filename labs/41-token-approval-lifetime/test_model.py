import copy
import unittest
from model import Token

class Tests(unittest.TestCase):
    def test_negative_control_stale_delegate(self):
        t=Token();t.approve('alice','mallory',1)
        t.vulnerable_transfer('alice','alice','bob',1)
        t.vulnerable_transfer('mallory','bob','mallory',1)
        self.assertEqual(t.owners[1],'mallory')
    def test_delegate_cannot_follow_token(self):
        t=Token();t.approve('alice','mallory',1);t.transfer('alice','alice','bob',1)
        before=copy.deepcopy(t)
        with self.assertRaises(PermissionError):t.transfer('mallory','bob','mallory',1)
        self.assertEqual(t,before)
    def test_approved_delegate_can_transfer_once(self):
        t=Token();t.approve('alice','bob',1);t.transfer('bob','alice','carol',1)
        self.assertEqual(t.owners[1],'carol');self.assertNotIn(1,t.approvals)
    def test_operator_is_owner_scoped(self):
        t=Token();t.operators.add(('alice','op'));t.transfer('op','alice','bob',1)
        with self.assertRaises(PermissionError):t.transfer('op','bob','carol',1)
        t.transfer('op','alice','carol',2)
    def test_self_transfer_clears(self):
        t=Token();t.approve('alice','bob',1);t.transfer('alice','alice','alice',1)
        self.assertNotIn(1,t.approvals)
    def test_reapprove_by_new_owner(self):
        t=Token();t.transfer('alice','alice','bob',1);t.approve('bob','carol',1)
        t.transfer('carol','bob','dave',1);self.assertEqual(t.owners[1],'dave')
    def test_rejected_inputs_preserve_state(self):
        for caller,source,dest in [('alice','bob','carol'),('alice','alice',''),('mallory','alice','bob')]:
            t=Token();before=copy.deepcopy(t)
            with self.assertRaises((ValueError,PermissionError)):t.transfer(caller,source,dest,1)
            self.assertEqual(t,before)
    def test_unauthorized_approval(self):
        t=Token()
        with self.assertRaises(PermissionError):t.approve('mallory','mallory',1)
    def test_cancellation(self):
        t=Token();t.approve('alice','bob',1);t.approve('alice',None,1)
        self.assertNotIn(1,t.approvals)
    def test_all_owner_delegate_destination_combinations(self):
        for delegate in ['bob','carol','op']:
            for dest in ['alice','bob','carol']:
                t=Token();t.approve('alice',delegate,1);t.transfer(delegate,'alice',dest,1)
                self.assertEqual(t.owners[1],dest);self.assertNotIn(1,t.approvals)
