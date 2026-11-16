import unittest
from model import MAX, decode, encode, word

class AbiTests(unittest.TestCase):
    def test_truncation_negative_control(self):
        data = word(7) + word(64) + word(33) + b'A'
        self.assertEqual(decode(data, guarded=False), (7, b'A'))
        with self.assertRaises(ValueError):
            decode(data)

    def test_roundtrip_all_payload_lengths(self):
        for n in range(257):
            payload = bytes(i % 256 for i in range(n))
            self.assertEqual(decode(encode(MAX, payload)), (MAX, payload))

    def test_all_truncated_prefixes(self):
        data = encode(9, b'x' * 33)
        for n in range(len(data)):
            with self.assertRaises(ValueError):
                decode(data[:n])

    def test_offset_mutations(self):
        data = encode(3, b'abc')
        for offset in list(range(256)) + [MAX]:
            if offset != 64:
                with self.assertRaises(ValueError):
                    decode(data[:32] + word(offset) + data[64:])

    def test_gap_is_policy_rejection(self):
        data = word(7) + word(96) + bytes(32) + word(1) + b'A' + bytes(31)
        self.assertEqual(decode(data, guarded=False), (7, b'A'))
        with self.assertRaises(ValueError):
            decode(data)

    def test_nonzero_padding(self):
        data = encode(7, b'A')
        with self.assertRaises(ValueError):
            decode(data[:-1] + b'\x01')

    def test_trailing_data(self):
        for tail in (b'\x00', bytes(32)):
            with self.assertRaises(ValueError):
                decode(encode(1, b'') + tail)

    def test_huge_length(self):
        with self.assertRaises(ValueError):
            decode(word(1) + word(64) + word(MAX))

    def test_word_and_type_boundaries(self):
        for n in (0, MAX):
            self.assertEqual(decode(encode(n, b'')), (n, b''))
        for n in (-1, MAX + 1, True):
            with self.assertRaises(ValueError):
                encode(n, b'')
        with self.assertRaises(ValueError):
            decode(bytearray(96))

    def test_application_length_bound(self):
        with self.assertRaises(ValueError):
            encode(0, b'A' * 257)
        data = word(0) + word(64) + word(257) + bytes(288)
        with self.assertRaises(ValueError):
            decode(data)

if __name__ == '__main__':
    unittest.main()
