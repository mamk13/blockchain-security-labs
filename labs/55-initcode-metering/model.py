MAX_INITCODE=49152
class TransactionInvalid(ValueError): pass
class InstructionAbort(ValueError): pass
def prepare(size,kind,gas,trace,*,unsafe=False):
    if type(size) is not int or size<0 or type(gas) is not int or gas<0: raise ValueError('fixture')
    if kind not in ('tx','create','create2'): raise ValueError('kind')
    reject=TransactionInvalid if kind=='tx' else InstructionAbort
    if not unsafe and size>MAX_INITCODE: raise reject('initcode size')
    words=size//32 if unsafe else (size+31)//32
    # CREATE2 includes its existing hash-word charge in this selected subtotal.
    charge=(2+(6 if kind=='create2' else 0))*words
    if gas<charge: raise reject('selected pre-execution gas')
    trace.append('constructor may start')
    return charge,gas-charge
