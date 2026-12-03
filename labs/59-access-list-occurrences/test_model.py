import copy,itertools,unittest
from model import process
A=b'a'*20;B=b'b'*20;K=b'k'*32;L=b'l'*32
class Tests(unittest.TestCase):
 def test_empty(self):self.assertEqual(process([]).gas,0)
 def test_duplicate_key_charged(self):
  r=process([[A,[K,K]]]);self.assertEqual((r.gas,len(r.slots)),(6200,1))
 def test_duplicate_address_charged(self):self.assertEqual(process([[A,[]],[A,[]]]).gas,4800)
 def test_negative_control_same_sets_wrong_cost(self):
  data=[[A,[K,K]],[A,[K]]];good,bad=process(data),process(data,vulnerable=True)
  self.assertEqual((good.addresses,good.slots),(bad.addresses,bad.slots));self.assertEqual((good.gas,bad.gas),(10500,4300))
 def test_key_bound_to_address(self):self.assertEqual(len(process([[A,[K]],[B,[K]]]).slots),2)
 def test_reordering_same_result(self):self.assertEqual(process([[A,[K]],[B,[L]]]),process([[B,[L]],[A,[K]]]))
 def test_late_invalid_input_untouched(self):
  data=[[A,[K]],[B,[b'x']]];before=copy.deepcopy(data)
  with self.assertRaises(ValueError):process(data)
  self.assertEqual(data,before)
 def test_exact_width_and_shapes(self):
  for data in ((),[[]],[[b'a',[]]],[[A,()]],[[A,[bytearray(K)]]],[[A,[b'k'*33]]]):
   with self.assertRaises(ValueError):process(data)
 def test_result_immutable(self):
  r=process([[A,[K]]]);self.assertIsInstance(r.addresses,frozenset);self.assertIsInstance(r.slots,frozenset)
 def test_occurrence_oracle(self):
  choices=[[A,[]],[A,[K]],[A,[K,K]],[B,[K,L]]]
  for sequence in itertools.product(choices,repeat=3):
   data=list(sequence);r=process(data)
   self.assertEqual(r.gas,2400*len(data)+1900*sum(len(x[1]) for x in data))
   self.assertEqual(r.slots,frozenset((a,k) for a,ks in data for k in ks))
if __name__=='__main__':unittest.main()
