import unittest
from model import Row,export
ROWS=[Row('alice','a1',5,'alice.invalid'),Row('bob','b1',9,'bob.invalid'),Row('alice','a2',7,'alice.invalid')]
class TestExport(unittest.TestCase):
    def test_subject_rows_and_count(self):
        self.assertEqual(export(ROWS,'alice',['reference']),{'count':2,'rows':[{'reference':'a1'},{'reference':'a2'}]})
    def test_fields_do_not_replace_scope_negative(self):
        bad=export(ROWS,'alice',['amount'],check_scope=False)
        self.assertEqual(bad['count'],3);self.assertEqual(len(export(ROWS,'alice',['amount'])['rows']),2)
    def test_scope_before_pagination(self):
        self.assertEqual(export(ROWS,'bob',['reference'],1)['rows'],[{'reference':'b1'}])
    def test_no_global_count(self):self.assertEqual(export(ROWS,'absent',['reference'])['count'],0)
    def test_deny_columns(self):
        for fields in [['email'],['subject'],['reference','email'],['unknown']]:
            with self.assertRaises(ValueError):export(ROWS,'alice',fields)
    def test_limit_zero(self):self.assertEqual(export(ROWS,'alice',['reference'],0),{'count':2,'rows':[]})
    def test_no_input_mutation(self):
        rows=list(ROWS);out=export(rows,'alice',['amount']);out['rows'][0]['amount']=100
        self.assertEqual(rows,ROWS);self.assertEqual(rows[0].amount,5)
    def test_invalid_context(self):
        for subject in ['',None]:
            with self.assertRaises(ValueError):export(ROWS,subject,['amount'])
    def test_bad_paging_and_duplicates(self):
        for n in [-1,True,101]:
            with self.assertRaises(ValueError):export(ROWS,'alice',['amount'],n)
        with self.assertRaises(ValueError):export(ROWS,'alice',['amount','amount'])
    def test_interleaving_invariant(self):
        for foreign in range(30):
            rows=[Row('bob',str(i),99,'foreign.invalid') for i in range(foreign)]+ROWS
            self.assertEqual(export(rows,'alice',['reference','amount'],1),export(ROWS,'alice',['reference','amount'],1))
