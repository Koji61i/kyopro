# https://github.com/Koji61i/kyopro/blob/main/lib/data/hash_segtree.py
from random import randrange


class HashSegTree:
    """
    1 文字を変更しながら、部分文字列どうしを比べる (ローリングハッシュ)。各操作 O(log N)。間違える確率はほぼ 0

    h = HashSegTree(s)
    h.set(p, c)      # p 文字目を c に変える
    h.get(l, r)      # s[l:r] のハッシュ。同じ長さで値も同じなら、同じ文字列

    別の文字列で作ったものとも比べられる。回文判定は、逆順の文字列 t = s[::-1] でも作っておき
    h.get(l, r) == g.get(n - r, n - l) を調べる (変更は g.set(n - 1 - p, c) も行う)
    """

    MOD = (1 << 61) - 1
    BASE = randrange(1 << 30, MOD)

    def __init__(self, s):
        mod = self.MOD
        self.log = max(len(s) - 1, 0).bit_length()
        self.n = n = 1 << self.log
        self.pw = [self.BASE]  # pw[i] = BASE^(2^i)
        for _ in range(self.log):
            self.pw.append(self.pw[-1] ** 2 % mod)
        self.d = d = [0] * n + [ord(c) for c in s] + [0] * (n - len(s))
        k = n >> 1
        i = 0
        while k:
            p = self.pw[i]
            for j in range(k, 2 * k):
                d[j] = (d[2 * j] * p + d[2 * j + 1]) % mod
            k >>= 1
            i += 1

    def set(self, p, c):
        d = self.d
        k = p + self.n
        d[k] = ord(c)
        for p in self.pw[:self.log]:
            k >>= 1
            d[k] = (d[2 * k] * p + d[2 * k + 1]) % self.MOD

    def get(self, l, r):
        mod, d = self.MOD, self.d
        l += self.n
        r += self.n
        left = right = 0
        shift = 1  # BASE^(right に入れた文字数)
        i = 0
        while l < r:
            p = self.pw[i]
            if l & 1:
                left = (left * p + d[l]) % mod
                l += 1
            if r & 1:
                r -= 1
                right = (right + d[r] * shift) % mod
                shift = shift * p % mod
            l >>= 1
            r >>= 1
            i += 1
        return (left * shift + right) % mod
