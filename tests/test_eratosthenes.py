import pytest
from eratosthenes import Eratosthenes


@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 8, 9, 10, 25, 2000])
def test_naive(n):
    sieve = Eratosthenes(n)
    primes = [x for x in range(2, n + 1) if all(x % d for d in range(2, x))]
    assert sieve.primes() == primes
    assert [x for x in range(n + 1) if sieve.is_prime(x)] == primes
    for x in range(1, n + 1):
        prod = 1
        for p, e in sieve.factorize(x):
            assert sieve.is_prime(p) and e >= 1
            prod *= p ** e
        assert prod == x
        factors = [p for p, _ in sieve.factorize(x)]
        assert factors == sorted(set(factors))
        assert sieve.divisors(x) == [d for d in range(1, x + 1) if x % d == 0]


def test_large():
    assert len(Eratosthenes(10 ** 6).primes()) == 78498


@pytest.mark.parametrize("x", [0, -1, 11])
def test_out_of_range(x):
    with pytest.raises(AssertionError):
        Eratosthenes(10).factorize(x)
