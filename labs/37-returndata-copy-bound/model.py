"""Caller-side copy policy. No EVM execution or gas estimate."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Result:
    call_ok: bool
    data: bytes

class Buffer:
    """Trusted size/read fixture; only requested copy lengths are observed."""
    def __init__(self, size):
        if type(size) is not int or size < 0:
            raise ValueError('invalid size')
        self.size = size
        self.copied = []

    def copy(self, size):
        if not 0 <= size <= self.size:
            raise ValueError('out of bounds')
        self.copied.append(size)
        return bytes(size)

def collect(buffer, call_ok, cap=256, *, guarded=True):
    if type(cap) is not int or cap < 0 or type(call_ok) is not bool:
        raise ValueError('invalid policy')
    # A post-copy size check is too late to bound the allocation.
    if guarded and buffer.size > cap:
        raise ValueError('oversized result')
    data = buffer.copy(buffer.size)
    if len(data) > cap:
        raise ValueError('oversized result')
    return Result(call_ok, data)
