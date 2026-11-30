MAX_CODE=24576
def admit(initcode_size,runtime,gas,registry,address,*,unsafe=False):
    if type(initcode_size) is not int or initcode_size<0 or type(gas) is not int or gas<0 or type(runtime) is not bytes:
        raise ValueError('fixture')
    if address in registry: raise ValueError('registry collision policy')
    if (initcode_size if unsafe else len(runtime))>MAX_CODE: raise ValueError('runtime size')
    if not unsafe and runtime[:1]==b'\xef': raise ValueError('selected legacy prefix')
    deposit=200*len(runtime)
    if unsafe: registry[address]=runtime
    if gas<deposit: raise MemoryError('code deposit subtotal')
    if not unsafe: registry[address]=runtime
    return gas-deposit
