U256=(1<<256)-1
CAPACITY=4096
def number(n):
    if type(n) is not int or not 0<=n<=U256: raise ValueError('uint256')
def memory_cost(words): return 3*words+words*words//512
class Frame:
    def __init__(self): self.data=b''
    def complete_call(self,data,*,success=True,creation=False):
        # Outcomes and bytes are trusted call-result fixtures, not executed code.
        self.data=b'' if creation and success else bytes(data)
    def copy(self,memory,dst,offset,length,gas,*,unsafe=False):
        for n in (dst,offset,length,gas): number(n)
        if len(memory)%32 or len(memory)>CAPACITY: raise ValueError('memory fixture')
        if not unsafe and (offset>len(self.data) or length>len(self.data)-offset):
            raise IndexError('return-data source interval')
        end=len(memory) if length==0 else max(len(memory),((dst+length+31)//32)*32)
        cost=3+3*((length+31)//32)+memory_cost(end//32)-memory_cost(len(memory)//32)
        if gas<cost: raise MemoryError('selected gas')
        if end>CAPACITY: raise ValueError('model capacity, not an EVM limit')
        if length==0: return bytes(memory),gas-cost
        data=self.data[offset:offset+length]
        if unsafe: data=data.ljust(length,b'\0')
        out=bytearray(memory)+bytearray(end-len(memory));out[dst:dst+length]=data
        return bytes(out),gas-cost
