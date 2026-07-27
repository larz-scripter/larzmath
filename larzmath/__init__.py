"""larzmath - math worked out step by step (GCD, primes, long division). Zero deps."""
from larzmath.mathsteps import (gcd, lcm, factorize, is_prime, primes_up_to,
                                explain_gcd, explain_factorize, long_division,
                                LongDivision, MathError)
__version__ = "0.1.0"
__all__ = ["gcd", "lcm", "factorize", "is_prime", "primes_up_to",
           "explain_gcd", "explain_factorize", "long_division",
           "LongDivision", "MathError"]
