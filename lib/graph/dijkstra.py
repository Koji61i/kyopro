# https://github.com/Koji61i/kyopro/blob/main/lib/graph/dijkstra.py
from heapq import heappush, heappop


def dijkstra(graph, start, INF=10 ** 18):
    """
    重み付きグラフ (重みは 0 以上) の最短距離。O((V + E) log V)

    graph[v] = [(行き先, 重み), ...]
    返り値 (dist, prev): 届かない頂点は dist = INF、prev は 1 つ前の頂点 (なければ -1)
    """
    dist = [INF] * len(graph)
    prev = [-1] * len(graph)
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        for u, w in graph[v]:
            nd = d + w
            if nd < dist[u]:
                dist[u] = nd
                prev[u] = v
                heappush(heap, (nd, u))
    return dist, prev


def restore_path(prev, goal):
    """start から goal までの頂点列。goal に届くことを dist で確認してから呼ぶ"""
    path = [goal]
    while prev[path[-1]] != -1:
        path.append(prev[path[-1]])
    return path[::-1]
