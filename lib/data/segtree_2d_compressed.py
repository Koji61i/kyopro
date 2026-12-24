# https://github.com/Koji61i/kyopro/blob/main/lib/data/segtree_2d_compressed.py
from bisect import bisect_left


class SegTree2DCompressed:
    """
    セグ木の上にセグ木を乗せたもの。平面上の点の値を変えながら、長方形の中の総積を求める
    座標は大きくてもよいが、値を入れる点を先にすべて渡しておく。構築 O(N log N)、各操作 O(log^2 N)
    op は順番を入れ替えてもよい演算 (min, max, gcd, 和など)

    s = SegTree2DCompressed(op, e, points)
    points = [(x, y, 最初の値), ...]   # 後で値を入れるだけの点は、最初の値を e にする
                                       # 同じ (x, y) が何度もあるときは op でまとめる
    s.set(x, y, v)                     # points にある点の値を v に変える
    s.get(x, y)
    s.prod(x1, y1, x2, y2)             # x1 <= x < x2, y1 <= y < y2 の総積
    """

    def __init__(self, op, e, points):
        self.op = op
        self.e = e
        val = {}
        for x, y, v in points:
            val[x, y] = op(val[x, y], v) if (x, y) in val else v
        ps = sorted(val, key=lambda p: p[1])
        self.n = len(ps)
        self.ys = [y for _, y in ps]
        self.xs = sorted({x for x, _ in ps})
        rank = {x: i for i, x in enumerate(self.xs)}
        self.idx = {p: i for i, p in enumerate(ps)}
        self.rx = cur = [rank[x] for x, _ in ps]
        self.log = max(len(self.xs) - 1, 0).bit_length()
        # x の上の bit から順に点を 2 つに分けていき、段ごとに y の順のセグ木を 1 本持つ
        a = [val[p] for p in ps]
        self.seg = [self._build(a)]
        self.zeros = []  # zeros[i][j] = i 段目の先頭 j 個のうち、次に左へ行く個数
        for b in range(self.log - 1, -1, -1):
            z = [0]
            c = 0
            left, right, la, ra = [], [], [], []
            for x, v in zip(cur, a):
                if x >> b & 1:
                    right.append(x)
                    ra.append(v)
                else:
                    left.append(x)
                    la.append(v)
                    c += 1
                z.append(c)
            cur = left + right
            a = la + ra
            self.zeros.append(z)
            self.seg.append(self._build(a))

    def _build(self, a):
        n, op = self.n, self.op
        t = [self.e] * n + a
        for i in range(n - 1, 0, -1):
            t[i] = op(t[2 * i], t[2 * i + 1])
        return t

    def set(self, x, y, v):
        n, op = self.n, self.op
        p = self.idx[x, y]
        r = self.rx[p]
        b = self.log
        lo, hi = 0, n  # この段で、同じ組にいる点の範囲
        for i, t in enumerate(self.seg):
            k = p + n
            t[k] = v
            k >>= 1
            w = 2
            # 組の範囲より大きい頂点は使われないので、更新しなくてよい
            while w <= hi - lo:
                u = op(t[2 * k], t[2 * k + 1])
                if t[k] == u:
                    break
                t[k] = u
                k >>= 1
                w *= 2
            if b:
                b -= 1
                z = self.zeros[i]
                if r >> b & 1:
                    c = z[-1]
                    p += c - z[p]
                    lo += c - z[lo]
                    hi += c - z[hi]
                else:
                    p = z[p]
                    lo = z[lo]
                    hi = z[hi]

    def get(self, x, y):
        return self.seg[0][self.idx[x, y] + self.n]

    def prod(self, x1, y1, x2, y2):
        lo = bisect_left(self.xs, x1)
        hi = bisect_left(self.xs, x2)
        l = bisect_left(self.ys, y1)
        r = bisect_left(self.ys, y2)
        n, op = self.n, self.op
        res = self.e
        # (段, その段での位置 [l, r), 受け持つ x の始まり)
        stack = [(0, l, r, 0)]
        while stack:
            i, l, r, x = stack.pop()
            w = 1 << (self.log - i)
            if l >= r or x >= hi or x + w <= lo:
                continue
            if lo <= x and x + w <= hi:
                t = self.seg[i]
                l += n
                r += n
                while l < r:
                    if l & 1:
                        res = op(res, t[l])
                        l += 1
                    if r & 1:
                        r -= 1
                        res = op(res, t[r])
                    l >>= 1
                    r >>= 1
                continue
            z = self.zeros[i]
            a, b, c = z[l], z[r], z[-1]
            stack.append((i + 1, a, b, x))
            stack.append((i + 1, c + l - a, c + r - b, x + (w >> 1)))
        return res
