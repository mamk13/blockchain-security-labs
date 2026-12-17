"""Bounded defensive educational model; no chain or production validation."""
from hashlib import sha256
def checked(bits,limit):
    bits=tuple(bits)
    if type(limit) is not int or not 1<=limit<=64 or len(bits)>limit:raise ValueError('bit limit')
    if any(type(v) is not bool for v in bits):raise ValueError('boolean bits')
    return bits
def encode(bits,limit):
    bits=checked(bits,limit);v=sum(int(x)<<i for i,x in enumerate(bits)) | (1<<len(bits))
    return v.to_bytes(len(bits)//8+1,'little')
def decode(raw,limit):
    checked((),limit)
    if type(raw) is not bytes or not raw or len(raw)>9 or raw[-1]==0:raise ValueError('delimiter')
    n=8*(len(raw)-1)+raw[-1].bit_length()-1
    if n>limit:raise ValueError('too many bits')
    value=int.from_bytes(raw,'little');return tuple(bool((value>>i)&1) for i in range(n))
def root(bits,limit,*,include_delimiter=False):
    bits=checked(bits,limit)
    # The serialization delimiter is framing, not a logical data bit.
    raw=encode(bits,limit) if include_delimiter else sum(int(x)<<i for i,x in enumerate(bits)).to_bytes((len(bits)+7)//8,'little')
    return sha256(raw.ljust(32,b'\0')+len(bits).to_bytes(32,'little')).digest()
