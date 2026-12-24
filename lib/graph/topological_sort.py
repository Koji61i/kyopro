# https://github.com/Koji61i/kyopro/blob/main/lib/graph/topological_sort.py
from heapq import heapify, heappush, heappop


def topological_sort(graph):
    """
    有向グラフのトポロジカル順序。O(V + E)

    graph[v] = [行き先, ...]
    返り値: 頂点列。閉路があれば None
    """
    deg = [0] * len(graph)
    for v in range(len(graph)):
        for u in graph[v]:
            deg[u] += 1
    order = [v for v in range(len(graph)) if deg[v] == 0]
    for v in order:  # ループ中に order の後ろへ追加していく
        for u in graph[v]:
            deg[u] -= 1
            if deg[u] == 0:
                order.append(u)
    return order if len(order) == len(graph) else None


def topological_sort_min(graph):
    """辞書順最小のトポロジカル順序。O((V + E) log V)。閉路があれば None"""
    deg = [0] * len(graph)
    for v in range(len(graph)):
        for u in graph[v]:
            deg[u] += 1
    heap = [v for v in range(len(graph)) if deg[v] == 0]
    heapify(heap)
    order = []
    while heap:
        v = heappop(heap)
        order.append(v)
        for u in graph[v]:
            deg[u] -= 1
            if deg[u] == 0:
                heappush(heap, u)
    return order if len(order) == len(graph) else None
