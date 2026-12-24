# https://github.com/Koji61i/kyopro/blob/main/lib/data/weighted_union_find.py
class WeightedUnionFind:
    """
    重み付き UnionFind。「y の値は x の値より w 大きい」という情報を管理する。
    各操作 O(log N)

    uf = WeightedUnionFind(n)
    uf.union(x, y, w)  # 値[y] - 値[x] = w を追加。これまでの情報と矛盾するなら False
    uf.diff(x, y)      # 値[y] - 値[x]。まだ決まらないなら None
    uf.same(x, y)      # 差が決まるか
    uf.size(x)         # x と同じグループの要素数
    """

    def __init__(self, n):
        self.parent = [-1] * n  # 根なら -(グループの要素数)
        self.weight = [0] * n   # 値[v] - 値[parent[v]]

    def find(self, v):
        """(根, 値[v] - 値[根])"""
        w = 0
        while self.parent[v] >= 0:
            w += self.weight[v]
            v = self.parent[v]
        return v, w

    def union(self, x, y, w):
        rx, wx = self.find(x)
        ry, wy = self.find(y)
        if rx == ry:
            return wy - wx == w
        d = wx + w - wy  # 値[ry] - 値[rx]
        if self.parent[rx] > self.parent[ry]:
            rx, ry, d = ry, rx, -d
        self.parent[rx] += self.parent[ry]
        self.parent[ry] = rx
        self.weight[ry] = d
        return True

    def diff(self, x, y):
        rx, wx = self.find(x)
        ry, wy = self.find(y)
        return wy - wx if rx == ry else None

    def same(self, x, y):
        return self.find(x)[0] == self.find(y)[0]

    def size(self, x):
        return -self.parent[self.find(x)[0]]
