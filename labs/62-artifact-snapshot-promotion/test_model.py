from dataclasses import replace
from hashlib import sha256
import unittest
from model import ApprovedManifest, ReleaseStore

class PromotionTests(unittest.TestCase):
    def manifest(self, value=b'approved'):
        return ApprovedManifest('reviewed-builder', 'source-revision-A', sha256(value).hexdigest())

    def test_mutation_after_check_breaks_negative_control(self):
        candidate = bytearray(b'approved')
        store = ReleaseStore()
        result = store.unsafe_check_then_reread(candidate, self.manifest(), 'reviewed-builder', 'source-revision-A', lambda: candidate.__setitem__(slice(None), b'poisoned'))
        self.assertEqual(result, b'poisoned')
        self.assertNotEqual(sha256(result).hexdigest(), self.manifest().digest)

    def test_mutation_cannot_change_checked_snapshot(self):
        candidate = bytearray(b'approved')
        store = ReleaseStore()
        result = store.promote(candidate, self.manifest(), 'reviewed-builder', 'source-revision-A', lambda: candidate.clear())
        self.assertEqual(result, b'approved')
        self.assertEqual(candidate, bytearray())
        self.assertIs(store.current, result)

    def test_digest_rejection_preserves_previous(self):
        store = ReleaseStore()
        with self.assertRaises(ValueError):
            store.promote(bytearray(b'wrong'), self.manifest(), 'reviewed-builder', 'source-revision-A')
        self.assertEqual(store.current, b'previous')

    def test_expected_builder_and_source_are_both_required(self):
        for manifest in (replace(self.manifest(), builder='other'), replace(self.manifest(), source='other')):
            store = ReleaseStore()
            with self.assertRaises(ValueError):
                store.promote(bytearray(b'approved'), manifest, 'reviewed-builder', 'source-revision-A')
            self.assertEqual(store.current, b'previous')

    def test_hook_failure_preserves_previous(self):
        def fail():
            raise RuntimeError('interrupted')
        store = ReleaseStore()
        with self.assertRaises(RuntimeError):
            store.promote(bytearray(b'approved'), self.manifest(), 'reviewed-builder', 'source-revision-A', fail)
        self.assertEqual(store.current, b'previous')

    def test_each_single_byte_change_is_rejected(self):
        original = b'approved'
        for i in range(len(original)):
            for value in range(256):
                if value == original[i]:
                    continue
                candidate = bytearray(original)
                candidate[i] = value
                store = ReleaseStore()
                with self.assertRaises(ValueError):
                    store.promote(candidate, self.manifest(), 'reviewed-builder', 'source-revision-A')
                self.assertEqual(store.current, b'previous')

    def test_empty_artifact_is_explicitly_permitted(self):
        self.assertEqual(ReleaseStore().promote(bytearray(), self.manifest(b''), 'reviewed-builder', 'source-revision-A'), b'')

    def test_forged_manifest_remains_a_trust_boundary(self):
        malicious = b'not-reviewed'
        forged_trust_input = self.manifest(malicious)
        self.assertEqual(ReleaseStore().promote(bytearray(malicious), forged_trust_input, 'reviewed-builder', 'source-revision-A'), malicious)

if __name__ == '__main__':
    unittest.main()
