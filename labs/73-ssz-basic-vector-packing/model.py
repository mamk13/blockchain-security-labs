"""Bounded defensive educational model; no chain or production validation."""
from hashlib import sha256
def root(values,size,*,pack=True):
    values=tuple(values)
    if type(size) is not int or not 1<=size<=64 or len(values)!=size:raise ValueError('vector size')
    if any(type(x) is not int or not 0<=x<65536 for x in values):raise ValueError('uint16')
    raw=b''.join(x.to_bytes(2,'little') for x in values)
    chunks=[raw[i:i+32].ljust(32,b'\0') for i in range(0,len(raw),32)] if pack else [x.to_bytes(2,'little').ljust(32,b'\0') for x in values]
    chunks+= [bytes(32)]*((1<<(len(chunks)-1).bit_length())-len(chunks))
    while len(chunks)>1:chunks=[sha256(chunks[i]+chunks[i+1]).digest() for i in range(0,len(chunks),2)]
    return chunks[0]
