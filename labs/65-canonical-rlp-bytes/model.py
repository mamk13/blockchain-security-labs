"""Scalar bytes only: no lists, transactions, integer schema or EVM execution."""
MAX_PAYLOAD = 4096

def encode(value: bytes) -> bytes:
    if type(value) is not bytes or len(value) > MAX_PAYLOAD:
        raise ValueError('unsupported value')
    n = len(value)
    if n == 1 and value[0] < 128:
        return value
    if n < 56:
        return bytes([128+n]) + value
    length = n.to_bytes((n.bit_length()+7)//8, 'big')
    return bytes([183+len(length)]) + length + value

def decode(raw: bytes, *, canonical=True) -> bytes:
    if type(raw) is not bytes or not raw or len(raw) > MAX_PAYLOAD+9:
        raise ValueError('invalid envelope')
    prefix = raw[0]
    if prefix < 128:
        if len(raw) != 1:
            raise ValueError('trailing data')
        return raw
    if prefix >= 192:
        raise ValueError('lists are outside this scalar schema')
    if prefix <= 183:
        start, n = 1, prefix-128
    else:
        width = prefix-183
        if len(raw) < 1+width:
            raise ValueError('truncated length')
        length = raw[1:1+width]
        n = int.from_bytes(length, 'big')
        if canonical and (length[0] == 0 or n < 56):
            raise ValueError('nonminimal length')
        start = 1+width
    # Validate the whole interval before slicing, including any trailing bytes.
    if n > MAX_PAYLOAD or len(raw) != start+n:
        raise ValueError('length mismatch or resource cap')
    value = raw[start:]
    if canonical and n == 1 and value[0] < 128:
        raise ValueError('nonminimal single byte')
    return value
