"""Sequential authority lifecycle; string callers are authenticated fixtures."""
def identity(value):
    if type(value) is not str or not value:
        raise ValueError('invalid identity')
    return value

class Handover:
    def __init__(self, owner):
        self.owner = identity(owner)
        self.pending = None
        self.limit = 10

    def require_owner(self, caller):
        if identity(caller) != self.owner:
            raise ValueError('not owner')

    def nominate(self, caller, candidate):
        self.require_owner(caller)
        if candidate is not None:
            identity(candidate)
        self.pending = candidate

    def accept(self, caller):
        if identity(caller) != self.pending:
            raise ValueError('not pending owner')
        self.owner, self.pending = caller, None

    def set_limit(self, caller, value):
        self.require_owner(caller)
        if type(value) is not int or not 0 <= value <= 100:
            raise ValueError('invalid limit')
        self.limit = value

class Immediate(Handover):
    """Negative control: nomination itself grants authority."""
    def nominate(self, caller, candidate):
        self.require_owner(caller)
        self.owner = identity(candidate)
