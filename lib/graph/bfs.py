# https://github.com/Koji61i/kyopro/blob/main/lib/graph/bfs.py
from collections import deque


def bfs(graph, starts):
    """
    重みなしグラフの最短距離 (多始点可)。O(V + E)

    graph[v] = [行き先, ...]、starts は始点のリスト
    返り値 dist: 届かない頂点は -1
    """
    dist = [-1] * len(graph)
    for s in starts:
        dist[s] = 0
    que = deque(starts)
    while que:
        v = que.popleft()
        for u in graph[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + 1
                que.append(u)
    return dist
