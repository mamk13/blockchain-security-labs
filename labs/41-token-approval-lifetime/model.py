from dataclasses import dataclass, field

@dataclass
class Token:
    owners: dict = field(default_factory=lambda: {1: 'alice', 2: 'alice'})
    approvals: dict = field(default_factory=dict)
    operators: set = field(default_factory=set)

    def approve(self, caller, delegate, token):
        owner = self.owners[token]
        if caller != owner and (owner, caller) not in self.operators:
            raise PermissionError('not owner or operator')
        if delegate == owner:
            raise ValueError('owner approval')
        if delegate is None:
            self.approvals.pop(token, None)
        else:
            self.approvals[token] = delegate

    def transfer(self, caller, source, destination, token, *, clear=True):
        owner = self.owners[token]
        if source != owner or not destination:
            raise ValueError('wrong source or empty destination')
        if caller != owner and self.approvals.get(token) != caller and (owner, caller) not in self.operators:
            raise PermissionError('not authorized')
        # Even a self-transfer ends the token-specific approval.
        if clear:
            self.approvals.pop(token, None)
        self.owners[token] = destination

    def vulnerable_transfer(self, caller, source, destination, token):
        self.transfer(caller, source, destination, token, clear=False)
