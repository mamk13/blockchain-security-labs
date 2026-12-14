"""Selected single-branch SSZ model, not a general SSZ decoder."""
from hashlib import sha256
def node(value):
    if type(value) is not bytes or len(value)!=32:raise ValueError('32-byte node required')
    return value
def calculate(leaf, branch, gindex, *, check_depth=True):
    if type(gindex) is not int or not 1<=gindex<1<<33:raise ValueError('model gindex bound')
    branch=tuple(branch)
    if len(branch)>32:raise ValueError('model work bound')
    if check_depth and len(branch)!=gindex.bit_length()-1:raise ValueError('depth mismatch')
    value=node(leaf)
    for level,sibling in enumerate(branch):
        sibling=node(sibling)
        value=sha256(sibling+value if (gindex>>level)&1 else value+sibling).digest()
    return value
def verify(leaf, branch, gindex, root):
    return calculate(leaf,branch,gindex)==node(root)
