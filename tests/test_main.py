import unittest
from main import plan
class CutlistTests(unittest.TestCase):
 def test_packs_and_accounts_for_kerf(self):
  r=plan([60,40,30],100,2)
  self.assertEqual(len(r),2)
  self.assertAlmostEqual(sum(x["used"] for x in r),134)
 def test_rejects_oversized_piece(self):
  with self.assertRaises(ValueError): plan([101],100)
 def test_rejects_zero_length(self):
  with self.assertRaises(ValueError): plan([0],100)
if __name__=="__main__": unittest.main()
