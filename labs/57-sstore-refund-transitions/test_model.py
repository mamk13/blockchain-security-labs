import copy,itertools,unittest
from model import Slot,U256
class Tests(unittest.TestCase):
 def test_clear_then_recreate(self):
  s=Slot(1,1);self.assertEqual(s.write(0,10000),(2900,4800));self.assertEqual(s.write(2,10000),(100,-4800));self.assertEqual(s.refund,0)
 def test_negative_control_keeps_cancelled_credit(self):
  s=Slot(1,1);s.write(0,10000,vulnerable=True);s.write(2,10000,vulnerable=True);self.assertEqual(s.refund,4800)
 def test_zero_original_restore(self):
  s=Slot(0,0);s.write(1,20000);s.write(0,2400);self.assertEqual((s.spent,s.refund),(20100,19900))
 def test_nonzero_restore(self):
  s=Slot(1,1);s.write(2,3000);s.write(1,2400);self.assertEqual((s.spent,s.refund),(3000,2800))
 def test_noop_no_refund(self):
  s=Slot(1,1);self.assertEqual(s.write(1,2301),(100,0));self.assertEqual(s.refund,0)
 def test_dirty_frame_negative(self):
  s=Slot(1,0);s.write(2,2400);self.assertEqual(s.refund,-4800)
 def test_stipend_even_noop(self):
  for g in (0,100,2300):
   s=Slot(0,0);before=copy.deepcopy(vars(s))
   with self.assertRaises(ValueError):s.write(0,g)
   self.assertEqual(vars(s),before)
 def test_shortfall_atomic(self):
  s=Slot(0,0)
  with self.assertRaises(ValueError):s.write(1,19999)
  self.assertEqual(vars(s),dict(original=0,current=0,refund=0,spent=0))
 def test_invalid_uint_atomic(self):
  for n in (-1,U256,True,1.5):
   s=Slot(0,0)
   with self.assertRaises(ValueError):s.write(n,30000)
   self.assertEqual(s.current,0)
 def test_sequence_net_cost_oracle(self):
  # For one initially clean slot, final original/zero/nonzero class fixes net cost.
  for original in range(3):
   for sequence in itertools.product(range(3),repeat=4):
    s=Slot(original,original)
    for n in sequence:s.write(n,30000)
    # Counts of no-ops before first dirtying can change gross path cost. Instead
    # compare incremental net cost to the direct transition plus READ per extra write.
    direct=Slot(original,original);direct.write(sequence[-1],30000)
    self.assertEqual(s.spent-s.refund,direct.spent-direct.refund+300)
if __name__=='__main__':unittest.main()
