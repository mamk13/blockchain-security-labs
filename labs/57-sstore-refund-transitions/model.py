"""Selected warm-slot EIP-2200 transitions with EIP-2929/3529 constants."""
from dataclasses import dataclass
U256=2**256
READ,SET,RESET,CLEAR=100,20000,2900,4800
def uint(n):
    if type(n) is not int or not 0 <= n < U256:
        raise ValueError('uint256 required')
@dataclass
class Slot:
    original: int
    current: int
    refund: int = 0
    spent: int = 0
    def write(self,new,gasleft,*,vulnerable=False):
        for n in (self.original,self.current,new): uint(n)
        if type(gasleft) is not int or gasleft < 0: raise ValueError('invalid gas')
        if gasleft <= 2300: raise ValueError('stipend gate')
        o,c=self.original,self.current
        delta=0
        if c==new: cost=READ
        elif o==c:
            cost=SET if o==0 else RESET
            if o!=0 and new==0: delta+=CLEAR
        else:
            cost=READ
            if o!=0:
                if c==0: delta-=CLEAR
                if new==0: delta+=CLEAR
            if o==new: delta+=(SET if o==0 else RESET)-READ
        if cost>gasleft: raise ValueError('selected gas shortfall')
        # A frame delta may be negative; clamping each write loses cancellation.
        self.refund = self.refund+max(delta,0) if vulnerable else self.refund+delta
        self.current=new; self.spent+=cost
        return cost,delta
