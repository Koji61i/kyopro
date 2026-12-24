import random
from itertools import permutations

from bellman_ford import bellman_ford
from bfs import bfs
from bipartite import bipartite
from dijkstra import dijkstra, restore_path
from doubling import Doubling
from functional_graph import functional_graph
from grid_bfs import DIR8, find_cells, grid_bfs
from kruskal import kruskal
from lca import LCA
from lowlink import lowlink
from rerooting import rerooting
from topological_sort import topological_sort, topological_sort_min
from tree import euler_range, root_tree, subtree_size
from tree_diameter import tree_diameter
from warshall_floyd import add_edge, warshall_floyd
from zero_one_bfs import zero_one_bfs

INF = 10 ** 18


def random_edges(n, m, lo, hi):
    return [(random.randrange(n), random.randrange(n), random.randint(lo, hi)) for _ in range(m)]


def adj(n, edges, directed=False):
    g = [[] for _ in range(n)]
    for u, v, w in edges:
        g[u].append((v, w))
        if not directed:
            g[v].append((u, w))
    return g


def drop_weight(g):
    return [[u for u, _ in x] for x in g]


def random_tree(n, lo=1, hi=9):
    p = list(range(n))
    random.shuffle(p)
    return [(p[i], p[random.randrange(i)], random.randint(lo, hi)) for i in range(1, n)]


def naive_dist(n, edges, directed=False):
    """辺の緩和を変化がなくなるまで繰り返す"""
    if not directed:
        edges = edges + [(v, u, w) for u, v, w in edges]
    res = []
    for s in range(n):
        d = [INF] * n
        d[s] = 0
        changed = True
        while changed:
            changed = False
            for u, v, w in edges:
                if d[u] < INF and d[u] + w < d[v]:
                    d[v] = d[u] + w
                    changed = True
        res.append(d)
    return res


def components(n, edges, skip_edge=-1, skip_v=-1):
    comp = list(range(n))
    for _ in range(n):
        for i, e in enumerate(edges):
            if i != skip_edge and skip_v not in e[:2]:
                comp[e[0]] = comp[e[1]] = min(comp[e[0]], comp[e[1]])
    return len({comp[v] for v in range(n) if v != skip_v})


def test_shortest_path():
    for _ in range(300):
        n = random.randint(1, 8)
        directed = random.random() < 0.5
        edges = random_edges(n, random.randint(0, 14), 0, 10)
        ans = naive_dist(n, edges, directed)
        g = adj(n, edges, directed)
        for s in range(n):
            dist, prev = dijkstra(g, s)
            assert dist == ans[s]
            for t in range(n):
                if dist[t] < INF:
                    path = restore_path(prev, t)
                    assert path[0] == s and path[-1] == t
                    assert dist[t] == sum(min(w for x, w in g[a] if x == b) for a, b in zip(path, path[1:]))
        k = random.randint(0, len(edges))
        d = warshall_floyd(n, edges[:k], directed)
        for e in edges[k:]:
            add_edge(d, *e, directed)
        assert d == ans == warshall_floyd(n, edges, directed)

        e01 = [(u, v, w % 2) for u, v, w in edges]
        a01 = naive_dist(n, e01, directed)
        assert all(zero_one_bfs(adj(n, e01, directed), s) == a01[s] for s in range(n))
        a1 = naive_dist(n, [(u, v, 1) for u, v, _ in edges], directed)
        starts = random.sample(range(n), random.randint(1, n))
        want = [min(a1[s][v] for s in starts) for v in range(n)]
        assert bfs(drop_weight(g), starts) == [-1 if x == INF else x for x in want]


