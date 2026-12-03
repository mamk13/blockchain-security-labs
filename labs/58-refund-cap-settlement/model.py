"""Aggregate EIP-3529 refund-cap arithmetic; no EVM execution or fee pricing."""
from dataclasses import dataclass
def nonnegative(n):
    if type(n) is not int or n<0: raise ValueError('nonnegative integer required')
@dataclass(frozen=True)
class Bill:
    gross: int
    applied: int
    charged: int
    unused: int
    released_units: int
def settle(limit,gross,counter,*,vulnerable=False):
    for n in (limit,gross,counter):nonnegative(n)
    if gross>limit:raise ValueError('gross exceeds admitted limit')
    applied=min(counter,gross//(2 if vulnerable else 5))
    return Bill(gross,applied,gross-applied,limit-gross,limit-gross+applied)
def can_execute(gasleft,cost,refund_counter=0,*,vulnerable=False):
    for n in (gasleft,cost,refund_counter):nonnegative(n)
    return cost <= gasleft+(refund_counter if vulnerable else 0)
