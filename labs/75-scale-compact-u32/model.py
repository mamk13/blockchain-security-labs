"""Bounded defensive educational model; no chain or production validation."""
def encode(n):
    if type(n) is not int or not 0<=n<1<<32:raise ValueError('u32')
    if n<64:return bytes([n<<2])
    if n<1<<14:return ((n<<2)|1).to_bytes(2,'little')
    if n<1<<30:return ((n<<2)|2).to_bytes(4,'little')
    return b'\x03'+n.to_bytes(4,'little')
def prefix(raw,*,canonical=True):
    if type(raw) is not bytes or not raw:raise ValueError('input')
    mode=raw[0]&3;size=(1,2,4,5)[mode]
    if mode==3 and raw[0]!=3:raise ValueError('outside u32')
    if len(raw)<size:raise ValueError('truncated')
    n=int.from_bytes(raw[1:5] if mode==3 else raw[:size],'little')
    if mode!=3:n>>=2
    if canonical and n<(0,64,1<<14,1<<30)[mode]:raise ValueError('nonminimal')
    return n,size
def exact(raw):
    n,used=prefix(raw)
    if used!=len(raw):raise ValueError('trailing bytes')
    return n
