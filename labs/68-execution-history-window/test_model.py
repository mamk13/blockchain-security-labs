import unittest
from model import BlockHistory, ZERO

def enc(n):return n.to_bytes(32,'big')
def root(n):return n.to_bytes(32,'big')

class TestBlockHistory(unittest.TestCase):
    def test_parent_written_before_lookup(self):
        h=BlockHistory();h.begin_block(1,root(7));self.assertEqual(h.get(enc(0)),root(7))
    def test_window_endpoints(self):
        h=BlockHistory(window=7)
        for n in range(1,11):h.begin_block(n,root(n-1))
        self.assertEqual(h.get(enc(3)),root(3));self.assertEqual(h.get(enc(9)),root(9))
        for n in [2,10,11]:
            with self.assertRaises(ValueError):h.get(enc(n))
    def test_stale_alias_negative_control(self):
        h=BlockHistory(window=3)
        for n in range(1,5):h.begin_block(n,root(n-1))
        self.assertEqual(h.get(enc(0),check_window=False),root(3))
        with self.assertRaises(ValueError):h.get(enc(0))
    def test_activation_does_not_backfill(self):
        h=BlockHistory(activation=32);h.begin_block(32,root(31))
        self.assertEqual(h.get(enc(30)),ZERO);self.assertEqual(h.get(enc(31)),root(31))
    def test_full_warmup(self):
        h=BlockHistory(activation=32,window=7)
        for n in range(32,39):h.begin_block(n,root(n-1))
        for n in range(31,38):self.assertEqual(h.get(enc(n)),root(n))
    def test_sequential_rejection_atomicity(self):
        h=BlockHistory();h.begin_block(1,root(0));before=(h.current,dict(h.slots))
        for n,r in [(1,root(1)),(3,root(2)),(2,b'x')]:
            with self.assertRaises(ValueError):h.begin_block(n,r)
        self.assertEqual((h.current,h.slots),before)
    def test_unborn_current_and_future(self):
        h=BlockHistory()
        for n in [0,1,100]:
            with self.assertRaises(ValueError):h.get(enc(n))
    def test_width(self):
        h=BlockHistory();h.begin_block(1,root(0))
        for raw in [b'',b'x'*31,b'x'*33]:
            with self.assertRaises(ValueError):h.get(raw)
    def test_exhaustive_small_windows(self):
        for size in range(1,10):
            h=BlockHistory(window=size)
            for height in range(1,31):
                h.begin_block(height,root(height-1))
                for n in range(32):
                    if max(0,height-size)<=n<height:self.assertEqual(h.get(enc(n)),root(n))
                    else:
                        with self.assertRaises(ValueError):h.get(enc(n))
            self.assertLessEqual(len(h.slots),size)
    def test_configuration(self):
        for a,w in [(0,7),(1,0),(-1,7)]:
            with self.assertRaises(ValueError):BlockHistory(a,w)
