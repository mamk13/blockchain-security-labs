"""Bounded defensive educational model; no chain or production validation."""
def encode(n):
    if type(n) is not int or not 0<=n<1<<64:raise ValueError('uint64')
    if n<253:return bytes([n])
    for tag,width in [(253,2),(254,4),(255,8)]:
        if n<1<<(8*width):return bytes([tag])+n.to_bytes(width,'little')
def prefix(raw,*,canonical=True):
    if type(raw) is not bytes or not raw:raise ValueError('input')
    tag=raw[0]
    if tag<253:return tag,1
    width={253:2,254:4,255:8}[tag]
    if len(raw)<width+1:raise ValueError('truncated')
    n=int.from_bytes(raw[1:1+width],'little')
    if canonical and n<{253:253,254:1<<16,255:1<<32}[tag]:raise ValueError('nonminimal')
    return n,width+1
def admit_count(raw,cap):
    if type(cap) is not int or cap<0:raise ValueError('trusted cap')
    n,used=prefix(raw)
    # A canonical integer is still not an allocation authorization.
    if n>cap:raise ValueError('count cap')
    return n,used
