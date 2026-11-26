from dataclasses import dataclass
from copy import deepcopy
@dataclass
class Slot:
    nonce: int=0
    code: bytes=b''
    balance: int=0
def create(slots,key,endowment,*,fail=False,reenter=False,unsafe=False):
    if type(endowment) is not int or endowment<0: raise ValueError('endowment')
    old=slots.get(key,Slot())
    if old.nonce!=0 or old.code or (unsafe and old.balance!=0): raise ValueError('occupied')
    before=deepcopy(slots)
    try:
        slots[key]=Slot(0 if unsafe else 1,b'',old.balance+endowment)
        if reenter: create(slots,key,0)
        if fail: raise ValueError('constructor rejected')
        slots[key].code=b'fixture-runtime'
    except Exception:
        slots.clear();slots.update(before);raise
    return slots[key]
