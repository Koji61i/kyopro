# https://github.com/Koji61i/kyopro/blob/main/lib/math/eratosthenes.py
class Eratosthenes:
    """
    最小素因数の篩。n 以下の整数の素数判定・素因数分解・約数列挙をする。

    構築 O(n log log n) / is_prime O(1) / factorize O(log x)

    sieve = Eratosthenes(100)
    sieve.is_prime(7)    # True
    sieve.primes()       # [2, 3, 5, ..., 97]
    sieve.factorize(12)  # [(2, 2), (3, 1)]
    sieve.divisors(12)   # [1, 2, 3, 4, 6, 12]
    """

    def __init__(self, n):
        # min_factor[x] = x の最小の素因数 (x が素数なら x 自身)
        self.min_factor = mf = list(range(n + 1))
        p = 2
        while p * p <= n:
            if mf[p] == p:
                for x in range(p * p, n + 1, p):
                    if mf[x] == x:
                        mf[x] = p
            p += 1

    def is_prime(self, x):
        return x >= 2 and self.min_factor[x] == x

    def primes(self):
        """n 以下の素数を昇順に返す"""
        return [x for x, p in enumerate(self.min_factor) if x >= 2 and x == p]

    def factorize(self, x):
        """1 <= x <= n を素因数分解し、(素因数, 指数) を素因数の昇順に返す。x = 1 なら []"""
        assert 1 <= x < len(self.min_factor)
        res = []
        while x > 1:
            p = self.min_factor[x]
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            res.append((p, e))
        return res

    def divisors(self, x):
        """1 <= x <= n の約数を昇順に返す"""
        res = [1]
        for p, e in self.factorize(x):
            res = [d * p ** k for d in res for k in range(e + 1)]
        return sorted(res)
