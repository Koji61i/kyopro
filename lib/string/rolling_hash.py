# https://github.com/Koji61i/kyopro/blob/main/lib/string/rolling_hash.py
from random import randrange


class RollingHash:
    """
    部分文字列が等しいかを O(1) で比べる。構築 O(N)
    文字列のほか、0 以上の整数のリストにも使える

    比べる文字列はすべて同じ base を使う (クラス全体で共通なので、普通は気にしなくてよい)

    h = RollingHash(s)
    h.get(l, r)              # s[l:r] のハッシュ値
    h.get(a, b) == h.get(c, d)
    RollingHash.lcp(h1, i, h2, j)  # s1[i:] と s2[j:] の、先頭から一致する長さ。O(log N)
    """
    MOD = (1 << 61) - 1
    BASE = randrange(10 ** 9, MOD - 1)
    power = [1]

    def __init__(self, s):
        MOD, BASE, power = self.MOD, self.BASE, self.power
        while len(power) <= len(s):
            power.append(power[-1] * BASE % MOD)
        self.h = h = [0]
        for c in s:
            h.append((h[-1] * BASE + (ord(c) if isinstance(c, str) else c + 1)) % MOD)

    def get(self, l, r):
        return (self.h[r] - self.h[l] * self.power[r - l]) % self.MOD

    @staticmethod
    def lcp(h1, i, h2, j):
        ok = 0
        ng = min(len(h1.h) - 1 - i, len(h2.h) - 1 - j) + 1
        while ng - ok > 1:
            mid = (ok + ng) // 2
            if h1.get(i, i + mid) == h2.get(j, j + mid):
                ok = mid
            else:
                ng = mid
        return ok
