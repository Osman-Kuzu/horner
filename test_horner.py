import unittest
import horner as m

class T(unittest.TestCase):
    def test_quadratic(self):
        self.assertAlmostEqual(m.horner([2.0, 3.0, 1.0], 2.0), 12.0)

    def test_empty(self):
        with self.assertRaises(ValueError):
            m.horner([], 1.0)


    def test_derivative(self):
        self.assertAlmostEqual(m.horner_derivative([2.0, 3.0, 1.0], 2.0), 7.0)

if __name__ == "__main__":
    unittest.main()
