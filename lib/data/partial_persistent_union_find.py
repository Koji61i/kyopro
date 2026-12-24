# https://github.com/Koji61i/kyopro/blob/main/lib/data/partial_persistent_union_find.py
from bisect import bisect_right


class PartialPersistentUnionFind:
    """
    部分永続 UnionFind。過去の時刻の連結を調べられる (つなぐのは最新の状態にだけ)。各操作 O(log N)

    uf = PartialPersistentUnionFind(n)   # 最初は時刻 0
    uf.union(x, y)            # 時刻を 1 進めてからつなぐ。つないだら True
    uf.same(t, x, y)          # 時刻 t に同じ成分か
    uf.size(t, x)             # 時刻 t の成分の大きさ
    uf.connected_time(x, y)   # 初めてつながった時刻 (つながっていなければ -1)
    """

    INF = 1 << 60

    def __init__(self, n):
        self.now = 0
        self.p = list(range(n))
        self.time = [self.INF] * n  # 根でなくなった時刻
        self.hist = [([0], [1]) for _ in range(n)]  # 大きさが変わった時刻と、その大きさ

    def find(self, t, v):
        while self.time[v] <= t:
            v = self.p[v]
        return v

    def union(self, x, y):
        self.now += 1
        x = self.find(self.now, x)
        y = self.find(self.now, y)
        if x == y:
            return False
        sx, sy = self.hist[x][1][-1], self.hist[y][1][-1]
        if sx < sy:
            x, y = y, x
        self.p[y] = x
        self.time[y] = self.now
        self.hist[x][0].append(self.now)
        self.hist[x][1].append(sx + sy)
        return True

    def same(self, t, x, y):
        return self.find(t, x) == self.find(t, y)

    def size(self, t, x):
        ts, sizes = self.hist[self.find(t, x)]
        return sizes[bisect_right(ts, t) - 1]

    def connected_time(self, x, y):
        t = 0
        while x != y:
            if self.time[x] > self.time[y]:
                x, y = y, x
            t = self.time[x]
            if t == self.INF:
                return -1
            x = self.p[x]
        return t
