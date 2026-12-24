# https://github.com/Koji61i/kyopro/blob/main/lib/graph/bipartite.py
def bipartite(graph):
    """
    二部グラフ判定。O(V + E)

    graph[v] = [隣の頂点, ...] (無向グラフ)
    返り値 color[v] = 0 か 1 (隣どうしは必ず違う色)。二部グラフでなければ None
    連結成分ごとに、番号が最小の頂点を 0 にする
    """
    color = [-1] * len(graph)
    for s in range(len(graph)):
        if color[s] != -1:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for u in graph[v]:
                if color[u] == -1:
                    color[u] = 1 - color[v]
                    stack.append(u)
                elif color[u] == color[v]:
                    return None
    return color
