# https://github.com/Koji61i/kyopro/blob/main/lib/data/slope_trick.py
from heapq import heappush, heappushpop


class SlopeTrick:
    """
    下に凸な折れ線関数 f(x) を管理する。最初は f(x) = 0。各操作 O(log N)

    f = SlopeTrick()
    f.min                # f の最小値
    f.argmin()           # 最小になる x の範囲 (l, r)。端がなければ -INF, INF
    f.add_const(c)       # f(x) += c
    f.add_right(a)       # f(x) += max(0, x - a)
    f.add_left(a)        # f(x) += max(0, a - x)
    f.add_abs(a)         # f(x) += |x - a|
    f.shift(a, b)        # f(x) を min(f(y)) (x - b <= y <= x - a) に変える。a <= b。a = b なら平行移動
    f.prefix_min()       # f(x) を min(f(y)) (y <= x) に変える
    f.suffix_min()       # f(x) を min(f(y)) (x <= y) に変える
    f.eval(x)            # f(x) の値。O(N)
    """

    INF = 1 << 60

    def __init__(self):
        self.min = 0
        self.L = []  # 傾きが負の側の折れ点 (符号を逆にして入れる)
        self.R = []  # 傾きが正の側の折れ点
        self.dl = 0
        self.dr = 0

    def argmin(self):
        l = -self.L[0] + self.dl if self.L else -self.INF
        r = self.R[0] + self.dr if self.R else self.INF
        return l, r

    def add_const(self, c):
        self.min += c

    def add_right(self, a):
        self.min += max(0, self.argmin()[0] - a)
        x = -heappushpop(self.L, -(a - self.dl)) + self.dl
        heappush(self.R, x - self.dr)

    def add_left(self, a):
        self.min += max(0, a - self.argmin()[1])
        x = heappushpop(self.R, a - self.dr) + self.dr
        heappush(self.L, -(x - self.dl))

    def add_abs(self, a):
        self.add_right(a)
        self.add_left(a)

    def shift(self, a, b):
        self.dl += a
        self.dr += b

    def prefix_min(self):
        self.R = []

    def suffix_min(self):
        self.L = []

    def eval(self, x):
        return (self.min + sum(max(0, -l + self.dl - x) for l in self.L)
                + sum(max(0, x - r - self.dr) for r in self.R))
