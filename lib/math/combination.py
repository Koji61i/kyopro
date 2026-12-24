# https://github.com/Koji61i/kyopro/blob/main/lib/math/combination.py
class Combination:
    """
    階乗を前計算して、nCr などを mod で求める。構築 O(N)、各計算 O(1)

    N は使う n の最大値、mod は N より大きい素数

    c = Combination(10**6)
    c.C(n, r)  # n 個から r 個選ぶ
    c.P(n, r)  # n 個から r 個選んで並べる
    c.H(n, r)  # n 種類から重複を許して r 個選ぶ (N は n + r - 1 以上が必要)
    """

    def __init__(self, N, mod=998244353):
        self.mod = mod
        self.fact = fact = [1] * (N + 1)
        for i in range(1, N + 1):
            fact[i] = fact[i - 1] * i % mod
        self.inv_fact = inv = [1] * (N + 1)
        inv[N] = pow(fact[N], -1, mod)
        for i in range(N, 0, -1):
            inv[i - 1] = inv[i] * i % mod

    def C(self, n, r):
        if r < 0 or n < r:
            return 0
        return self.fact[n] * self.inv_fact[r] % self.mod * self.inv_fact[n - r] % self.mod

    def P(self, n, r):
        if r < 0 or n < r:
            return 0
        return self.fact[n] * self.inv_fact[n - r] % self.mod

    def H(self, n, r):
        if n == 0:
            return 1 if r == 0 else 0
        return self.C(n + r - 1, r)
