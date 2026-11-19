import unittest
from model import transfer, U256

class Tests(unittest.TestCase):
    def test_negative_control_reuses_snapshot(self):
        l={('a',1):10};transfer(l,'a','b',[1,1],[7,7],vulnerable=True)
        self.assertEqual(l[('a',1)]+l[('b',1)],17)
    def test_duplicate_overspend_reverts(self):
        l={('a',1):10};before=l.copy()
        with self.assertRaises(ValueError):transfer(l,'a','b',[1,1],[7,7])
        self.assertEqual(l,before)
    def test_duplicate_within_budget(self):
        l={('a',1):10};transfer(l,'a','b',[1,1],[4,6]);self.assertEqual(l[('a',1)],0);self.assertEqual(l[('b',1)],10)
    def test_distinct_ids_and_order(self):
        l={('a',1):10,('a',2):5};transfer(l,'a','b',[1,2,1],[2,5,3]);self.assertEqual(l[('a',1)],5)
    def test_self_transfer_is_sequential(self):
        l={('a',1):10};transfer(l,'a','a',[1,1],[10,10]);self.assertEqual(l,{('a',1):10})
    def test_late_failure_atomic(self):
        l={('a',1):10,('a',2):1};before=l.copy()
        with self.assertRaises(ValueError):transfer(l,'a','b',[1,2],[5,2])
        self.assertEqual(l,before)
    def test_invalid_shape_and_amounts(self):
        for ids,amounts in [([1],[]),([1],[-1]),([1],[True]),([1],[U256+1]),([-1],[0])]:
            l={('a',1):10};before=l.copy()
            with self.assertRaises(ValueError):transfer(l,'a','b',ids,amounts)
            self.assertEqual(l,before)
    def test_overflow_rejected_atomically(self):
        l={('a',1):1,('b',1):U256};before=l.copy()
        with self.assertRaises(ValueError):transfer(l,'a','b',[1],[1])
        self.assertEqual(l,before)
    def test_zero_and_empty(self):
        l={('a',1):10};transfer(l,'a','b',[],[]);transfer(l,'a','b',[1],[0]);self.assertEqual(l[('a',1)],10)
    def test_exhaustive_small_duplicate_pairs(self):
        for balance in range(6):
            for x in range(7):
                for y in range(7):
                    for dest in ['a','b']:
                        l={('a',1):balance};before=l.copy()
                        valid=max(x,y)<=balance if dest=='a' else x+y<=balance
                        if not valid:
                            with self.assertRaises(ValueError):transfer(l,'a',dest,[1,1],[x,y])
                            self.assertEqual(l,before)
                        else:
                            transfer(l,'a',dest,[1,1],[x,y]);self.assertEqual(sum(l.values()),balance)
                            self.assertTrue(all(v>=0 for v in l.values()))
