# https://github.com/Koji61i/kyopro/blob/main/lib/math/prime_factor.py
def factorize(n):
    """
    n (>= 1) の素因数分解を (素因数, 指数) の昇順で返す。篩なしで 1 個だけ調べる用。O(√n)
    """
    res = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            res.append((p, e))
        p += 1
    if n > 1:
        res.append((n, 1))
    return res


def divisors(n):
    """n (>= 1) の約数を昇順で返す。O(√n)"""
    small, large = [], []
    d = 1
    while d * d <= n:
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
        d += 1
    return small + large[::-1]
