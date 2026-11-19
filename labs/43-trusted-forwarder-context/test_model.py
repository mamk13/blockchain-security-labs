import unittest
from model import context, authorize
A=b'a'*20
F=b'f'*20
M=b'm'*20

class Tests(unittest.TestCase):
    def test_negative_control_suffix_spoof(self):
        self.assertEqual(authorize(M,b'call'+A,{F},A,vulnerable=True),b'call')
    def test_untrusted_suffix_does_not_authorize(self):
        with self.assertRaises(PermissionError):authorize(M,b'call'+A,{F},A)
    def test_trusted_sender_and_payload(self):
        self.assertEqual(context(F,b'call'+A,{F}),(A,b'call'))
    def test_direct_owner_payload_untrimmed(self):
        self.assertEqual(authorize(A,b'call'+M,{F},A),b'call'+M)
    def test_trust_revocation_changes_resolution(self):
        data=b'call'+A
        self.assertEqual(context(F,data,{F})[0],A)
        self.assertEqual(context(F,data,set()),(F,data))
    def test_short_trusted_data_is_direct(self):
        for n in range(20):self.assertEqual(context(F,b'x'*n,{F}),(F,b'x'*n))
    def test_exact_suffix_length(self):
        self.assertEqual(context(F,A,{F}),(A,b''))
    def test_last_twenty_only(self):
        self.assertEqual(context(F,M+A,{F}),(A,M))
    def test_bad_fixture(self):
        for caller,data in [(b'a',b''),(A,'text')]:
            with self.assertRaises(ValueError):context(caller,data,{F})
    def test_matrix(self):
        for n in range(65):
            for caller in [A,F,M]:
                for trusted in [set(),{F}]:
                    data=bytes(range(n))
                    expected=(data[-20:],data[:-20]) if caller in trusted and n>=20 else (caller,data)
                    self.assertEqual(context(caller,data,trusted),expected)
