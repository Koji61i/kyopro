# https://github.com/Koji61i/kyopro/blob/main/lib/graph/rerooting.py
def rerooting(graph, merge, e, put_edge, put_node):
    """
    全方位木 DP。すべての頂点について、そこを根にしたときの値を求める。
    関数の呼び出し O(N) 回

    graph[v] = [(隣の頂点, 重み), ...] (重みなしなら 1 を入れる)
    merge(a, b)    : 子から来た値どうしをまとめる (結合法則が必要)
    e              : merge の単位元
    put_edge(x, w) : 部分木の値 x を、重み w の辺を通して親に渡す値にする
    put_node(x, v) : 子の値をまとめた x に頂点 v の分を加え、v の部分木の値にする
    返り値 ans[v] = v を根にしたときの木全体の値
    """
    n = len(graph)
    parent = [-1] * n
    order = []
    stack = [0]
    while stack:
        v = stack.pop()
        order.append(v)
        for u, _ in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)

    down = [e] * n  # v の部分木の値
    for v in reversed(order):
        x = e
        for u, w in graph[v]:
            if u != parent[v]:
                x = merge(x, put_edge(down[u], w))
        down[v] = put_node(x, v)

    up = [e] * n  # 親の側から v に渡される値
    ans = [e] * n
    for v in order:
        vals = [up[v] if u == parent[v] else put_edge(down[u], w) for u, w in graph[v]]
        right = [e] * (len(vals) + 1)
        for i in range(len(vals) - 1, -1, -1):
            right[i] = merge(vals[i], right[i + 1])
        ans[v] = put_node(right[0], v)
        left = e
        for i, (u, w) in enumerate(graph[v]):
            if u != parent[v]:
                # u から来た値だけを除いてまとめる
                up[u] = put_edge(put_node(merge(left, right[i + 1]), v), w)
            left = merge(left, vals[i])
    return ans
