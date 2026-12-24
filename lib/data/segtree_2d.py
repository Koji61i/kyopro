# https://github.com/Koji61i/kyopro/blob/main/lib/data/segtree_2d.py
class SegTree2D:
    """
    二次元セグ木。1 点を変更、長方形の総積。op は順番を入れ替えてもよい演算 (min, max, gcd など)
    構築 O(HW)、各操作 O(log H log W)。座標が大きいときは segtree_2d_compressed を使う

    s = SegTree2D(op, e, grid)
    s.set(x, y, v)
    s.get(x, y)
    s.prod(x1, y1, x2, y2)   # x1 <= x < x2, y1 <= y < y2
    """

    def __init__(self, op, e, grid):
        self.op = op
        self.e = e
        self.h = h = len(grid)
        self.w = w = len(grid[0])
        self.d = d = [None] * h + [[e] * w + list(row) for row in grid]
        for row in d[h:]:
            for j in range(w - 1, 0, -1):
                row[j] = op(row[2 * j], row[2 * j + 1])
        for i in range(h - 1, 0, -1):
            d[i] = [op(a, b) for a, b in zip(d[2 * i], d[2 * i + 1])]

    def set(self, x, y, v):
        x += self.h
        y += self.w
        d, op = self.d, self.op
        d[x][y] = v
        i = x >> 1
        while i:
            d[i][y] = op(d[2 * i][y], d[2 * i + 1][y])
            i >>= 1
        while x:
            row = d[x]
            j = y >> 1
            while j:
                row[j] = op(row[2 * j], row[2 * j + 1])
                j >>= 1
            x >>= 1

    def get(self, x, y):
        return self.d[x + self.h][y + self.w]

    def _row(self, row, l, r):
        res = self.e
        while l < r:
            if l & 1:
                res = self.op(res, row[l])
                l += 1
            if r & 1:
                r -= 1
                res = self.op(res, row[r])
            l >>= 1
            r >>= 1
        return res

    def prod(self, x1, y1, x2, y2):
        x1 += self.h
        x2 += self.h
        y1 += self.w
        y2 += self.w
        res = self.e
        while x1 < x2:
            if x1 & 1:
                res = self.op(res, self._row(self.d[x1], y1, y2))
                x1 += 1
            if x2 & 1:
                x2 -= 1
                res = self.op(res, self._row(self.d[x2], y1, y2))
            x1 >>= 1
            x2 >>= 1
        return res
