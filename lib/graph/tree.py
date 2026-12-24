# https://github.com/Koji61i/kyopro/blob/main/lib/graph/tree.py
def root_tree(graph, root=0):
    """
    木を root から見たときの情報 (再帰なし)。O(N)

    graph[v] = [隣の頂点, ...]
    返り値 (parent, order, depth)
      parent[root] = -1
      order は DFS の行きがけ順。前から見れば親が先、後ろから見れば子が先
    """
    parent = [-1] * len(graph)
    depth = [0] * len(graph)
    order = []
    stack = [root]
    while stack:
        v = stack.pop()
        order.append(v)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                depth[u] = depth[v] + 1
                stack.append(u)
    return parent, order, depth


def subtree_size(parent, order):
    """size[v] = v を根とする部分木の頂点数"""
    size = [1] * len(parent)
    for v in reversed(order):
        if parent[v] != -1:
            size[parent[v]] += size[v]
    return size


def euler_range(order, size):
    """
    left, right を返す。v の部分木は order[left[v]:right[v]] と一致する。
    頂点 v の値を位置 left[v] に置けば、部分木への操作が区間への操作になる
    """
    left = [0] * len(order)
    for i, v in enumerate(order):
        left[v] = i
    right = [l + s for l, s in zip(left, size)]
    return left, right
