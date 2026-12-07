"""Finite identity-policy exercise; no cloud access or credential operations."""
from collections import deque
from dataclasses import dataclass

@dataclass(frozen=True)
class Policy:
    principals: frozenset[str]
    delegates: frozenset[tuple[str, str]]
    reads: frozenset[tuple[str, str]]

    def __post_init__(self):
        for field in ('principals', 'delegates', 'reads'):
            object.__setattr__(self, field, frozenset(getattr(self, field)))
        if not all(type(x) is str and x for x in self.principals):
            raise ValueError('invalid principal')
        if any(a not in self.principals or b not in self.principals for a, b in self.delegates):
            raise ValueError('unknown delegation endpoint')
        if any(a not in self.principals or type(r) is not str or not r for a, r in self.reads):
            raise ValueError('invalid read edge')

def exposure(policy: Policy, worker: str, forbidden: frozenset[str]):
    """Return a shortest identity path and resource, or None."""
    if worker not in policy.principals:
        raise ValueError('unknown worker')
    pending = deque([(worker,)])
    seen = {worker}
    while pending:
        path = pending.popleft()
        principal = path[-1]
        resources = sorted(r for p, r in policy.reads if p == principal and r in forbidden)
        if resources:
            return path, resources[0]
        for a, b in sorted(policy.delegates):
            if a == principal and b not in seen:
                seen.add(b)
                pending.append(path + (b,))
    return None

def admit_build(policy: Policy, worker: str, forbidden: frozenset[str]):
    return exposure(policy, worker, forbidden) is None

def unsafe_direct_only(policy: Policy, worker: str, forbidden: frozenset[str]):
    # Negative control: direct permissions miss the identity chain.
    return not any(p == worker and r in forbidden for p, r in policy.reads)
