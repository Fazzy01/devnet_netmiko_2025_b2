import unittest
from calc import add, sub, greeting

class TestCalculator(unittest.TestCase):

     def test_if_add_is_woring_as_expect(self):
          
          addCheck = add(20, 2)
          self.assertEqual(addCheck, 22)

     def test_if_sub_is_woring_as_expect(self):
          
          subCheck = sub(20, 2)
          self.assertEqual(subCheck, -18)

     def test_if_greerting_is_woring_as_expect(self):
          
          greetCheck = greeting("PRAISE")
          self.assertIn("WELCOME TO THIS PAGE ", greetCheck)
          
