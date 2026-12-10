import unittest
from model import RootHistory, ZERO

def enc(t): return t.to_bytes(32,'big')
def root(t): return (t%256).to_bytes(1,'big')*32

class TestRootHistory(unittest.TestCase):
    def test_exact_lookup(self):
        h=RootHistory();h.system_write(12,root(12));self.assertEqual(h.get(enc(12)),root(12))
    def test_collision_negative_control(self):
        h=RootHistory(7);h.system_write(12,root(12));h.system_write(19,root(19))
        self.assertEqual(h.get(enc(12),check_tag=False),root(19))
        with self.assertRaises(ValueError): h.get(enc(12))
    def test_skipped_timestamp_alias(self):
        h=RootHistory(7);h.system_write(12,root(12))
        with self.assertRaises(ValueError): h.get(enc(19))
    def test_zero_and_width(self):
        h=RootHistory()
        for raw in [enc(0),b'',b'x'*31,b'x'*33]:
            with self.assertRaises(ValueError): h.get(raw)
    def test_unwritten_rejected(self):
        with self.assertRaises(ValueError): RootHistory().get(enc(1))
    def test_zero_root_is_a_value(self):
        h=RootHistory();h.system_write(12,ZERO);self.assertEqual(h.get(enc(12)),ZERO)
    def test_repeated_parent_root_different_times(self):
        h=RootHistory();h.system_write(12,root(1));h.system_write(36,root(1))
        self.assertEqual(h.get(enc(12)),h.get(enc(36)))
    def test_rejection_preserves_state(self):
        h=RootHistory();h.system_write(1,root(1));before=(dict(h.tags),dict(h.roots))
        for t,r in [(0,root(0)),(-1,root(1)),(2,b'x')]:
            with self.assertRaises(ValueError): h.system_write(t,r)
        self.assertEqual((h.tags,h.roots),before)
    def test_bounded_storage_and_tag_oracle(self):
        for size in [3,7,11]:
            h=RootHistory(size);last={}
            for t in range(12,1200,12): h.system_write(t,root(t));last[t%size]=t
            self.assertLessEqual(len(h.roots),size)
            for t in range(12,1200,12):
                if last[t%size]==t:self.assertEqual(h.get(enc(t)),root(t))
                else:
                    with self.assertRaises(ValueError):h.get(enc(t))
    def test_uint256_boundary(self):
        h=RootHistory();t=(1<<256)-1;h.system_write(t,root(1));self.assertEqual(h.get(enc(t)),root(1))
        with self.assertRaises(ValueError):h.system_write(1<<256,root(1))
