# https://github.com/Koji61i/kyopro/blob/main/lib/data/rectangle_sum.py
from bisect import bisect_left


class RectangleSum:
    """
    平面上の点に加算、長方形の和。座標は大きくてよいが、加算する点を先にすべて渡しておく
    構築 O(N log N)、各操作 O(log^2 N)。N, Q <= 5 * 10^4 くらいが目安
    点を全部足してから質問するだけなら、rectangle_sum_static の方がずっと速い

    r = RectangleSum(points)   # points = [(x, y), ...] 後で add する点をすべて
    r.add(x, y, v)
    r.sum(x1, y1, x2, y2)      # x1 <= x < x2, y1 <= y < y2 の和
    """

    def __init__(self, points):
        self.xs = xs = sorted({x for x, _ in points})
        self.n = n = len(xs)
        idx = {x: i + 1 for i, x in enumerate(xs)}
        self.ys = ys = [[] for _ in range(n + 1)]
        for x, y in sorted(set(points), key=lambda p: p[1]):
            i = idx[x]
            while i <= n:
                if not ys[i] or ys[i][-1] != y:
                    ys[i].append(y)
                i += i & -i
        self.d = [[0] * (len(y) + 1) for y in ys]

    def add(self, x, y, v):
        i = bisect_left(self.xs, x) + 1
        while i <= self.n:
            d = self.d[i]
            j = bisect_left(self.ys[i], y) + 1
            while j < len(d):
                d[j] += v
                j += j & -j
            i += i & -i

    def _sum(self, i, y1, y2):
        s = 0
        while i:
            d = self.d[i]
            j = bisect_left(self.ys[i], y2)
            while j:
                s += d[j]
                j &= j - 1
            j = bisect_left(self.ys[i], y1)
            while j:
                s -= d[j]
                j &= j - 1
            i &= i - 1
        return s

    def sum(self, x1, y1, x2, y2):
        return self._sum(bisect_left(self.xs, x2), y1, y2) - self._sum(bisect_left(self.xs, x1), y1, y2)
