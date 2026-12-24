# https://github.com/Koji61i/kyopro/blob/main/lib/graph/lca.py
class LCA:
    """
    木の最近共通祖先 (ダブリング)。構築 O(N log N)、各クエリ O(log N)

    graph[v] = [隣の頂点, ...]

    lca = LCA(graph, root=0)
    lca.lca(u, v)       # 最近共通祖先
    lca.dist(u, v)      # u と v の間の辺の本数
    lca.ancestor(v, k)  # v の k 個上の祖先 (なければ -1)
    lca.jump(u, v, k)   # u から v へ k 本進んだ頂点 (パスより長ければ -1)
    """

    def __init__(self, graph, root=0):
        n = len(graph)
        self.depth = depth = [0] * n
        parent = [-1] * n
        stack = [root]
        while stack:
            v = stack.pop()
            for u in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    depth[u] = depth[v] + 1
                    stack.append(u)
        # up[i][v] = v の 2^i 個上の祖先
        self.up = [parent]
        for _ in range(max(depth).bit_length() - 1):
            p = self.up[-1]
            self.up.append([-1 if x == -1 else p[x] for x in p])

    def ancestor(self, v, k):
        if k > self.depth[v]:
            return -1
        i = 0
        while k:
            if k & 1:
                v = self.up[i][v]
            k >>= 1
            i += 1
        return v

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        u = self.ancestor(u, self.depth[u] - self.depth[v])
        if u == v:
            return u
        for p in reversed(self.up):
            if p[u] != p[v]:
                u, v = p[u], p[v]
        return self.up[0][u]

    def dist(self, u, v):
        return self.depth[u] + self.depth[v] - 2 * self.depth[self.lca(u, v)]

    def jump(self, u, v, k):
        a = self.lca(u, v)
        du = self.depth[u] - self.depth[a]
        dv = self.depth[v] - self.depth[a]
        if k > du + dv:
            return -1
        if k <= du:
            return self.ancestor(u, k)
        return self.ancestor(v, du + dv - k)
