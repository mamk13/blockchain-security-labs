"""Selected grouping policy around EIP7685 hashing; payload validity is external."""
from hashlib import sha256

def commitment(groups, *, include_empty=False):
    groups=tuple(groups)
    previous=-1
    for group in groups:
        if type(group) is not bytes or len(group)<1:
            raise ValueError('group must contain a type byte')
        # This lab chooses unique, increasing groups, even for empty data.
        if group[0] <= previous:
            raise ValueError('duplicate or unordered type')
        previous=group[0]
    hashes=[sha256(g).digest() for g in groups if include_empty or len(g)>1]
    return sha256(b''.join(hashes)).digest()

def verify(groups, expected):
    if type(expected) is not bytes or len(expected)!=32:
        raise ValueError('expected digest must be 32 bytes')
    return commitment(groups)==expected