def test_bellman_ford():
    for _ in range(1000):
        n = random.randint(1, 6)
        edges = random_edges(n, random.randint(0, 10), -4, 8)
        reach = naive_dist(n, [(u, v, 1) for u, v, _ in edges], True)
        d = warshall_floyd(n, edges, True)
        # 負閉路上の頂点を経由できるなら -INF
        want = []
        for v in range(n):
            if reach[0][v] == INF:
                want.append(INF)
            elif any(d[k][k] < 0 and reach[0][k] < INF and reach[k][v] < INF for k in range(n)):
                want.append(-INF)
            else:
                want.append(d[0][v])
        assert bellman_ford(n, edges, 0) == want


def test_grid_bfs():
    for _ in range(200):
        H, W = random.randint(1, 5), random.randint(1, 5)
        grid = [''.join(random.choice('..#') for _ in range(W)) for _ in range(H)]
        cells = find_cells(grid, '.')
        assert cells == [(i, j) for i in range(H) for j in range(W) if grid[i][j] == '.']
        if not cells:
            continue
        for dirs in (None, DIR8):
            edges = []
            for i, j in cells:
                for a, b in cells:
                    if (abs(i - a) + abs(j - b) == 1) if dirs is None else (max(abs(i - a), abs(j - b)) == 1):
                        edges.append((i * W + j, a * W + b, 1))
            d = naive_dist(H * W, edges, True)
            starts = random.sample(cells, random.randint(1, len(cells)))
            got = grid_bfs(grid, starts) if dirs is None else grid_bfs(grid, starts, dirs=dirs)
            for i in range(H):
                for j in range(W):
                    x = min(d[a * W + b][i * W + j] for a, b in starts)
                    assert got[i][j] == (-1 if x == INF else x)


def test_tree():
    for _ in range(300):
        n = random.randint(1, 10)
        edges = random_tree(n)
        g = adj(n, edges)
        h = drop_weight(g)
        d = naive_dist(n, edges)
        d1 = naive_dist(n, [(u, v, 1) for u, v, _ in edges])
        root = random.randrange(n)
        parent, order, depth = root_tree(h, root)
        assert depth == d1[root] and parent[root] == -1
        # v が u の部分木に入る ⇔ root-v のパスが u を通る
        sub = [{v for v in range(n) if d1[root][u] + d1[u][v] == d1[root][v]} for u in range(n)]
        size = subtree_size(parent, order)
        left, right = euler_range(order, size)
        for v in range(n):
            assert size[v] == len(sub[v])
            assert set(order[left[v]:right[v]]) == sub[v] and order[left[v]] == v
            assert v == root or (parent[v] in h[v] and v in sub[parent[v]])

        length, path = tree_diameter(g)
        assert length == max(map(max, d)) == d[path[0]][path[-1]]
        assert len(path) == d1[path[0]][path[-1]] + 1
        assert all(b in h[a] for a, b in zip(path, path[1:]))

        t = LCA(h, root)
        for u in range(n):
            for k in range(n + 2):
                anc = [a for a in range(n) if u in sub[a] and d1[a][u] == k]
                assert t.ancestor(u, k) == (anc[0] if anc else -1)
            for v in range(n):
                common = [a for a in range(n) if u in sub[a] and v in sub[a]]
                assert t.lca(u, v) == max(common, key=depth.__getitem__)
                assert t.dist(u, v) == d1[u][v]
                for k in range(n + 2):
                    want = [x for x in range(n) if d1[u][x] == k and d1[u][x] + d1[x][v] == d1[u][v]]
                    assert t.jump(u, v, k) == (want[0] if want else -1)


def test_rerooting():
    for _ in range(300):
        n = random.randint(1, 9)
        edges = random_tree(n)
        g = adj(n, edges)
        d = naive_dist(n, edges)
        # 最も遠い頂点までの距離
        assert rerooting(g, max, 0, lambda x, w: x + w, lambda x, v: x) == [max(r) for r in d]
        # 全頂点への距離の合計
        got = rerooting(g, lambda a, b: (a[0] + b[0], a[1] + b[1]), (0, 0),
                        lambda x, w: (x[0], x[1] + x[0] * w), lambda x, v: (x[0] + 1, x[1]))
        assert got == [(n, sum(r)) for r in d]
        # 交換できない merge でも、隣接リストの順にまとまる
        got = rerooting(g, lambda a, b: a + b, '', lambda x, w: x, lambda x, v: f'({v}{x})')

        def naive(v, p):
            return f'({v}{"".join(naive(u, v) for u, _ in g[v] if u != p)})'
        assert got == [naive(v, -1) for v in range(n)]


