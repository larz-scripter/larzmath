"""larzmath test suite - pure stdlib unittest, zero dependencies."""
import unittest
from larzmath import (gcd, lcm, factorize, is_prime, primes_up_to,
                      explain_gcd, explain_factorize, long_division, MathError)


class TestGcdLcm(unittest.TestCase):
    def test_gcd(self):
        self.assertEqual(gcd(48, 18), 6)
        self.assertEqual(gcd(17, 5), 1)
        self.assertEqual(gcd(10, 0), 10)
        self.assertEqual(gcd(-48, 18), 6)

    def test_lcm(self):
        self.assertEqual(lcm(4, 6), 12)
        self.assertEqual(lcm(0, 5), 0)

    def test_explain_gcd_shows_euclid(self):
        text = explain_gcd(48, 18)
        self.assertIn("48 = 18 x 2 + 12", text)
        self.assertIn("gcd = 6", text)


class TestPrimes(unittest.TestCase):
    def test_factorize(self):
        self.assertEqual(factorize(60), [2, 2, 3, 5])
        self.assertEqual(factorize(7), [7])
        self.assertEqual(factorize(2), [2])

    def test_factorize_too_small(self):
        self.assertRaises(MathError, factorize, 1)

    def test_explain_factorize(self):
        text = explain_factorize(60)
        self.assertIn("60 = 2 x 2 x 3 x 5", text)
        self.assertIn("7 is prime", explain_factorize(7))

    def test_is_prime(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(97))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(100))

    def test_primes_up_to(self):
        self.assertEqual(primes_up_to(20), [2, 3, 5, 7, 11, 13, 17, 19])
        self.assertEqual(primes_up_to(1), [])


class TestLongDivision(unittest.TestCase):
    def test_result(self):
        r = long_division(127, 4)
        self.assertEqual(r.quotient, 31)
        self.assertEqual(r.remainder, 3)
        self.assertEqual(r.quotient * 4 + r.remainder, 127)

    def test_report_shows_steps(self):
        r = long_division(127, 4)
        self.assertIn("Long division: 127 / 4", r.report())
        self.assertIn("31 remainder 3", r.report())

    def test_divide_by_zero(self):
        self.assertRaises(MathError, long_division, 10, 0)

    def test_negative_dividend(self):
        self.assertRaises(MathError, long_division, -10, 3)


if __name__ == "__main__":
    unittest.main()
