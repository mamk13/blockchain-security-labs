"""Synthetic fee reservation ledger, in integer wei and gas units."""
from dataclasses import dataclass

def uints(*values):
    if any(type(x) is not int or not 0 <= x < 2**256 for x in values):
        raise ValueError('uint256 fixture required')

@dataclass(frozen=True)
class Settlement:
    remaining: int
    reserve: int
    release: int
    burned: int
    priority: int
    effective: int

def settle(balance, value, limit, used, cap, tip, base, *, success=True, vulnerable=False):
    uints(balance,value,limit,used,cap,tip,base)
    if type(success) is not bool or used > limit or cap < tip or cap < base:
        raise ValueError('invalid execution fixture')
    reserve=limit*cap
    if balance < value+reserve:
        raise ValueError('cannot afford maximum commitment')
    premium=tip if vulnerable else min(tip,cap-base)
    effective=base+premium
    charge=used*effective
    # Reservation is a model abstraction; actual client debit order can differ.
    return Settlement(balance-charge-(value if success else 0),reserve,reserve-charge,
                      used*base,used*premium,effective)
