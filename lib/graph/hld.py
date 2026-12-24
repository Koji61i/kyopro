# https://github.com/Koji61i/kyopro/blob/main/lib/graph/hld.py
class HLD:
    """
    重軽分解。木のパスや部分木を、列の区間に直してセグ木などに乗せる。構築 O(N)、各クエリ O(log N)

    graph[v] = [隣の頂点, ...]

    h = HLD(graph, root=0)
    h.pos[v]                   # 頂点 v を置く場所。セグ木には a[h.order[i]] を i 番目に入れる
    h.path(u, v)               # パス上の頂点を表す区間 [(l, r), ...]。順番は問わない演算用
    h.path(u, v, edge=True)    # 辺の値を子の頂点に持たせたとき用 (LCA を除く)
    h.path_ordered(u, v)       # u から v の順に [(l, r, rev), ...]。rev = True なら r-1 から l へ逆向き
    h.subtree(v)               # v の部分木を表す区間 (l, r)。edge=True なら v を除く
    h.lca(u, v), h.dist(u, v)
    h.ancestor(v, k)           # k 個上の祖先 (なければ -1)
    h.jump(u, v, k)            # u から v へ k 本進んだ頂点 (パスより長ければ -1)
    """

    def __init__(self, graph, root=0):
        n = len(graph)
        self.parent = parent = [-1] * n
        self.depth = depth = [0] * n
        self.size = size = [1] * n
        bfs = [root]
        for v in bfs:
            for u in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    depth[u] = depth[v] + 1
                    bfs.append(u)
        heavy = [-1] * n
        for v in reversed(bfs):
            p = parent[v]
            if p >= 0:
                size[p] += size[v]
                if heavy[p] < 0 or size[heavy[p]] < size[v]:
                    heavy[p] = v
        self.head = head = [root] * n
        self.pos = pos = [0] * n
        self.order = order = [root] * n
        for v in bfs:
            i = pos[v] + 1
            h = heavy[v]
            if h < 0:
                continue
            head[h] = head[v]
            pos[h] = i
            order[i] = h
            i += size[h]
            for u in graph[v]:
                if u != parent[v] and u != h:
                    head[u] = u
                    pos[u] = i
                    order[i] = u
                    i += size[u]

    def path(self, u, v, edge=False):
        head, pos, parent = self.head, self.pos, self.parent
        res = []
        while head[u] != head[v]:
            if pos[u] > pos[v]:
                u, v = v, u
            res.append((pos[head[v]], pos[v] + 1))
            v = parent[head[v]]
        l, r = pos[u], pos[v]
        if l > r:
            l, r = r, l
        if edge:
            l += 1
        if l <= r:
            res.append((l, r + 1))
        return res

    def path_ordered(self, u, v, edge=False):
        head, pos, parent = self.head, self.pos, self.parent
        up = []
        down = []
        while head[u] != head[v]:
            if pos[u] > pos[v]:
                up.append((pos[head[u]], pos[u] + 1, True))
                u = parent[head[u]]
            else:
                down.append((pos[head[v]], pos[v] + 1, False))
                v = parent[head[v]]
        if pos[u] > pos[v]:
            mid = (pos[v] + edge, pos[u] + 1, True)
        else:
            mid = (pos[u] + edge, pos[v] + 1, False)
        if mid[0] < mid[1]:
            up.append(mid)
        return up + down[::-1]

    def subtree(self, v, edge=False):
        return self.pos[v] + edge, self.pos[v] + self.size[v]

    def lca(self, u, v):
        head, pos, parent = self.head, self.pos, self.parent
        while head[u] != head[v]:
            if pos[u] > pos[v]:
                u = parent[head[u]]
            else:
                v = parent[head[v]]
        return u if pos[u] < pos[v] else v

    def dist(self, u, v):
        return self.depth[u] + self.depth[v] - 2 * self.depth[self.lca(u, v)]

    def ancestor(self, v, k):
        if k > self.depth[v]:
            return -1
        while True:
            h = self.head[v]
            d = self.pos[v] - self.pos[h]
            if k <= d:
                return self.order[self.pos[v] - k]
            k -= d + 1
            v = self.parent[h]

    def jump(self, u, v, k):
        a = self.lca(u, v)
        du = self.depth[u] - self.depth[a]
        dv = self.depth[v] - self.depth[a]
        if k > du + dv:
            return -1
        if k <= du:
            return self.ancestor(u, k)
        return self.ancestor(v, du + dv - k)
