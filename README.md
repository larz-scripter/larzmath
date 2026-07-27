# larzmath

**Math worked out step by step — the *how*, not just the answer.**

Most maths libraries give you an answer. larzmath shows the working: the primes a
number breaks into, Euclid's algorithm running to a GCD, a long division carried
out digit by digit. A teaching tool, with zero dependencies.

## Install

```bash
pip install larzmath
```

## Use

```python
from larzmath import gcd, factorize, explain_gcd, explain_factorize, long_division

gcd(48, 18)                    # 6
print(explain_gcd(48, 18))     # Euclid's algorithm, line by line
factorize(60)                  # [2, 2, 3, 5]
print(explain_factorize(60))   # 60 = 2 x 2 x 3 x 5, one division at a time
print(long_division(127, 4).report())   # the worked long division
```

## Learn to code with Larz

Part of the **learn-to-code toolkit** in the [Larz stack](https://github.com/larz-scripter) —
see the [Learn to Code platform](https://larzos.com/learn/). Pairs with
[larzbase](https://github.com/larz-scripter/larzbase) and
[larzbits](https://github.com/larz-scripter/larzbits).

## Tests

```bash
python -m unittest discover -s tests -v   # 12 tests
```

## License

MIT (c) larz-scripter
