# https://github.com/Koji61i/kyopro/blob/main/lib/graph/offline_dynamic_connectivity.py
class OfflineDynamicConnectivity:
    """
    辺の追加・削除をしながら連結を調べる。操作をすべて登録してから、まとめて答える。O(Q log Q log N)

    d = OfflineDynamicConnectivity(n)
    d.add(u, v)      # 辺を追加
    d.remove(u, v)   # 辺を 1 本削除 (その辺があること)
    d.same(u, v)     # 質問: 同じ成分か
    d.size(v)        # 質問: 成分の大きさ
    d.count()        # 質問: 成分の個数
    ans = d.solve()  # 質問の答えを、聞いた順に並べたリスト
    """

    def __init__(self, n):
        self.n = n
        self.alive = {}
        self.spans = []
        self.queries = []

    def add(self, u, v):
        key = (u, v) if u < v else (v, u)
        self.alive.setdefault(key, []).append(len(self.queries))

    def remove(self, u, v):
        key = (u, v) if u < v else (v, u)
        self.spans.append((self.alive[key].pop(), len(self.queries), key))

    def same(self, u, v):
        self.queries.append((0, u, v))

    def size(self, v):
        self.queries.append((1, v, v))

    def count(self):
        self.queries.append((2, 0, 0))

    def solve(self):
        q = len(self.queries)
        if q == 0:
            return []
        n = 1 << (q - 1).bit_length()
        node = [[] for _ in range(2 * n)]
        spans = self.spans + [(t, q, key) for key, ts in self.alive.items() for t in ts]
        for l, r, key in spans:
            # この辺が使える質問の範囲 [l, r) を、セグ木の頂点に分けて置く
            l += n
            r += n
            while l < r:
                if l & 1:
                    node[l].append(key)
                    l += 1
                if r & 1:
                    r -= 1
                    node[r].append(key)
                l >>= 1
                r >>= 1
        p = [-1] * self.n
        history = []
        cnt = self.n
        ans = [None] * q
        stack = [1]
        while stack:
            k = stack.pop()
            if k < 0:
                # つないだ辺を元に戻す
                k = ~k
                while len(history) > k:
                    y, old = history.pop()
                    p[p[y]] -= old
                    p[y] = old
                    cnt += 1
                continue
            stack.append(~len(history))
            for x, y in node[k]:
                while p[x] >= 0:
                    x = p[x]
                while p[y] >= 0:
                    y = p[y]
                if x != y:
                    if p[x] > p[y]:
                        x, y = y, x
                    history.append((y, p[y]))
                    p[x] += p[y]
                    p[y] = x
                    cnt -= 1
            if k < n:
                if k * n >> k.bit_length() - 1 < n + q:
                    stack.append(2 * k + 1)
                    stack.append(2 * k)
            elif k - n < q:
                t, x, y = self.queries[k - n]
                while p[x] >= 0:
                    x = p[x]
                while p[y] >= 0:
                    y = p[y]
                ans[k - n] = x == y if t == 0 else -p[x] if t == 1 else cnt
        return ans
