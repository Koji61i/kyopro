# https://github.com/Koji61i/kyopro/blob/main/lib/graph/bellman_ford.py
def bellman_ford(n, edges, start, INF=10 ** 18):
    """
    負の重みがある有向グラフの最短距離。O(VE)

    edges = [(u, v, 重み), ...] (u → v の向き)
    返り値 dist: 届かない頂点は INF、いくらでも小さくできる頂点は -INF
    """
    dist = [INF] * n
    dist[start] = 0
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            return dist
    # まだ更新できる頂点は負閉路の影響を受けている。その先へも広げる
    for _ in range(n):
        updated = False
        for u, v, w in edges:
            if dist[u] == INF or dist[v] == -INF:
                continue
            if dist[u] == -INF or dist[u] + w < dist[v]:
                dist[v] = -INF
                updated = True
        if not updated:
            break
    return dist
