import unittest
from hashlib import sha256
from model import calculate,verify
def h(a,b):return sha256(a+b).digest()
A,B,C,D=[bytes([i])*32 for i in range(1,5)]
class TestBranch(unittest.TestCase):
    def test_four_leaf_manual_tree(self):
        root=h(h(A,B),h(C,D))
        for leaf,proof,index in [(A,[B,h(C,D)],4),(B,[A,h(C,D)],5),(C,[D,h(A,B)],6),(D,[C,h(A,B)],7)]:
            self.assertTrue(verify(leaf,proof,index,root))
    def test_position_changes_answer(self):
        self.assertNotEqual(calculate(B,[A],2),calculate(B,[A],3))
    def test_exact_depth(self):
        for branch,index in [([],2),([A],4),([A,B],2)]:
            with self.assertRaises(ValueError):calculate(C,branch,index)
    def test_extra_root_bit_negative_control(self):
        root=h(A,B)
        self.assertEqual(calculate(A,[B],4,check_depth=False),root)
        with self.assertRaises(ValueError):calculate(A,[B],4)
    def test_root_identity(self):self.assertTrue(verify(A,[],1,A))
    def test_wrong_root(self):self.assertFalse(verify(A,[B],2,C))
    def test_branch_order(self):
        self.assertNotEqual(calculate(A,[B,C],4),calculate(A,[C,B],4))
    def test_node_widths(self):
        for leaf,proof,root in [(b'x',[B],A),(A,[b'x'],B),(A,[B],b'x')]:
            with self.assertRaises(ValueError):verify(leaf,proof,2,root)
    def test_model_work_bounds(self):
        for index in [0,-1,True,1<<33]:
            with self.assertRaises(ValueError):calculate(A,[],index)
        with self.assertRaises(ValueError):calculate(A,[B]*33,1<<32)
    def test_all_small_tree_positions(self):
        for depth in range(1,7):
            leaves=[i.to_bytes(32,'little') for i in range(1<<depth)]
            levels=[leaves]
            while len(levels[-1])>1:
                row=levels[-1];levels.append([h(row[i],row[i+1]) for i in range(0,len(row),2)])
            for position,leaf in enumerate(leaves):
                pos=position;proof=[]
                for row in levels[:-1]:proof.append(row[pos^1]);pos//=2
                self.assertTrue(verify(leaf,proof,(1<<depth)+position,levels[-1][0]))
