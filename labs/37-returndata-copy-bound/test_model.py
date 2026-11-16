import unittest
from model import Buffer, collect

class CopyBoundTests(unittest.TestCase):
    def test_copy_before_check_negative_control(self):
        bad, good = Buffer(257), Buffer(257)
        for b, guarded in ((bad, False), (good, True)):
            with self.assertRaises(ValueError):
                collect(b, True, guarded=guarded)
        self.assertEqual(bad.copied, [257])
        self.assertEqual(good.copied, [])

    def test_success_exact_cap(self):
        b = Buffer(256)
        self.assertEqual(len(collect(b, True).data), 256)
        self.assertEqual(b.copied, [256])

    def test_failure_is_not_success(self):
        r = collect(Buffer(12), False)
        self.assertFalse(r.call_ok)
        self.assertEqual(len(r.data), 12)

    def test_large_revert_is_also_bounded(self):
        b = Buffer(257)
        with self.assertRaises(ValueError):
            collect(b, False)
        self.assertEqual(b.copied, [])

    def test_empty_result(self):
        self.assertEqual(collect(Buffer(0), True, cap=0).data, b'')

    def test_zero_cap_rejects_nonempty(self):
        b = Buffer(1)
        with self.assertRaises(ValueError):
            collect(b, False, cap=0)
        self.assertEqual(b.copied, [])

    def test_huge_metadata_does_not_allocate(self):
        b = Buffer(2**256 - 1)
        with self.assertRaises(ValueError):
            collect(b, True)
        self.assertEqual(b.copied, [])

    def test_invalid_inputs(self):
        for cap in (-1, True, 1.5):
            b = Buffer(0)
            with self.assertRaises(ValueError):
                collect(b, True, cap)
            self.assertEqual(b.copied, [])
        with self.assertRaises(ValueError):
            collect(Buffer(0), 1)

    def test_exhaustive_sizes_both_statuses(self):
        for cap in range(9):
            for size in range(18):
                for ok in (False, True):
                    b = Buffer(size)
                    if size > cap:
                        with self.assertRaises(ValueError):
                            collect(b, ok, cap)
                        self.assertEqual(b.copied, [])
                    else:
                        r = collect(b, ok, cap)
                        self.assertEqual((r.call_ok, len(r.data)), (ok, size))

    def test_no_truncated_success(self):
        with self.assertRaises(ValueError):
            collect(Buffer(33), True, cap=32)

if __name__ == '__main__':
    unittest.main()
