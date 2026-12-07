"""Selected EIP4844 recurrence, derived from its CC0 Helpers reference."""
import math
MAX_WORD = (1 << 256) - 1
HISTORICAL_UPDATE_FRACTION = 3_338_477

class CalculationLimit(ValueError):
    pass

def word(value):
    if type(value) is not int or not 0 <= value <= MAX_WORD:
        raise ValueError('expected uint256 fixture')
    return value

def integer_exponential(factor, numerator, denominator, max_terms=256):
    factor, numerator, denominator = map(word, (factor, numerator, denominator))
    if denominator == 0 or type(max_terms) is not int or not 1 <= max_terms <= 1024:
        raise ValueError('invalid denominator or model term limit')
    accumulator = factor * denominator
    total, term = 0, 1
    while accumulator:
        if term > max_terms:
            raise CalculationLimit('no partial fee returned')
        total += accumulator
        accumulator = accumulator * numerator // (denominator * term)
        term += 1
    return total // denominator

def next_excess(previous, used, target):
    previous, used, target = map(word, (previous, used, target))
    if target == 0:
        raise ValueError('target must be positive')
    return word(max(0, previous + used - target))

def unsafe_real_exponential(factor, numerator, denominator):
    # Negative control: a real exponential is not the integer algorithm.
    return int(factor * math.exp(numerator / denominator))
