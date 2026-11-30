import unittest
from dreamco_devops.policy import validate_release
class PolicyTests(unittest.TestCase):
 def test_staging(self):self.assertEqual(validate_release("staging","1.2.3",False),[])
 def test_production_approval(self):self.assertIn("production requires explicit approval",validate_release("production","1.2.3",False))
 def test_mutable_tag(self):self.assertIn("release must use an immutable version",validate_release("development","latest",True))
if __name__=="__main__":unittest.main()
