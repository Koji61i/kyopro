# https://github.com/Koji61i/kyopro/blob/main/lib/graph/zero_one_bfs.py
from collections import deque


def zero_one_bfs(graph, start, INF=10 ** 18):
    """
    重みが 0 か 1 だけのグラフの最短距離。O(V + E)

    graph[v] = [(行き先, 0 か 1), ...]
    返り値 dist: 届かない頂点は INF
    """
    dist = [INF] * len(graph)
    done = [False] * len(graph)
    dist[start] = 0
    que = deque([start])
    while que:
        v = que.popleft()
        if done[v]:
            continue
        done[v] = True
        for u, w in graph[v]:
            if dist[v] + w < dist[u]:
                dist[u] = dist[v] + w
                if w == 0:
                    que.appendleft(u)
                else:
                    que.append(u)
    return dist
