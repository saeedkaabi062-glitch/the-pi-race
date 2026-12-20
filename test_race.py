import math
import unittest
from pi_race import estimates, STEPS


class TestRace(unittest.TestCase):
    def test_single_step(self):
        for value, expected in zip(estimates(1).values(), [64, 2*math.sqrt(3), math.sqrt(6), 8/3]):
            self.assertAlmostEqual(value, expected)

    def test_bounds(self):
        for n in STEPS:
            values = estimates(n)
            self.assertLess(values['Basel'], math.pi)
            self.assertLess(values['Wallis'], math.pi)
            self.assertGreater(values['Quarter-circle'], math.pi)

    def test_gaussian_limit(self):
        self.assertAlmostEqual(estimates(5000)['Gaussian'], math.pi * math.erf(4)**2, places=11)

    def test_invalid(self):
        self.assertRaises(ValueError, estimates, 0)
