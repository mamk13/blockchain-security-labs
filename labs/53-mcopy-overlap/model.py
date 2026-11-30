U256=(1<<256)-1
CAPACITY=4096
def number(n):
    if type(n) is not int or not 0<=n<=U256: raise ValueError('uint256')
def memory_cost(words): return 3*words+words*words//512
def plan(memory,dst,src,length,gas):
    for n in (dst,src,length,gas): number(n)
    if len(memory)%32 or len(memory)>CAPACITY: raise ValueError('memory fixture')
    end=len(memory) if length==0 else max(len(memory),((max(dst+length,src+length)+31)//32)*32)
    cost=3+3*((length+31)//32)+memory_cost(end//32)-memory_cost(len(memory)//32)
    if gas<cost: raise MemoryError('selected gas')
    if end>CAPACITY: raise ValueError('model capacity, not an EVM limit')
    return end,cost
def mcopy(memory,dst,src,length,gas,*,unsafe=False):
    end,cost=plan(memory,dst,src,length,gas)
    if length==0: return bytes(memory),gas-cost
    out=bytearray(memory)+bytearray(end-len(memory))
    if unsafe:
        for i in range(length): out[dst+i]=out[src+i]
    else:
        # Snapshot semantics are suitable for this bounded teaching model only.
        out[dst:dst+length]=bytes(out[src:src+length])
    return bytes(out),gas-cost
