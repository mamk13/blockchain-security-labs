import unittest
from hashlib import sha256
from model import commitment, verify

class TestRequests(unittest.TestCase):
    def test_empty_literal(self):
        self.assertEqual(commitment([]).hex(),'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
    def test_empty_type_groups_do_not_change_digest(self):
        self.assertEqual(commitment([b'\x00',b'\x01',b'\xff']),commitment([]))
    def test_including_empty_negative_control(self):
        self.assertNotEqual(commitment([b'\x00'],include_empty=True),commitment([]))
    def test_two_stage_hash_and_type_binding(self):
        groups=[b'\x00ab',b'\x01cd']
        expected=sha256(sha256(b'\x00ab').digest()+sha256(b'\x01cd').digest()).digest()
        self.assertEqual(commitment(groups),expected)
        self.assertNotEqual(commitment(groups),sha256(b''.join(groups)).digest())
        self.assertNotEqual(commitment([b'\x02ab',b'\x03cd']),expected)
    def test_mutation_sensitivity(self):
        original=commitment([b'\x00abc',b'\x01def'])
        for i in range(3):
            for bit in range(8):
                data=bytearray(b'abc');data[i]^=1<<bit
                self.assertNotEqual(commitment([b'\x00'+bytes(data),b'\x01def']),original)
    def test_bad_order_and_duplicates(self):
        for groups in [[b'\x01a',b'\x00b'],[b'\x01a',b'\x01b'],[b'\x01',b'\x01a']]:
            with self.assertRaises(ValueError): commitment(groups)
    def test_no_type_rejected(self):
        for groups in [[b''],[bytearray(b'\x01a')]]:
            with self.assertRaises(ValueError): commitment(groups)
    def test_opaque_data_preserved(self):
        # RLP validity is deliberately irrelevant to this opaque data boundary.
        self.assertTrue(verify([b'\x00\xff'],commitment([b'\x00\xff'])))
    def test_verify_length_and_mismatch(self):
        with self.assertRaises(ValueError): verify([],b'')
        self.assertFalse(verify([],b'\x00'*32))
    def test_input_not_modified(self):
        groups=[b'\x00',b'\x01data'];before=list(groups)
        commitment(groups);self.assertEqual(groups,before)
