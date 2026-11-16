"""Strict application encoding for exactly (uint256, bytes), no selector."""
MAX = 2**256 - 1
MAX_PAYLOAD = 256

def word(n):
    if type(n) is not int or not 0 <= n <= MAX:
        raise ValueError('not uint256')
    return n.to_bytes(32, 'big')

def encode(number, payload):
    if type(payload) is not bytes or len(payload) > MAX_PAYLOAD:
        raise ValueError('invalid payload')
    return word(number) + word(64) + word(len(payload)) + payload + bytes((-len(payload)) % 32)

def decode(data, *, guarded=True):
    if type(data) is not bytes:
        raise ValueError('not bytes')
    if not guarded:
        # Python slices silently return a short result instead of rejecting.
        offset = int.from_bytes(data[32:64], 'big')
        length = int.from_bytes(data[offset:offset + 32], 'big')
        return int.from_bytes(data[:32], 'big'), data[offset + 32:offset + 32 + length]
    if len(data) < 96 or len(data) > 96 + MAX_PAYLOAD:
        raise ValueError('invalid encoded size')
    if int.from_bytes(data[32:64], 'big') != 64:
        raise ValueError('noncanonical offset')
    length = int.from_bytes(data[64:96], 'big')
    if length > MAX_PAYLOAD:
        raise ValueError('payload limit')
    padded = ((length + 31) // 32) * 32
    if len(data) != 96 + padded or any(data[96 + length:]):
        raise ValueError('truncation, padding or trailing data')
    return int.from_bytes(data[:32], 'big'), data[96:96 + length]
