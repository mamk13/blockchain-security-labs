from dataclasses import dataclass
MAGIC = bytes.fromhex('1626ba7e')
WORD = MAGIC + bytes(28)

@dataclass(frozen=True)
class Response:
    success: bool
    data: bytes


def accepted(response, *, vulnerable=False):
    if type(response.success) is not bool or type(response.data) is not bytes:
        raise ValueError('invalid fixture')
    if vulnerable:
        return response.success
    # Consumer policy: complete first ABI word, exact bytes4 and zero padding.
    # Additional ABI words are tolerated; a raw four-byte result is not.
    return response.success and len(response.data) >= 32 and response.data[:32] == WORD


def validate(wallet, digest, signature):
    if type(digest) is not bytes or len(digest) != 32 or type(signature) is not bytes:
        raise ValueError('invalid request fixture')
    try:
        response = wallet(digest, signature)
    except Exception:
        return False
    return accepted(response)
