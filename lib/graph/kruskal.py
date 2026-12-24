# https://github.com/Koji61i/kyopro/blob/main/lib/graph/kruskal.py
def kruskal(n, edges):
    """
    最小全域木。O(E log E)

    edges = [(u, v, 重み), ...]
    返り値 (重みの合計, 使った辺の番号のリスト)。連結でなければ None
    """
    parent = list(range(n))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    total = 0
    used = []
    for i in sorted(range(len(edges)), key=lambda i: edges[i][2]):
        u, v, w = edges[i]
        u, v = find(u), find(v)
        if u != v:
            parent[u] = v
            total += w
            used.append(i)
    return (total, used) if len(used) == n - 1 else None
