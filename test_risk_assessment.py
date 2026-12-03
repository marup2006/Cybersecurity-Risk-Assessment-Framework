import unittest
from risk_calculator import RISK_QUESTIONS, assess_answers
from recommendations import get_recommendations
class Tests(unittest.TestCase):
 def answers(self,i): return {q["id"]:q["options"][i] for q in RISK_QUESTIONS}
 def test_strong(self):
  r=assess_answers(self.answers(0)); self.assertEqual((r["score"],r["level"]),(0,"Low"))
 def test_weak(self):
  r=assess_answers(self.answers(3)); self.assertEqual((r["score"],r["level"]),(100,"Critical"))
 def test_intermediate(self):
  r=assess_answers(self.answers(2)); self.assertEqual((r["score"],r["level"]),(67,"High"))
 def test_all_areas(self):
  r=assess_answers(self.answers(1)); self.assertEqual(len(r["details"]),8); self.assertEqual(r["score"],33)
 def test_mfa_recommendation(self):
  a=self.answers(0); a["mfa"]=RISK_QUESTIONS[1]["options"][3]; r=assess_answers(a); rec=get_recommendations(r["details"]); self.assertTrue(any(x["area"]=="Multi-factor authentication" for x in rec))
if __name__=="__main__": unittest.main()
