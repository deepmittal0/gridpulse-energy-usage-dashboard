import unittest
from energy_usage import consumption,cost
class TestEnergy(unittest.TestCase):
    def test_usage(self): self.assertEqual(consumption(20,91),71)
    def test_zero(self): self.assertEqual(consumption(20,20),0)
    def test_cost(self): self.assertEqual(cost(2,8),16)
    def test_reset(self):
        with self.assertRaises(ValueError): consumption(20,10)
    def test_start(self):
        with self.assertRaises(ValueError): consumption(-1,10)
    def test_rate(self):
        with self.assertRaises(ValueError): cost(5,-1)
