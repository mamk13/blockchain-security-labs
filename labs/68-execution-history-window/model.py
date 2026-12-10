"""EIP2935 sequential post-activation model; current height is trusted."""
ZERO=bytes(32)

class BlockHistory:
    def __init__(self, activation=1, window=8191):
        if type(activation) is not int or activation<1 or type(window) is not int or window<1:
            raise ValueError('configuration')
        self.window=window;self.current=activation-1;self.slots={}

    def begin_block(self, number, parent_hash):
        if type(number) is not int or number!=self.current+1:
            raise ValueError('sequential trusted blocks required')
        if type(parent_hash) is not bytes or len(parent_hash)!=32:raise ValueError('hash width')
        self.slots[(number-1)%self.window]=parent_hash
        self.current=number

    def get(self, encoded_number, *, check_window=True):
        if type(encoded_number) is not bytes or len(encoded_number)!=32:raise ValueError('number width')
        n=int.from_bytes(encoded_number,'big')
        if check_window and not max(0,self.current-self.window)<=n<self.current:
            raise ValueError('outside history window')
        return self.slots.get(n%self.window,ZERO)
