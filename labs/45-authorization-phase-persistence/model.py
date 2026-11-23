"""Synthetic EIP-7702 phase boundary; trusted recovered-authority fixtures."""
from copy import deepcopy
from dataclasses import dataclass

LIMIT = 2**64 - 1

@dataclass(frozen=True)
class Authorization:
    authority: str
    chain: int
    nonce: int
    target: str | None
    signature_valid: bool = True

@dataclass
class Account:
    nonce: int = 0
    code: str = 'empty'
    target: str | None = None

class World:
    def __init__(self):
        self.accounts = {'payer': Account(), 'alice': Account()}
        self.storage = {}

    def transact(self, auths, *, chain=1, sender='payer', fail=False, vulnerable=False):
        before = deepcopy((self.accounts, self.storage))
        # Outer sender nonce advances before authorization processing.
        self.accounts.setdefault(sender, Account()).nonce += 1
        accepted = []
        for a in auths:
            account = self.accounts.get(a.authority, Account())
            if (not a.signature_valid or a.chain not in (0, chain)
                    or not 0 <= a.nonce < LIMIT or account.nonce != a.nonce
                    or account.code not in ('empty', 'delegated')):
                continue
            account.code = 'empty' if a.target is None else 'delegated'
            account.target = a.target
            account.nonce += 1
            self.accounts[a.authority] = account
            accepted.append(a.authority)
        # Execution can roll back only to its own entry checkpoint.
        checkpoint = before if vulnerable else deepcopy((self.accounts, self.storage))
        self.storage['executed'] = self.storage.get('executed', 0) + 1
        if fail:
            self.accounts, self.storage = checkpoint
        return accepted
