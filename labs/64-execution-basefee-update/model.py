"""Selected ordinary EIP1559 block-price update; not full validation."""
ELASTICITY = 2
CHANGE_DENOMINATOR = 8

def next_base_fee(parent_fee, parent_gas_used, parent_gas_limit):
    for value in (parent_fee, parent_gas_used, parent_gas_limit):
        if type(value) is not int or value < 0:
            raise ValueError('nonnegative integer fixture required')
    target = parent_gas_limit // ELASTICITY
    if parent_fee == 0 or target == 0 or parent_gas_used > parent_gas_limit:
        raise ValueError('invalid selected fixture')
    if parent_gas_used == target:
        return parent_fee
    if parent_gas_used > target:
        delta = parent_fee * (parent_gas_used - target) // target // CHANGE_DENOMINATOR
        return parent_fee + max(delta, 1)
    delta = parent_fee * (target - parent_gas_used) // target // CHANGE_DENOMINATOR
    return parent_fee - delta

def unsafe_symmetric_signed_delta(parent_fee, parent_gas_used, parent_gas_limit):
    target = parent_gas_limit // ELASTICITY
    return parent_fee + parent_fee * (parent_gas_used - target) // target // CHANGE_DENOMINATOR
