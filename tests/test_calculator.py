import unittest
import sys
import os

# Add the parent directory to the path so we can import the calculator module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from interest_calculator import calculator

class TestCalculator(unittest.TestCase):

    def test_calculate_simple_interest(self):
        self.assertAlmostEqual(calculator.calculate_simple_interest(1000, 0.05, 2), 100)
        self.assertAlmostEqual(calculator.calculate_simple_interest(500, 0.07, 10), 350)
        self.assertAlmostEqual(calculator.calculate_simple_interest(1200, 0.03, 1), 36)

    def test_calculate_compound_interest(self):
        # Test annual compounding
        self.assertAlmostEqual(calculator.calculate_compound_interest(1000, 0.05, 2, 1), 1102.50)
        # Test semi-annual compounding
        self.assertAlmostEqual(calculator.calculate_compound_interest(1000, 0.05, 2, 2), 1103.81, places=2)
        # Test quarterly compounding
        self.assertAlmostEqual(calculator.calculate_compound_interest(1000, 0.05, 2, 4), 1104.49, places=2)
        # Test monthly compounding
        self.assertAlmostEqual(calculator.calculate_compound_interest(500, 0.07, 10, 12), 1004.83, places=2)

if __name__ == '__main__':
    unittest.main()