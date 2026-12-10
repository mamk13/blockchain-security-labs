import unittest
from model import encode, decode, MAX_PAYLOAD

class TestRLP(unittest.TestCase):
    def test_literal_vectors(self):
        for value, raw in [(b'',b'\x80'),(b'dog',b'\x83dog'),(b'\x00',b'\x00'),(b'\x80',b'\x81\x80')]:
            self.assertEqual(encode(value), raw); self.assertEqual(decode(raw), value)
    def test_all_single_bytes(self):
        for i in range(256): self.assertEqual(decode(encode(bytes([i]))), bytes([i]))
    def test_length_boundaries(self):
        for n in [0,1,2,54,55,56,57,255,256,257,4095,4096]:
            value=b'x'*n; self.assertEqual(decode(encode(value)),value)
    def test_nonminimal_single_negative_control(self):
        raw=b'\x81\x01'; self.assertEqual(decode(raw,canonical=False),b'\x01')
        with self.assertRaises(ValueError): decode(raw)
    def test_long_form_for_short(self):
        with self.assertRaises(ValueError): decode(b'\xb8\x01x')
    def test_leading_zero_length(self):
        with self.assertRaises(ValueError): decode(b'\xb9\x00\x38'+b'x'*56)
    def test_all_proper_prefixes(self):
        raw=encode(b'x'*256)
        for n in range(len(raw)):
            with self.assertRaises(ValueError): decode(raw[:n])
    def test_trailing_and_lists(self):
        for raw in [b'\x00x',b'\x80x',b'\xc0',b'\xc1\x80']:
            with self.assertRaises(ValueError): decode(raw)
    def test_caps(self):
        with self.assertRaises(ValueError): encode(b'x'*(MAX_PAYLOAD+1))
        with self.assertRaises(ValueError): decode(b'\xb9\x10\x01'+b'x'*4097)
    def test_bytes_are_not_integer_validation(self):
        self.assertEqual(decode(encode(b'\x00\x01')),b'\x00\x01')
        with self.assertRaises(ValueError): encode(bytearray(b'x'))
