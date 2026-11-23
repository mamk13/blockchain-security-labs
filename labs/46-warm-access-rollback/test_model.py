import unittest
from model import Warmth, Revert

def failing(w):
    w.slot('child',0); w.address('inside'); raise Revert()

class Tests(unittest.TestCase):
    def test_negative_control_leaks_child_slot(self):
        w=Warmth(vulnerable=True); w.call('child',failing); self.assertEqual(w.slot('child',0),100)
    def test_failed_child_slot_is_cold_again(self):
        w=Warmth(); w.call('child',failing); self.assertEqual(w.slot('child',0),2100)
    def test_call_target_stays_warm_in_parent(self):
        w=Warmth(); self.assertEqual(w.call('child',failing),(False,2600)); self.assertEqual(w.address('child'),100)
    def test_inner_address_is_cold_again(self):
        w=Warmth(); w.call('child',failing); self.assertEqual(w.address('inside'),2600)
    def test_success_keeps_descendant_warmth(self):
        w=Warmth(); w.call('child',lambda x:x.slot('child',0)); self.assertEqual(w.slot('child',0),100)
    def test_ancestor_failure_removes_successful_descendant(self):
        w=Warmth()
        with self.assertRaises(Revert):
            with w.frame():
                w.call('child',lambda x:x.slot('child',0)); raise Revert()
        self.assertNotIn('child',w.addresses); self.assertEqual(w.slots,set())
    def test_parent_warmth_survives_child_failure(self):
        w=Warmth(); w.slot('child',0); w.call('child',failing); self.assertEqual(w.slot('child',0),100)
    def test_gas_charges_not_refunded(self):
        w=Warmth(); w.call('child',failing); self.assertEqual(w.charged,2600+2100+2600)
    def test_storage_owner_separates_keys(self):
        w=Warmth(); w.slot('a',0); self.assertEqual(w.slot('b',0),2100)
    def test_all_two_level_outcomes(self):
        for outer_fails in (False,True):
            for inner_fails in (False,True):
                w=Warmth()
                try:
                    with w.frame():
                        w.slot('root',1)
                        def inner(x):
                            x.slot('child',2)
                            if inner_fails: raise Revert()
                        w.call('child',inner)
                        if outer_fails: raise Revert()
                except Revert: pass
                self.assertEqual(('root',1) in w.slots,not outer_fails)
                self.assertEqual(('child',2) in w.slots,not outer_fails and not inner_fails)
                self.assertEqual('child' in w.addresses,not outer_fails)

if __name__=='__main__': unittest.main()
