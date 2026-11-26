from dataclasses import dataclass
@dataclass(frozen=True)
class Cap:
    signer: bool=False
    writable: bool=False
def within(request, ceiling):
    return (not request.signer or ceiling.signer) and (not request.writable or ceiling.writable)
def build_cpi(target, available, required, *, unsafe=False):
    if unsafe:
        return dict(available)
    if target != 'token':
        raise ValueError('unexpected callee')
    for key,cap in required.items():
        if key not in available or not within(cap,available[key]):
            raise ValueError('privilege escalation')
    return dict(required)
def can_debit(caps, authority='user', account='fee_account'):
    return caps.get(authority,Cap()).signer and caps.get(account,Cap()).writable
