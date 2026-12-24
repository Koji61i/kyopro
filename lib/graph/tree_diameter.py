# https://github.com/Koji61i/kyopro/blob/main/lib/graph/tree_diameter.py
def tree_diameter(graph):
    """
    木の直径 (最も遠い 2 頂点の距離) とそのパス。O(N)

    graph[v] = [(隣の頂点, 重み), ...] (重みは 0 以上。重みなしなら 1 を入れる)
    返り値 (長さ, 頂点列)
    """
    def farthest(start):
        dist = [-1] * len(graph)
        prev = [-1] * len(graph)
        dist[start] = 0
        stack = [start]
        while stack:
            v = stack.pop()
            for u, w in graph[v]:
                if dist[u] == -1:
                    dist[u] = dist[v] + w
                    prev[u] = v
                    stack.append(u)
        v = max(range(len(graph)), key=dist.__getitem__)
        return v, dist[v], prev

    s, _, _ = farthest(0)
    t, length, prev = farthest(s)
    path = [t]
    while path[-1] != s:
        path.append(prev[path[-1]])
    return length, path
