"""Decoded access-list fixture, not an RLP parser or transaction validator."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Access:
    gas: int
    addresses: frozenset
    slots: frozenset
def process(entries,*,vulnerable=False):
    if type(entries) is not list:raise ValueError('decoded list required')
    addresses=set();slots=set();gas=0
    for entry in entries:
        if type(entry) is not list or len(entry)!=2:raise ValueError('entry shape')
        address,keys=entry
        if type(address) is not bytes or len(address)!=20:raise ValueError('address width')
        if type(keys) is not list:raise ValueError('keys list')
        gas+=2400;addresses.add(address)
        for key in keys:
            if type(key) is not bytes or len(key)!=32:raise ValueError('key width')
            gas+=1900;slots.add((address,key))
    if vulnerable:gas=2400*len(addresses)+1900*len(slots)
    return Access(gas,frozenset(addresses),frozenset(slots))
