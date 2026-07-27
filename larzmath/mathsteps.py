# -*- coding: utf-8 -*-
"""Math worked out step by step - the *how*, not just the answer.

Most maths libraries give you an answer. larzmath shows the working: the primes a
number breaks into, Euclid's algorithm running to a GCD, a long division carried
out digit by digit. It's a teaching tool - see *why* the answer is what it is.
Pure Python, zero dependencies.

    from larzmath import gcd, factorize, explain_gcd, explain_factorize, long_division

    gcd(48, 18)                    # 6
    print(explain_gcd(48, 18))     # Euclid's algorithm, step by step
    factorize(60)                  # [2, 2, 3, 5]
    print(explain_factorize(60))   # 60 = 2 x 30 = ... = 2 x 2 x 3 x 5
    print(long_division(127, 4).report())   # the carried-out long division
"""

__all__ = ["gcd", "lcm", "factorize", "is_prime", "primes_up_to",
           "explain_gcd", "explain_factorize", "long_division",
           "LongDivision", "MathError"]


class MathError(ValueError):
    """A value maths can't work with (e.g. dividing by zero, factorizing < 2)."""


def gcd(a, b):
    """Greatest common divisor of two integers (Euclid's algorithm)."""
    a, b = abs(int(a)), abs(int(b))
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Least common multiple of two integers."""
    a, b = int(a), int(b)
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def explain_gcd(a, b):
    """Show Euclid's algorithm finding gcd(a, b), line by line."""
    a0, b0 = abs(int(a)), abs(int(b))
    a, b = a0, b0
    lines = ["gcd(%d, %d) by Euclid's algorithm:" % (a0, b0)]
    if b == 0:
        lines.append("  the second number is 0, so gcd = %d" % a)
        return "\n".join(lines)
    while b:
        q, r = a // b, a % b
        lines.append("  %d = %d x %d + %d" % (a, b, q, r))
        a, b = b, r
    lines.append("Last non-zero remainder is %d, so gcd = %d" % (a, a))
    return "\n".join(lines)


def is_prime(n):
    """True if ``n`` is a prime number."""
    n = int(n)
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_up_to(n):
    """All primes up to and including ``n`` (Sieve of Eratosthenes)."""
    n = int(n)
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= n:
        if sieve[p]:
            for multiple in range(p * p, n + 1, p):
                sieve[multiple] = False
        p += 1
    return [i for i in range(2, n + 1) if sieve[i]]


def factorize(n):
    """The prime factors of ``n`` (>= 2), smallest first, with repeats."""
    n = int(n)
    if n < 2:
        raise MathError("factorize needs an integer >= 2, got %r" % n)
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def explain_factorize(n):
    """Show ``n`` being broken down into primes, one division at a time."""
    n0 = int(n)
    if n0 < 2:
        raise MathError("factorize needs an integer >= 2, got %r" % n0)
    n = n0
    lines = ["Prime factorization of %d:" % n0]
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            lines.append("  %d / %d = %d" % (n, d, n // d))
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
        if n == n0:
            lines.append("  %d is prime" % n)
    lines.append("%d = %s" % (n0, " x ".join(str(f) for f in factors)))
    return "\n".join(lines)


class LongDivision(object):
    """The result of a long division: quotient, remainder and the worked steps."""

    def __init__(self, dividend, divisor, quotient, remainder, steps):
        self.dividend = dividend
        self.divisor = divisor
        self.quotient = quotient
        self.remainder = remainder
        self.steps = steps

    def report(self):
        return "\n".join(self.steps)

    def __repr__(self):
        return ("LongDivision(%d / %d = %d remainder %d)"
                % (self.dividend, self.divisor, self.quotient, self.remainder))


def long_division(dividend, divisor):
    """Carry out ``dividend / divisor`` as long division (non-negative integers).

    Returns a :class:`LongDivision` whose ``report()`` shows each digit being
    brought down and divided - the way it's taught by hand.
    """
    dividend, divisor = int(dividend), int(divisor)
    if divisor <= 0:
        raise MathError("divisor must be a positive integer, got %r" % divisor)
    if dividend < 0:
        raise MathError("long_division works on non-negative dividends, got %r" % dividend)
    digits = str(dividend)
    steps = ["Long division: %d / %d" % (dividend, divisor)]
    quotient_digits = []
    cur = 0
    for ch in digits:
        cur = cur * 10 + int(ch)
        q = cur // divisor
        r = cur - q * divisor
        quotient_digits.append(str(q))
        steps.append("  bring down %s -> %d;  %d / %d = %d remainder %d"
                     % (ch, cur, cur, divisor, q, r))
        cur = r
    quotient = int("".join(quotient_digits))
    remainder = cur
    steps.append("Answer: %d / %d = %d remainder %d"
                 % (dividend, divisor, quotient, remainder))
    return LongDivision(dividend, divisor, quotient, remainder, steps)
