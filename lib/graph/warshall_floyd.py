# https://github.com/Koji61i/kyopro/blob/main/lib/graph/warshall_floyd.py
def warshall_floyd(n, edges, directed=False, INF=10 ** 18):
    """
    全頂点間の最短距離。O(N^3) (PyPy で N = 400 くらいまで)

    edges = [(u, v, 重み), ...]
    返り値 dist[u][v]: 届かなければ INF。負閉路があれば、その上の v で dist[v][v] < 0
    """
    dist = [[INF] * n for _ in range(n)]
    for v in range(n):
        dist[v][v] = 0
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)
        if not directed:
            dist[v][u] = min(dist[v][u], w)
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            di = dist[i]
            x = di[k]
            if x == INF:
                continue
            for j in range(n):
                if dk[j] != INF and x + dk[j] < di[j]:
                    di[j] = x + dk[j]
    return dist


def add_edge(dist, u, v, w, directed=False, INF=10 ** 18):
    """計算済みの dist に辺を 1 本追加する (重みは 0 以上)。O(N^2)"""
    n = len(dist)
    for a, b in [(u, v)] if directed else [(u, v), (v, u)]:
        if dist[a][b] <= w:
            continue
        db = dist[b][:]
        for i in range(n):
            x = dist[i][a]
            if x == INF:
                continue
            di = dist[i]
            for j in range(n):
                if db[j] != INF and x + w + db[j] < di[j]:
                    di[j] = x + w + db[j]
