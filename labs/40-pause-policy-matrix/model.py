"""Fixed-claim escrow pause policy; no price risk or external token calls."""
class Escrow:
    def __init__(self):
        self.paused = False
        self.claims = {'Alice': 50, 'Bob': 30}
        self.reserve = 80
        self.paid = {}

    def pause(self, caller):
        if caller not in ('guardian', 'admin') or self.paused:
            raise ValueError('cannot pause')
        self.paused = True

    def resume(self, caller):
        if caller != 'admin' or not self.paused:
            raise ValueError('cannot resume')
        self.paused = False

    def active(self):
        if self.paused:
            raise ValueError('paused')

    @staticmethod
    def amount(amount):
        if type(amount) is not int or amount <= 0:
            raise ValueError('invalid amount')

    def credit(self, recipient, amount):
        self.active()
        self.amount(amount)
        if recipient not in self.claims:
            raise ValueError('unknown recipient')
        # Incoming value is a trusted fixture, equal to amount.
        self.claims[recipient] += amount
        self.reserve += amount

    def batch_credit(self, entries):
        self.active()
        entries = tuple(entries)
        for recipient, amount in entries:
            self.amount(amount)
            if recipient not in self.claims:
                raise ValueError('unknown recipient')
        for recipient, amount in entries:
            self.claims[recipient] += amount
            self.reserve += amount

    def withdraw(self, caller, amount):
        self.amount(amount)
        if amount > self.claims.get(caller, 0):
            raise ValueError('insufficient claim')
        self.claims[caller] -= amount
        self.reserve -= amount
        self.paid[caller] = self.paid.get(caller, 0) + amount

class UnguardedBatch(Escrow):
    """Negative control: a second funding path forgets the pause check."""
    def batch_credit(self, entries):
        for recipient, amount in entries:
            self.amount(amount)
            self.claims[recipient] += amount
            self.reserve += amount

class BlanketPause(Escrow):
    """Negative control under THIS policy: fixed claims cannot exit."""
    def withdraw(self, caller, amount):
        self.active()
        super().withdraw(caller, amount)
