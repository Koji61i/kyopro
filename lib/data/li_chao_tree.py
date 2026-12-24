# https://github.com/Koji61i/kyopro/blob/main/lib/data/li_chao_tree.py
from bisect import bisect_left


class LiChaoTree:
    """
    直線 y = ax + b を追加しながら、x での最小値を答える。追加する順番は自由
    直線の追加・取得 O(log N)、線分の追加 O(log^2 N)。最大値が欲しいときは a と b の符号を逆にする

    t = LiChaoTree(xs)           # xs = 後で聞く x をすべて (順不同・重複可)
    t.add_line(a, b)
    t.add_segment(a, b, l, r)    # l <= x < r の範囲だけに追加
    t.min(x)                     # 直線がなければ INF
    """

    INF = 1 << 60

    def __init__(self, xs):
        self.xs = xs = sorted(set(xs))
        self.n = 1 << max(len(xs) - 1, 0).bit_length()
        self.pad = xs + [xs[-1]] * (self.n - len(xs))
        self.a = [0] * (2 * self.n)
        self.b = [self.INF] * (2 * self.n)

    def _add(self, k, a, b):
        # 頂点 k が受け持つ範囲 [l, r)
        h = self.n.bit_length() - k.bit_length()
        l = (k << h) - self.n
        r = l + (1 << h)
        A, B, xs = self.a, self.b, self.pad
        while True:
            m = (l + r) >> 1
            if a * xs[m] + b < A[k] * xs[m] + B[k]:
                a, b, A[k], B[k] = A[k], B[k], a, b
            if r - l == 1:
                return
            if a * xs[l] + b < A[k] * xs[l] + B[k]:
                k = 2 * k
                r = m
            elif a * xs[r - 1] + b < A[k] * xs[r - 1] + B[k]:
                k = 2 * k + 1
                l = m
            else:
                return

    def add_line(self, a, b):
        self._add(1, a, b)

    def add_segment(self, a, b, l, r):
        l = bisect_left(self.xs, l) + self.n
        r = bisect_left(self.xs, r) + self.n
        while l < r:
            if l & 1:
                self._add(l, a, b)
                l += 1
            if r & 1:
                r -= 1
                self._add(r, a, b)
            l >>= 1
            r >>= 1

    def min(self, x):
        k = bisect_left(self.xs, x) + self.n
        res = self.INF
        while k:
            y = self.a[k] * x + self.b[k]
            if y < res:
                res = y
            k >>= 1
        return res
