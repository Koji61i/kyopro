# https://github.com/Koji61i/kyopro/blob/main/lib/graph/link_cut_tree.py
class LinkCutTree:
    """
    辺の追加・削除をしながら、森のパスの総積を求める。各操作 ならし O(log N)
    定数倍は重い。辺が変わらないなら hld、辺の削除をまとめて先読みできるなら offline_dynamic_connectivity が速い

    t = LinkCutTree(a, op, e)   # a[v] = 頂点 v の値。連結だけ調べるなら LinkCutTree([0] * n)
    t.link(u, v)                # 辺を追加 (つながっていない 2 頂点であること)
    t.cut(u, v)                 # 辺を削除 (その辺があること)
    t.same(u, v)                # 同じ木にあるか
    t.set(v, x), t.get(v)
    t.prod(u, v)                # u から v の順に掛けた値 (同じ木にあること)
    t.lca(root, u, v)           # root を根としたときの LCA
    """

    def __init__(self, a, op=lambda x, y: 0, e=0):
        # 番号 0 を空として使い、頂点 v は v + 1 で表す
        n = len(a) + 1
        self.op = op
        self.val = [e] + list(a)
        self.acc = self.val[:]
        self.racc = self.val[:]
        self.L = [0] * n
        self.R = [0] * n
        self.P = [0] * n
        self.rev = [False] * n

    def _pull(self, v):
        l, r = self.L[v], self.R[v]
        x = y = self.val[v]
        if l:
            x = self.op(self.acc[l], x)
            y = self.op(y, self.racc[l])
        if r:
            x = self.op(x, self.acc[r])
            y = self.op(self.racc[r], y)
        self.acc[v] = x
        self.racc[v] = y

    def _flip(self, v):
        if v:
            self.L[v], self.R[v] = self.R[v], self.L[v]
            self.acc[v], self.racc[v] = self.racc[v], self.acc[v]
            self.rev[v] = not self.rev[v]

    def _push(self, v):
        if self.rev[v]:
            self._flip(self.L[v])
            self._flip(self.R[v])
            self.rev[v] = False

    def _is_root(self, v):
        p = self.P[v]
        return p == 0 or (self.L[p] != v and self.R[p] != v)

    def _rotate(self, v):
        L, R, P = self.L, self.R, self.P
        p = P[v]
        g = P[p]
        if g:
            if L[g] == p:
                L[g] = v
            elif R[g] == p:
                R[g] = v
        if L[p] == v:
            c = L[p] = R[v]
            R[v] = p
        else:
            c = R[p] = L[v]
            L[v] = p
        if c:
            P[c] = p
        P[p] = v
        P[v] = g
        self._pull(p)

    def _splay(self, v):
        path = [v]
        while not self._is_root(path[-1]):
            path.append(self.P[path[-1]])
        for u in reversed(path):
            self._push(u)
        while not self._is_root(v):
            p = self.P[v]
            if not self._is_root(p):
                g = self.P[p]
                self._rotate(p if (self.L[g] == p) == (self.L[p] == v) else v)
            self._rotate(v)
        self._pull(v)

    def _access(self, v):
        """v から根までを 1 本の道にする。最後につながった位置を返す"""
        last = 0
        u = v
        while u:
            self._splay(u)
            self.R[u] = last
            self._pull(u)
            last = u
            u = self.P[u]
        self._splay(v)
        return last

    def _evert(self, v):
        self._access(v)
        self._flip(v)
        self._push(v)

    def link(self, u, v):
        self._evert(u + 1)
        self.P[u + 1] = v + 1

    def cut(self, u, v):
        self._evert(u + 1)
        v += 1
        self._access(v)
        self.P[self.L[v]] = 0
        self.L[v] = 0
        self._pull(v)

    def same(self, u, v):
        if u == v:
            return True
        self._access(u + 1)
        self._access(v + 1)
        return self.P[u + 1] != 0

    def get(self, v):
        return self.val[v + 1]

    def set(self, v, x):
        self._access(v + 1)
        self.val[v + 1] = x
        self._pull(v + 1)

    def prod(self, u, v):
        self._evert(u + 1)
        self._access(v + 1)
        return self.acc[v + 1]

    def lca(self, root, u, v):
        self._evert(root + 1)
        self._access(u + 1)
        return self._access(v + 1) - 1
