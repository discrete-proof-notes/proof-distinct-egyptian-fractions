"""Finite independent check for the same-length denominator divisibility theorem."""
from fractions import Fraction
from math import lcm


def representations(remainder, count, lower):
    if count == 1:
        if remainder.numerator == 1 and remainder.denominator >= lower:
            yield (remainder.denominator,)
        return
    a, b = remainder.as_integer_ratio()
    for d in range(max(lower, b//a+1), count*b//a+1):
        for tail in representations(remainder - Fraction(1,d), count-1, d):
            yield (d, *tail)


if __name__ == "__main__":
    for n in range(3, 7):
        every = set()
        distinct = set()
        trials = 0
        for denominators in representations(Fraction(1), n, 1):
            trials += 1
            common = lcm(*denominators)
            every.add(common)
            if len(set(denominators)) == n:
                distinct.add(common)
        exceptions = {m for m in every - distinct if not any(d % m == 0 for d in distinct)}
        if n == 3:
            assert exceptions == {4} and (lcm(*distinct), lcm(*every)) == (6,12)
        else:
            assert not exceptions and lcm(*distinct) == lcm(*every)
        print(f"n={n}: {trials} representations, {len(every)} different common denominators,"
              f" {len(exceptions)} without a distinct multiple.")
