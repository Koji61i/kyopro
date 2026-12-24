# https://github.com/Koji61i/kyopro/blob/main/lib/graph/functional_graph.py
def functional_graph(to):
    """
    各頂点から辺がちょうど 1 本出るグラフの解析。O(N)

    to[v] = v の行き先
    返り値 (cycles, cycle_id, dist, entry)
      cycles      : 閉路のリスト。各閉路は進む順の頂点列
      cycle_id[v] : v が最終的に入る閉路の番号
      dist[v]     : 閉路に入るまでの歩数 (閉路上なら 0)
      entry[v]    : 最初に着く閉路上の頂点 (閉路上なら v 自身)
    """
    n = len(to)
    cycles = []
    cycle_id = [-1] * n
    dist = [0] * n
    entry = list(range(n))
    seen = [False] * n
    for s in range(n):
        if seen[s]:
            continue
        path = []
        v = s
        while not seen[v]:
            seen[v] = True
            path.append(v)
            v = to[v]
        if cycle_id[v] == -1:  # 今回の道の途中に戻ってきた = 新しい閉路
            i = path.index(v)
            for u in path[i:]:
                cycle_id[u] = len(cycles)
            cycles.append(path[i:])
            path = path[:i]
        for u in reversed(path):
            cycle_id[u] = cycle_id[to[u]]
            dist[u] = dist[to[u]] + 1
            entry[u] = entry[to[u]]
    return cycles, cycle_id, dist, entry
