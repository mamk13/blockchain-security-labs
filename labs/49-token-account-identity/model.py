from dataclasses import dataclass, replace
U64=(1<<64)-1
@dataclass(frozen=True)
class TokenAccount:
    key: str
    program_owner: str
    mint: str
    authority: str
    amount: int
    initialized: bool=True
@dataclass(frozen=True)
class Policy:
    key: str='vault'
    program: str='token'
    mint: str='asset'
    authority: str='alice'
def withdraw(account, policy, signers, amount, *, unsafe=False):
    if type(amount) is not int or not 0 < amount <= U64:
        raise ValueError('amount')
    if type(account.amount) is not int or not 0 <= account.amount <= U64:
        raise ValueError('balance')
    if account.key != policy.key or account.mint != policy.mint:
        raise ValueError('identity')
    if not unsafe and (account.program_owner != policy.program or not account.initialized):
        raise ValueError('untrusted account representation')
    if account.authority != policy.authority or account.authority not in signers:
        raise ValueError('authority')
    if amount > account.amount:
        raise ValueError('insufficient')
    return replace(account,amount=account.amount-amount)
