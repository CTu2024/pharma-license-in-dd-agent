import pathlib,sys,unittest,json
ROOT=pathlib.Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from runner import *
class PharmaRoutes(unittest.TestCase):
 def test_stage_gate_always(self):
  _,d=load_config(ROOT);p,h=make_prompt(ROOT,d,'lead-dd','P1 stage claim.','preclinical','draft',route=['pharma-preclinical-tox'])
  self.assertIn('Classify each product version × indication × territory separately',p)
  self.assertIn('Not expected:',p);self.assertIn('Missing-expected',p);self.assertIn('pharma-stage-scope',h)
  self.assertIn('pharma-preclinical-tox',h);self.assertNotIn('pharma-clinical-data',h)
 def test_full_preserved_clinical_specialty(self):
  _,d=load_config(ROOT);p,h=make_prompt(ROOT,d,'specialist','P1 trial.','phase2','specialist',request={'skill':'pharma-clinical-data'})
  self.assertIn('amendments after unblinding',p);self.assertIn('pharma-clinical-data',h)
 def test_modality_overlay(self):
  _,d=load_config(ROOT);p,h=make_prompt(ROOT,d,'lead-dd','P1 gene therapy.','cell gene','draft',route=['pharma-cell-gene'])
  self.assertIn('pharma-cell-gene',h);self.assertIn('chain of identity',p.lower())
 def test_distinct_blind(self):
  _,d=load_config(ROOT)
  with self.assertRaises(Stop):make_prompt(ROOT,d,'red-team','P1','scope','red-first',prior={'memo':'seller conclusions'})
 def test_quanti_independent(self):
  _,d=load_config(ROOT);p,h=make_prompt(ROOT,d,'specialist','P1','phase2','specialist',request={'skill':'pharma-quantitative'})
  self.assertIn('Before seeing',p);self.assertIn('estimand',p)
 def test_no_case_data(self):
  for f in ROOT.rglob('*'):
   self.assertFalse('_ANSWER_KEY' in f.name or f.name=='MEMO_FINAL.md')
