"""In-memory promotion exercise; no files are executed or deployed."""
from dataclasses import dataclass
from hashlib import sha256

@dataclass(frozen=True)
class ApprovedManifest:
    builder: str
    source: str
    digest: str

def check(snapshot: bytes, manifest: ApprovedManifest, builder: str, source: str):
    if manifest.builder != builder or manifest.source != source:
        raise ValueError('unexpected build identity')
    if sha256(snapshot).hexdigest() != manifest.digest:
        raise ValueError('artifact digest mismatch')

class ReleaseStore:
    def __init__(self, initial=b'previous'):
        self.current = bytes(initial)

    def promote(self, candidate: bytearray, manifest: ApprovedManifest,
                builder: str, source: str, after_snapshot=lambda: None):
        snapshot = bytes(candidate)
        check(snapshot, manifest, builder, source)
        after_snapshot()
        # Publish the checked object, not another read of a mutable source.
        self.current = snapshot
        return snapshot

    def unsafe_check_then_reread(self, candidate: bytearray, manifest: ApprovedManifest,
                                 builder: str, source: str, after_check=lambda: None):
        check(bytes(candidate), manifest, builder, source)
        after_check()
        self.current = bytes(candidate)
        return self.current
