import unittest
from model import Response, accepted, validate, MAGIC, WORD
D=b'd'*32
S=b'fixture-signature'

class Tests(unittest.TestCase):
    def test_negative_control_success_not_approval(self):
        r=Response(True,bytes(32));self.assertTrue(accepted(r,vulnerable=True));self.assertFalse(accepted(r))
    def test_magic_word(self):self.assertTrue(accepted(Response(True,WORD)))
    def test_revert_even_with_magic(self):self.assertFalse(accepted(Response(False,WORD)))
    def test_raw_magic_is_not_abi_word(self):self.assertFalse(accepted(Response(True,MAGIC)))
    def test_dirty_padding_policy(self):self.assertFalse(accepted(Response(True,MAGIC+b'x'+bytes(27))))
    def test_trailing_words_allowed(self):self.assertTrue(accepted(Response(True,WORD+bytes(32))))
    def test_all_truncated_prefixes(self):
        for n in range(32):self.assertFalse(accepted(Response(True,WORD[:n])))
    def test_every_single_byte_mutation(self):
        for i in range(32):
            for b in range(256):
                if b==WORD[i]:continue
                mutated=WORD[:i]+bytes([b])+WORD[i+1:]
                self.assertFalse(accepted(Response(True,mutated)))
    def test_wallet_receives_exact_request(self):
        calls=[]
        def wallet(d,s):calls.append((d,s));return Response(True,WORD)
        self.assertTrue(validate(wallet,D,S));self.assertEqual(calls,[(D,S)])
    def test_no_result_reuse_across_digests(self):
        def wallet(d,s):return Response(True,WORD if d==D and s==S else bytes(32))
        self.assertTrue(validate(wallet,D,S));self.assertFalse(validate(wallet,b'e'*32,S));self.assertFalse(validate(wallet,D,b'other'))
    def test_wallet_failure(self):
        def wallet(d,s):raise RuntimeError('reverted')
        self.assertFalse(validate(wallet,D,S))
    def test_bad_request_fixture(self):
        with self.assertRaises(ValueError):validate(lambda d,s:Response(True,WORD),b'x',S)
