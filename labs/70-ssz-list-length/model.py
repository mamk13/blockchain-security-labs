"""Selected List[Bytes32, limit] roots with a small explicit model cap."""
from hashlib import sha256
ZERO=bytes(32)
def data_root(values,limit):
    values=tuple(values)
    if type(limit) is not int or not 1<=limit<=64:raise ValueError('model limit')
    if len(values)>limit:raise ValueError('list exceeds type limit')
    if any(type(v) is not bytes or len(v)!=32 for v in values):raise ValueError('Bytes32 elements')
    width=1<<(limit-1).bit_length()
    row=list(values)+[ZERO]*(width-len(values))
    while len(row)>1:row=[sha256(row[i]+row[i+1]).digest() for i in range(0,len(row),2)]
    return row[0]
def list_root(values,limit,*,mix_length=True):
    values=tuple(values);root=data_root(values,limit)
    # Length is the element count here: every element is exactly Bytes32.
    return sha256(root+len(values).to_bytes(32,'little')).digest() if mix_length else root
