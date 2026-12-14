"""Replay the exact-rational checks for two-place centered insertion."""

from fractions import Fraction
from itertools import product
import json
from math import prod
import sys


PROFILE_TOP = 4
PROFILE_INTEGRAL = Fraction(9, 2)
PRIME_SETS = ((), (3,), (5, 7), (3, 5, 7), (3, 5, 7, 11, 13, 17, 19))


def profile(radius):
    return (radius - 1) * (PROFILE_TOP - radius) if 1 < radius < PROFILE_TOP else 0


def dyadic_fold(radius):
    total = 0
    while radius < PROFILE_TOP:
        total += profile(radius)
        radius *= 2
    return total


def odd_sum(function, radius, primes=()):
    return sum(
        function(n * radius)
        for n in range(1, int(PROFILE_TOP / radius) + 1, 2)
        if all(n % p for p in primes)
    )


def centered(radius):
    return odd_sum(profile, radius) - PROFILE_INTEGRAL / (2 * radius)


def finite_euler_sum(radius, primes):
    return sum(
        (-1) ** sum(selected)
        * centered(radius * prod(p for p, take in zip(primes, selected) if take))
        for selected in product((0, 1), repeat=len(primes))
    )


def prime_density(primes):
    return prod(1 - Fraction(1, p) for p in primes)


def check(label, actual, expected, radius, primes=()):
    if actual != expected:
        raise ValueError(f"{label}: r={radius}, E={primes}, got {actual}, expected {expected}")


def replay():
    exhaustive_primes = PRIME_SETS[-1]
    observer_density = prime_density(exhaustive_primes)
    counts = {"dyadic_fold": 0, "sieve_centering": 0, "observed_column": 0}
    for numerator in range(1, 321):
        radius = Fraction(numerator, 64)
        check(
            "odd sum of the dyadic fold",
            odd_sum(dyadic_fold, radius),
            sum(profile(n * radius) for n in range(1, int(PROFILE_TOP / radius) + 1)),
            radius,
        )
        counts["dyadic_fold"] += 1
        for primes in PRIME_SETS:
            check(
                "finite Euler sum of the centered insertion",
                finite_euler_sum(radius, primes),
                odd_sum(profile, radius, primes) - prime_density(primes) * PROFILE_INTEGRAL / (2 * radius),
                radius,
                primes,
            )
            counts["sieve_centering"] += 1
        # The compact spatial mask is one on the support of this test column.
        observer = int(Fraction(1, 5) <= radius <= 5)
        check(
            "observed column past the finite prime threshold",
            observer * finite_euler_sum(radius, exhaustive_primes),
            profile(radius) - observer_density * PROFILE_INTEGRAL * observer / (2 * radius),
            radius,
            exhaustive_primes,
        )
        counts["observed_column"] += 1
    return {
        "arithmetic": "fractions.Fraction",
        "checks": counts,
        "observer_interval": ["1/5", "5"],
        "outside_s_prime_sets": PRIME_SETS,
        "profile": "(r-1)*(4-r) for 1 < r < 4, zero elsewhere",
        "profile_integral": str(PROFILE_INTEGRAL),
        "radii": {"denominator": 64, "first_numerator": 1, "last_numerator": 320},
        "status": "PASS",
        "total_checks": sum(counts.values()),
    }


if __name__ == "__main__":
    sys.stdout.buffer.write((json.dumps(replay(), indent=2, sort_keys=True) + "\n").encode("utf-8"))
