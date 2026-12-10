"""EIP4788 lookup identity model with trusted system updates, not a VM."""
ZERO=bytes(32)
U256=1<<256

class RootHistory:
    def __init__(self, size=8191):
        if type(size) is not int or size<=0: raise ValueError('size')
        self.size=size; self.tags={}; self.roots={}

    def system_write(self, timestamp, root):
        if type(timestamp) is not int or not 0<timestamp<U256:
            raise ValueError('trusted nonzero timestamp required')
        if type(root) is not bytes or len(root)!=32: raise ValueError('root width')
        index=timestamp%self.size
        self.tags[index]=timestamp; self.roots[index]=root

    def get(self, encoded_timestamp, *, check_tag=True):
        if type(encoded_timestamp) is not bytes or len(encoded_timestamp)!=32:
            raise ValueError('timestamp width')
        timestamp=int.from_bytes(encoded_timestamp,'big')
        if not timestamp: raise ValueError('zero timestamp')
        index=timestamp%self.size
        if check_tag and self.tags.get(index,0)!=timestamp:
            raise ValueError('timestamp not retained')
        return self.roots.get(index,ZERO)
