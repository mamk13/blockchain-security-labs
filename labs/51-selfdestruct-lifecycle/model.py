from dataclasses import dataclass,field
from copy import deepcopy
@dataclass
class Account:
    balance: int=0
    nonce: int=0
    code: bytes=b''
    storage: dict=field(default_factory=dict)
    created_tx: str|None=None
class World:
    def __init__(self,accounts): self.accounts=deepcopy(accounts);self.pending=set();self.burned=0
    def destroy(self,address,beneficiary,tx,*,unsafe=False):
        if address not in self.accounts: raise ValueError('missing account')
        a=self.accounts[address]
        if a.balance<0: raise ValueError('negative balance')
        fresh=a.created_tx==tx
        amount=a.balance
        if address!=beneficiary:
            self.accounts.setdefault(beneficiary,Account()).balance+=amount
            a.balance=0
        elif fresh:
            self.burned+=amount;a.balance=0
        if fresh or unsafe: self.pending.add(address)
    def finish(self):
        for key in self.pending: self.accounts.pop(key,None)
        self.pending.clear()
