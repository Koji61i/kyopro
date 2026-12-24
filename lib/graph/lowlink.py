# https://github.com/Koji61i/kyopro/blob/main/lib/graph/lowlink.py
def lowlink(n, edges):
    """
    無向グラフの橋と関節点。O(V + E)

    edges = [(u, v), ...] (多重辺・自己ループがあってもよい)
    返り値 (bridges, articulation)
      bridges      : 取り除くと連結成分が増える辺の番号 (昇順)
      articulation : 取り除くと連結成分が増える頂点 (昇順)
    """
    graph = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))
    ord_ = [-1] * n       # 訪れた順番
    low = [0] * n         # 部分木から後退辺を 1 本まで使って行ける最小の ord_
    par_edge = [-1] * n
    ptr = [0] * n
    children = [0] * n
    is_art = [False] * n
    bridges = []
    t = 0
    for s in range(n):
        if ord_[s] != -1:
            continue
        ord_[s] = low[s] = t
        t += 1
        stack = [s]
        while stack:
            v = stack[-1]
            if ptr[v] < len(graph[v]):
                u, i = graph[v][ptr[v]]
                ptr[v] += 1
                if i == par_edge[v]:
                    continue
                if ord_[u] == -1:
                    ord_[u] = low[u] = t
                    t += 1
                    par_edge[u] = i
                    stack.append(u)
                else:
                    low[v] = min(low[v], ord_[u])
            else:
                stack.pop()
                if stack:
                    p = stack[-1]
                    low[p] = min(low[p], low[v])
                    children[p] += 1
                    if low[v] > ord_[p]:
                        bridges.append(par_edge[v])
                    if p != s and low[v] >= ord_[p]:
                        is_art[p] = True
        is_art[s] = children[s] >= 2
    return sorted(bridges), [v for v in range(n) if is_art[v]]
