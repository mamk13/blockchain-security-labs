import unittest
from model import Inventory
class TestExpiry(unittest.TestCase):
    def setUp(self):self.i=Inventory();self.i.add('source',10)
    def test_exact_deadline(self):
        self.assertTrue(self.i.readable('source',9));self.assertFalse(self.i.readable('source',10))
    def test_clone_inherits_deadline(self):
        self.i.clone('source','backup',9);self.assertEqual(self.i.copies['backup'].expiry,10)
    def test_expired_copy_negative_control(self):
        self.i.clone('source','backup',1)
        self.assertTrue(self.i.readable('backup',10,check_expiry=False));self.assertFalse(self.i.readable('backup',10))
    def test_source_receipt_not_family_erasure(self):
        self.i.clone('source','backup',1);self.i.acknowledge(10,['source'])
        self.assertEqual(self.i.pending(10),['backup']);self.assertFalse(self.i.readable('backup',10))
    def test_missing_receipt_stays_pending(self):
        self.i.acknowledge(10,[]);self.assertEqual(self.i.pending(10),['source'])
    def test_complete_known_inventory(self):
        self.i.clone('source','backup',1);self.i.acknowledge(10,['source','backup'])
        self.assertEqual(self.i.pending(10),[])
    def test_no_resurrection(self):
        self.i.acknowledge(10,['source'])
        with self.assertRaises(ValueError):self.i.clone('source','new',11)
        with self.assertRaises(ValueError):self.i.add('source',100)
    def test_bad_receipt_is_atomic(self):
        self.i.clone('source','backup',1);before=dict(self.i.copies)
        with self.assertRaises(ValueError):self.i.acknowledge(10,['source','unknown'])
        self.assertEqual(self.i.copies,before)
    def test_descendants_never_refresh(self):
        previous='source'
        for n in range(9):
            target=str(n);self.i.clone(previous,target,n);previous=target
        self.assertTrue(all(c.expiry==10 for c in self.i.copies.values()))
        self.assertEqual(len(self.i.pending(10)),10)
    def test_independent_expiry_and_clock(self):
        self.i.add('other',20);self.assertEqual(self.i.pending(10),['source'])
        for now in [-1,True]:
            with self.assertRaises(ValueError):self.i.pending(now)
