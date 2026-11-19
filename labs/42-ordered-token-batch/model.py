U256 = 2**256 - 1

def transfer(ledger, source, destination, ids, amounts, *, vulnerable=False):
    if not source or not destination or len(ids) != len(amounts):
        raise ValueError('invalid batch')
    if any(type(x) is not int or not 0 <= x <= U256 for x in [*ids, *amounts]):
        raise ValueError('not uint256')
    work = ledger.copy()
    original = ledger.copy()
    for token, amount in zip(ids, amounts):
        key = (source, token)
        # The negative control reuses the entry snapshot for repeated IDs.
        available = (original if vulnerable else work).get(key, 0)
        if available < amount:
            raise ValueError('insufficient balance')
        work[key] = available - amount
        target = (destination, token)
        received = work.get(target, 0) + amount
        if received > U256:
            raise ValueError('recipient overflow')
        work[target] = received
    # Copy-on-write models transaction atomicity, including a late failure.
    ledger.clear()
    ledger.update(work)
