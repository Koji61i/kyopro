import random
from itertools import product
from math import comb, perm

import big_prime
import prime_factor
from base_convert import from_base, to_base
from combination import Combination
from floor_ranges import floor_ranges
from matrix import mat_mul, mat_pow, mat_vec
from xor_basis import XorBasis
from zeta import subset_sum, subset_sum_inv, superset_sum, superset_sum_inv


def naive_factorize(n):
    res = []
    for p in range(2, n + 1):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            res.append((p, e))
    return res


def test_factorize():
    for n in range(1, 2000):
        want = naive_factorize(n)
        assert prime_factor.factorize(n) == big_prime.factorize(n) == want
        assert prime_factor.divisors(n) == [d for d in range(1, n + 1) if n % d == 0]
        assert big_prime.is_prime(n) == (want == [(n, 1)])
    assert not big_prime.is_prime(0)


def test_big_prime():
    P, Q = 10 ** 9 + 7, 998244353
    assert big_prime.is_prime(P) and big_prime.is_prime(2 ** 61 - 1)
    for n, want in [(P * Q, [(Q, 1), (P, 1)]), (P * P, [(P, 2)]), (2 ** 61 - 1, [(2 ** 61 - 1, 1)]),
                    (2 ** 63, [(2, 63)]), (3 ** 39, [(3, 39)])]:
        assert big_prime.factorize(n) == want
    # 擬素数
    for n in [561, 3215031751, 3825123056546413051]:
        assert not big_prime.is_prime(n)
    for _ in range(100):
        n = random.randint(1, 10 ** 18)
        x = 1
        for p, e in big_prime.factorize(n):
            assert big_prime.is_prime(p)
            x *= p ** e
        assert x == n
    for _ in range(100):
        n = random.randint(1, 10 ** 9)
        assert big_prime.factorize(n) == prime_factor.factorize(n)


def test_combination():
    for mod in (998244353, 101):
        c = Combination(60, mod)
        for n in range(31):
            for r in range(-1, 31):
                assert c.C(n, r) == (comb(n, r) % mod if r >= 0 else 0)
                assert c.P(n, r) == (perm(n, r) % mod if r >= 0 else 0)
                if r >= 0:
                    assert c.H(n, r) == (comb(n + r - 1, r) % mod if n else int(r == 0))


def test_matrix():
    for _ in range(100):
        n, m, k = (random.randint(1, 4) for _ in range(3))
        mod = random.choice([998244353, 7, 1])
        A = [[random.randrange(-9, 10) for _ in range(m)] for _ in range(n)]
        B = [[random.randrange(-9, 10) for _ in range(k)] for _ in range(m)]
        assert mat_mul(A, B, mod) == [[sum(A[i][x] * B[x][j] for x in range(m)) % mod
                                       for j in range(k)] for i in range(n)]
        x = [row[0] for row in B]
        assert mat_vec(A, x, mod) == [r[0] for r in mat_mul(A, [[v] for v in x], mod)]
        S = [[random.randrange(mod) for _ in range(n)] for _ in range(n)]
        P = [[int(i == j) % mod for j in range(n)] for i in range(n)]
        for e in range(8):
            assert mat_pow(S, e, mod) == P
            P = mat_mul(P, S, mod)


def test_base_convert():
    for b in range(2, 17):
        for n in range(500):
            d = to_base(n, b)
            assert from_base(d, b) == n and all(0 <= x < b for x in d)
            assert n == 0 or d[0] != 0
    assert to_base(6, 2) == [1, 1, 0]


def test_xor_basis():
    for _ in range(500):
        b = XorBasis()
        s = {0}
        for _ in range(random.randint(0, 6)):
            x = random.randrange(32)
            assert b.add(x) == (x not in s)
            s |= {x ^ y for y in s}
        assert len(s) == 2 ** len(b)
        assert {x for x in range(64) if b.contains(x)} == s
        for x in range(64):
            assert b.max(x) == max(x ^ y for y in s)


def test_zeta():
    for n in range(6):
        N = 1 << n
        f = [random.randint(-9, 9) for _ in range(N)]
        g, h = subset_sum(f), superset_sum(f)
        assert g == [sum(f[t] for t in range(N) if t & s == t) for s in range(N)]
        assert h == [sum(f[t] for t in range(N) if t & s == s) for s in range(N)]
        assert subset_sum_inv(g) == f == superset_sum_inv(h)


def test_floor_ranges():
    for n in range(300):
        got = [(i, q) for l, r, q in floor_ranges(n) for i in range(l, r + 1)]
        assert got == [(i, n // i) for i in range(1, n + 1)]
        qs = [q for _, _, q in floor_ranges(n)]
        assert len(qs) == len(set(qs))