def test_functional_graph_and_doubling():
    for _ in range(500):
        n = random.randint(1, 9)
        to = [random.randrange(n) for _ in range(n)]
        cost = [random.randint(-5, 5) for _ in range(n)]
        cycles, cid, dist, entry = functional_graph(to)
        on_cycle = {v for c in cycles for v in c}
        assert len(on_cycle) == sum(map(len, cycles))
        for c in cycles:
            assert all(to[c[i - 1]] == c[i] for i in range(len(c)))
        max_k = random.randint(1, 40)
        db = Doubling(to, max_k, cost)
        for v in range(n):
            x, total, first = v, 0, None
            for k in range(max_k + 1):
                assert db.jump(v, k) == x and db.jump_cost(v, k) == (x, total)
                if first is None and x in on_cycle:
                    first = (k, x)
                total += cost[x]
                x = to[x]
            y = v
            for k in range(n + 1):
                if y in on_cycle:
                    break
                y = to[y]
            assert (dist[v], entry[v]) == (k, y) and y in cycles[cid[v]]
        # 閉路上の頂点は、進み続けると自分に戻る頂点と一致する
        def returns(v):
            x = v
            for _ in range(n):
                x = to[x]
                if x == v:
                    return True
            return False
        assert on_cycle == {v for v in range(n) if returns(v)}
    assert Doubling([1, 2, 0], 10 ** 18).jump(0, 10 ** 18) == 10 ** 18 % 3


def test_topological_sort():
    for _ in range(500):
        n = random.randint(1, 6)
        edges = random_edges(n, random.randint(0, 7), 1, 1)
        g = drop_weight(adj(n, edges, True))
        ok = [p for p in permutations(range(n)) if all(p.index(u) < p.index(v) for u, v, _ in edges)]
        if ok:
            assert tuple(topological_sort(g)) in ok
            assert tuple(topological_sort_min(g)) == ok[0]
        else:
            assert topological_sort(g) is None and topological_sort_min(g) is None


def test_kruskal():
    for _ in range(300):
        n = random.randint(1, 5)
        edges = random_edges(n, random.randint(0, 8), -3, 9)
        best = None
        for s in range(1 << len(edges)):
            if bin(s).count('1') == n - 1:
                e = [edges[i] for i in range(len(edges)) if s >> i & 1]
                if components(n, e) == 1:
                    c = sum(w for _, _, w in e)
                    best = c if best is None else min(best, c)
        got = kruskal(n, edges)
        if best is None:
            assert got is None
        else:
            total, used = got
            assert total == best == sum(edges[i][2] for i in used)
            assert components(n, [edges[i] for i in used]) == 1


def test_bipartite():
    for _ in range(500):
        n = random.randint(1, 7)
        edges = random_edges(n, random.randint(0, 8), 1, 1)
        ok = any(all((s >> u ^ s >> v) & 1 for u, v, _ in edges) for s in range(1 << n))
        c = bipartite(drop_weight(adj(n, edges)))
        assert (c is not None) == ok
        if ok:
            assert set(c) <= {0, 1} and all(c[u] != c[v] for u, v, _ in edges)


def test_lowlink():
    for _ in range(1000):
        n = random.randint(1, 8)
        edges = [e[:2] for e in random_edges(n, random.randint(0, 11), 1, 1)]
        base = components(n, edges)
        bridges, art = lowlink(n, edges)
        assert bridges == [i for i in range(len(edges)) if components(n, edges, skip_edge=i) > base]
        assert art == [v for v in range(n) if components(n, edges, skip_v=v) > base]
