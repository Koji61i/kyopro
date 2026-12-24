# https://github.com/Koji61i/kyopro/blob/main/lib/data/range_add_sum.py
class RangeAddSum:
    """
    区間に加算、区間の和。遅延セグ木より速い。各操作 O(log N)

    r = RangeAddSum(n)   # 初期値はすべて 0。リストを渡すと、それが初期値になる
    r.add(l, r, x)       # a[l:r] のすべてに x を足す
    r.sum(l, r)          # a[l:r] の和
    """

    def __init__(self, a):
        if isinstance(a, int):
            a = [0] * a
        self.n = len(a)
        self.init = [0]
        for x in a:
            self.init.append(self.init[-1] + x)
        # 先頭 i 個の和 = init[i] + (b の和) * i - (c の和)
        self.b = [0] * (self.n + 1)
        self.c = [0] * (self.n + 1)

    def _add(self, l, x):
        y = l * x
        i = l + 1
        while i <= self.n:
            self.b[i] += x
            self.c[i] += y
            i += i & -i

    def add(self, l, r, x):
        self._add(l, x)
        self._add(r, -x)

    def _sum(self, r):
        s = t = 0
        i = r
        while i > 0:
            s += self.b[i]
            t += self.c[i]
            i -= i & -i
        return self.init[r] + s * r - t

    def sum(self, l, r):
        return self._sum(r) - self._sum(l)
