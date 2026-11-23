"""Selected EIP-2929 access costs; not total EVM gas accounting."""
from contextlib import contextmanager

class Revert(Exception): pass

class Warmth:
    def __init__(self, *, vulnerable=False):
        self.addresses = {'sender','root'}
        self.slots = set()
        self.charged = 0
        self.vulnerable = vulnerable

    def address(self, key):
        cost = 100 if key in self.addresses else 2600
        self.addresses.add(key); self.charged += cost
        return cost

    def slot(self, owner, key):
        pair = (owner,key)
        cost = 100 if pair in self.slots else 2100
        self.slots.add(pair); self.charged += cost
        return cost

    @contextmanager
    def frame(self):
        checkpoint = (self.addresses.copy(), self.slots.copy())
        try:
            yield
        except Revert:
            if not self.vulnerable:
                self.addresses, self.slots = checkpoint
            # Charges already incurred are not returned by this set rollback.
            raise

    def call(self, target, body):
        cost = self.address(target)
        # CALL target access belongs to the caller, before child entry.
        try:
            with self.frame():
                body(self)
        except Revert:
            return False, cost
        return True, cost
