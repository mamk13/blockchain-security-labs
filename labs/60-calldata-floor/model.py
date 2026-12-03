"""Selected EIP-7623 ordinary-call formula; no creation or access-list extras."""
from dataclasses import dataclass
def nat(n):
    if type(n) is not int or n<0:raise ValueError('nonnegative integer required')
@dataclass(frozen=True)
class Plan:
    tokens: int
    intrinsic: int
    floor: int
    required: int
def admit(data,limit,*,vulnerable=False):
    if type(data) is not bytes:raise ValueError('bytes required')
    nat(limit)
    tokens=sum(1 if b==0 else 4 for b in data)
    intrinsic=21000+4*tokens;floor=21000+10*tokens
    required=intrinsic if vulnerable else max(intrinsic,floor)
    if limit<required:raise ValueError('admission below reservation')
    return Plan(tokens,intrinsic,floor,required)
def gas_used(data,limit,execution_net,*,vulnerable=False):
    plan=admit(data,limit)
    nat(execution_net)
    ordinary=plan.intrinsic+execution_net
    used=ordinary if vulnerable else max(ordinary,plan.floor)
    if used>limit:raise ValueError('selected execution exceeds limit')
    return used
