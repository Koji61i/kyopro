import random
from bisect import bisect_left
from math import gcd

import linear_recurrence
import ntt
from binary_trie import BinaryTrie
from dynamic_segtree import DynamicSegTree
from fast_set import FastSet
from hash_segtree import HashSegTree
from hld import HLD
from implicit_treap import ImplicitTreap
from li_chao_tree import LiChaoTree
from linear_recurrence import berlekamp_massey, bostan_mori, guess_kth, recurrence_kth
from link_cut_tree import LinkCutTree
from longest_run_segtree import LongestRunSegTree
from max_subarray_segtree import MaxSubarraySegTree
from offline_dynamic_connectivity import OfflineDynamicConnectivity
from partial_persistent_union_find import PartialPersistentUnionFind
from persistent_segtree import PersistentSegTree
from rectangle_sum import RectangleSum
from rectangle_sum_static import rectangle_sum_static
from segtree_2d import SegTree2D
from segtree_2d_compressed import SegTree2DCompressed
from segtree_beats import SegTreeBeats
from slope_trick import SlopeTrick
from suffix_automaton import SuffixAutomaton
from top_k_sum import TopKSum
from wavelet_matrix import WaveletMatrix


def lr(n):
    return sorted(random.choices(range(n + 1), k=2))


def lr1(n):
    return sorted(random.sample(range(n + 1), 2))


def cat(x, y):
    return x + y


def components(n, edges):
    c = list(range(n))
    for u, v in edges:
        if c[u] != c[v]:
            a, b = c[u], c[v]
            c = [a if x == b else x for x in c]
    return c


def test_persistent_segtree():
    for _ in range(200):
        n = random.randint(1, 9)
        a = random.choices("abc", k=n)
        st = PersistentSegTree(cat, "", a)
        vers = [(st.root, a)]
        for _ in range(12):
            root, b = random.choice(vers)
            p, x = random.randrange(n), random.choice("xyz")
            vers.append((st.set(root, p, x), b[:p] + [x] + b[p + 1:]))
            for root, b in vers:
                l, r = lr(n)
                assert st.prod(root, l, r) == "".join(b[l:r])
                assert st.get(root, p) == b[p]


def test_segtree_beats():
    for _ in range(400):
        n = random.randint(1, 12)
        w = random.choice([2, 10, 10 ** 9])
        a = [random.randint(-w, w) for _ in range(n)]
        s = SegTreeBeats(a)
        for _ in range(30):
            l, r = lr(n)
            x = random.randint(-w, w)
            k = random.randrange(3)
            if k == 0:
                s.chmin(l, r, x)
                a[l:r] = [min(v, x) for v in a[l:r]]
            elif k == 1:
                s.chmax(l, r, x)
                a[l:r] = [max(v, x) for v in a[l:r]]
            else:
                s.add(l, r, x)
                a[l:r] = [v + x for v in a[l:r]]
            l, r = lr1(n)
            assert (s.sum(l, r), s.min(l, r), s.max(l, r)) == (sum(a[l:r]), min(a[l:r]), max(a[l:r]))
            assert s.sum(l, l) == 0


def test_wavelet_matrix():
    for _ in range(400):
        n = random.randint(1, 12)
        w = random.choice([0, 3, 10 ** 12])
        a = [random.randint(-w, w) for _ in range(n)]
        m = WaveletMatrix(a)
        for _ in range(10):
            l, r = lr(n)
            b = sorted(a[l:r])
            x, y = [random.choice(a) + random.randint(-1, 1) for _ in range(2)]
            assert m.count_less(l, r, x) == sum(v < x for v in b)
            assert m.count(l, r, x, y) == sum(x <= v < y for v in b)
            assert m.sum_less(l, r, x) == sum(v for v in b if v < x)
            assert m.prev(l, r, x) == max((v for v in b if v < x), default=None)
            assert m.next(l, r, x) == min((v for v in b if v >= x), default=None)
            for k in range(r - l):
                assert m.kth(l, r, k) == b[k]
                assert m.kth_largest(l, r, k) == b[-1 - k]
            for k in range(r - l + 1):
                assert m.sum_smallest(l, r, k) == sum(b[:k])


def test_li_chao_tree():
    for _ in range(300):
        w = random.choice([5, 10 ** 9])
        xs = [random.randint(-w, w) for _ in range(random.randint(1, 9))]
        t = LiChaoTree(xs)
        ls = []
        for _ in range(12):
            x = random.choice(xs)
            assert t.min(x) == min((a * x + b for a, b, l, r in ls if l <= x < r), default=LiChaoTree.INF)
            a, b = random.randint(-w, w), random.randint(-w, w)
            if random.random() < 0.5:
                t.add_line(a, b)
                ls.append((a, b, -10 ** 18, 10 ** 18))
            else:
                l, r = random.randint(-w - 2, w + 2), random.randint(-w - 2, w + 2)
                t.add_segment(a, b, l, r)
                ls.append((a, b, l, r))


def test_dynamic_segtree():
    for _ in range(200):
        n = random.choice([1, 7, 10 ** 18])
        s = DynamicSegTree(cat, "", n)
        d = {}
        for _ in range(15):
            p = random.choice([0, n - 1, random.randrange(n)])
            d[p] = random.choice("abc")
            s.set(p, d[p])
            l, r = sorted(random.choice([0, n, p, random.randint(0, n)]) for _ in range(2))
            assert s.prod(l, r) == "".join(d[i] for i in sorted(d) if l <= i < r)
            q = random.randrange(n)
            assert s.get(p) == d[p] and s.get(q) == d.get(q, "")


def test_partial_persistent_union_find():
    for _ in range(150):
        n = random.randint(1, 8)
        uf = PartialPersistentUnionFind(n)
        es = []
        for _ in range(10):
            c = components(n, es)
            u, v = random.randrange(n), random.randrange(n)
            assert uf.union(u, v) == (c[u] != c[v])
            es.append((u, v))
        cs = [components(n, es[:t]) for t in range(11)]
        for u in range(n):
            for v in range(n):
                for t in range(11):
                    assert uf.same(t, u, v) == (cs[t][u] == cs[t][v])
                    assert uf.size(t, u) == cs[t].count(cs[t][u])
                assert uf.connected_time(u, v) == next((t for t in range(11) if cs[t][u] == cs[t][v]), -1)


def test_rectangle_sum():
    for _ in range(150):
        h, w = random.randint(1, 7), random.randint(1, 7)
        pts = [(random.randrange(h), random.randrange(w)) for _ in range(15)]
        rs = RectangleSum(pts)
        d = [[0] * w for _ in range(h)]
        for x, y in pts:
            v = random.randint(-9, 9)
            rs.add(x, y, v)
            d[x][y] += v
            x1, x2 = lr(h)
            y1, y2 = lr(w)
            s = sum(sum(row[y1:y2]) for row in d[x1:x2])
            assert rs.sum(x1, y1, x2, y2) == s
        assert rs.sum(-5, -5, 100, 100) == sum(map(sum, d))


def test_binary_trie():
    for _ in range(200):
        B = random.randint(1, 5)
        t = BinaryTrie(B)
        a = []
        for _ in range(25):
            v, x = random.randrange(1 << B), random.randrange(1 << B)
            if a and random.random() < 0.4:
                v = random.choice(a)
                a.remove(v)
                t.remove(v)
            else:
                k = random.randint(1, 2)
                t.add(v, k)
                a += [v] * k
            b = sorted(v ^ x for v in a)
            assert len(t) == len(a) and t.count(x) == a.count(x)
            assert [t.kth(k, x) for k in range(len(a))] == b
            if a:
                assert (t.xor_min(x), t.xor_max(x)) == (b[0], b[-1])
            for lim in range(-1, (1 << B) + 2):
                assert t.count_less(lim, x) == bisect_left(b, lim)


def test_implicit_treap():
    for _ in range(200):
        a = random.choices("abcdef", k=random.randint(0, 10))
        t = ImplicitTreap(a, cat, "")
        for _ in range(30):
            n = len(a)
            k = random.randrange(6)
            l, r = lr(n)
            if k == 0:
                t.insert(l, "z")
                a.insert(l, "z")
            elif k == 1 and l < n:
                assert t.pop(l) == a.pop(l)
            elif k == 2:
                t.reverse(l, r)
                a[l:r] = a[l:r][::-1]
            elif k == 3:
                i = random.randint(0, n - (r - l))
                t.move(l, r, i)
                b = a[l:r]
                del a[l:r]
                a[i:i] = b
            elif k == 4 and l < n:
                t.set(l, "y")
                a[l] = "y"
            n = len(a)
            l, r = lr(n)
            assert t.prod(l, r) == "".join(a[l:r]) and len(t) == n
            if l < n:
                assert t.get(l) == a[l]
        assert t.tolist() == a
    t = ImplicitTreap([3, 1, 2])
    t.reverse(0, 2)
    assert t.tolist() == [1, 3, 2]


def test_slope_trick():
    for _ in range(300):
        X = range(-60, 61)
        f = {x: 0 for x in X}
        s = SlopeTrick()
        for _ in range(8):
            a = random.randint(-8, 8)
            k = random.randrange(7)
            if k == 0:
                s.add_const(a)
                f = {x: y + a for x, y in f.items()}
            elif k == 1:
                s.add_right(a)
                f = {x: y + max(0, x - a) for x, y in f.items()}
            elif k == 2:
                s.add_left(a)
                f = {x: y + max(0, a - x) for x, y in f.items()}
            elif k == 3:
                s.add_abs(a)
                f = {x: y + abs(x - a) for x, y in f.items()}
            elif k == 4:
                p, q = sorted(random.randint(-3, 3) for _ in range(2))
                s.shift(p, q)
                f = {x: min(f[y] for y in range(x - q, x - p + 1) if y in f) for x in f
                     if x - q in f and x - p in f}
            elif k == 5:
                s.prefix_min()
                f = {x: min(f[y] for y in f if y <= x) for x in f}
            else:
                s.suffix_min()
                f = {x: min(f[y] for y in f if y >= x) for x in f}
            m = min(f.values())
            assert s.min == m
            l, r = s.argmin()
            arg = [x for x in f if f[x] == m]
            assert (max(l, min(f)), min(r, max(f))) == (min(arg), max(arg))
            assert all(s.eval(x) == y for x, y in f.items())


def test_fast_set():
    for _ in range(200):
        n = random.choice([1, 31, 32, 33, 1024, 1025, 40000])
        s = FastSet(n)
        a = set()
        for _ in range(40):
            x = random.choice([0, n - 1, random.randrange(n), random.randrange(min(n, 40))])
            if random.random() < 0.6:
                s.add(x)
                a.add(x)
            else:
                s.discard(x)
                a.discard(x)
            x = random.choice([-1, 0, n - 1, n, n + 5000, random.randrange(n)])
            assert s.next(x) == min((v for v in a if v >= x), default=-1)
            assert s.prev(x) == max((v for v in a if v <= x), default=-1)
            if 0 <= x < n:
                assert (x in s) == (x in a)


def test_top_k_sum():
    for _ in range(300):
        k = random.randint(0, 4)
        t = TopKSum(k)
        a = []
        for _ in range(30):
            if a and random.random() < 0.45:
                x = random.choice(a)
                a.remove(x)
                t.remove(x)
            else:
                x = random.randint(-5, 5)
                a.append(x)
                t.add(x)
            assert t.sum == sum(sorted(a, reverse=True)[:k])


def test_run_subarray_hash_segtree():
    for _ in range(300):
        n = random.randint(1, 10)
        a = [random.randint(-2, 2) for _ in range(n)]
        s = random.choices("()", k=n)
        ms, lg, h = MaxSubarraySegTree(a), LongestRunSegTree(a), HashSegTree(s)
        g = HashSegTree(s[::-1])
        for _ in range(4):
            for l in range(n):
                for r in range(l + 1, n + 1):
                    b = a[l:r]
                    subs = [b[i:j] for i in range(r - l) for j in range(i + 1, r - l + 1)]
                    assert ms.prod(l, r) == max(map(sum, subs))
                    assert lg.prod(l, r) == max(len(x) for x in subs if len(set(x)) == 1)
                    assert (h.get(l, r) == g.get(n - r, n - l)) == (s[l:r] == s[l:r][::-1])
                    assert all((h.get(l, r) == h.get(i, i + r - l)) == (s[l:r] == s[i:i + r - l])
                               for i in range(n - r + l + 1))
            assert lg.prod(0, 0) == h.get(1, 1) == 0
            p, x, c = random.randrange(n), random.randint(-2, 2), random.choice("()")
            a[p], s[p] = x, c
            ms.set(p, x)
            lg.set(p, x)
            h.set(p, c)
            g.set(n - 1 - p, c)


def test_rectangle_sum_static():
    for _ in range(300):
        ps = [(random.randrange(6), random.randrange(6), random.randint(-3, 5)) for _ in range(random.randint(0, 8))]
        qs = [(*random.choices(range(-1, 8), k=2),) * 2 for _ in range(3)]
        qs = [(a, b, a + random.randint(0, 5), b + random.randint(0, 5)) for a, b, _, _ in qs]
        assert rectangle_sum_static(ps, qs) == [sum(w for x, y, w in ps if a <= x < c and b <= y < d)
                                                for a, b, c, d in qs]


def random_tree(n):
    k = random.choice([1, 2, n])
    p = list(range(n))
    random.shuffle(p)
    g = [[] for _ in range(n)]
    for i in range(1, n):
        j = random.randrange(max(0, i - k), i)
        g[p[i]].append(p[j])
        g[p[j]].append(p[i])
    return g


def path(g, u, v):
    st = [(u, [u])]
    while st:
        x, p = st.pop()
        if x == v:
            return p
        for y in g[x]:
            if len(p) < 2 or y != p[-2]:
                st.append((y, p + [y]))
    return None


def parents(g, root):
    par = {root: -1}
    st = [root]
    for v in st:
        for u in g[v]:
            if u != par[v]:
                par[u] = v
                st.append(u)
    return par, st


def lca(g, root, u, v):
    a, b = path(g, root, u), path(g, root, v)
    return [x for x, y in zip(a, b) if x == y][-1]


def test_hld():
    for _ in range(200):
        n = random.randint(1, 12)
        g = random_tree(n)
        root = random.randrange(n)
        h = HLD(g, root)
        par, _ = parents(g, root)
        assert sorted(h.order) == list(range(n)) and all(h.order[h.pos[v]] == v for v in range(n))
        for u in range(n):
            l, r = h.subtree(u)
            sub = {v for v in range(n) if u in path(g, root, v)}
            assert set(h.order[l:r]) == sub and r - l == len(sub)
            l, r = h.subtree(u, True)
            assert set(h.order[l:r]) == sub - {u}
            for v in range(n):
                p = path(g, u, v)
                a = lca(g, root, u, v)
                assert h.lca(u, v) == a and h.dist(u, v) == len(p) - 1
                assert sorted(x for l, r in h.path(u, v) for x in h.order[l:r]) == sorted(p)
                assert sorted(x for l, r in h.path(u, v, True) for x in h.order[l:r]) == sorted(set(p) - {a})
                for e in (False, True):
                    q = []
                    for l, r, rev in h.path_ordered(u, v, e):
                        assert l < r
                        q += h.order[l:r][::-1] if rev else h.order[l:r]
                    assert q == [x for x in p if not e or x != a]
                for k in range(n + 1):
                    assert h.jump(u, v, k) == (p[k] if k < len(p) else -1)
            up = path(g, u, root)
            for k in range(n + 1):
                assert h.ancestor(u, k) == (up[k] if k < len(up) else -1)


def test_link_cut_tree():
    for _ in range(200):
        n = random.randint(1, 9)
        a = random.choices("abcdef", k=n)
        t = LinkCutTree(a, lambda x, y: x + y, "")
        g = [[] for _ in range(n)]
        for _ in range(60):
            u, v = random.randrange(n), random.randrange(n)
            p = path(g, u, v)
            assert t.same(u, v) == (p is not None)
            if p is None:
                t.link(u, v)
                g[u].append(v)
                g[v].append(u)
            else:
                assert t.prod(u, v) == "".join(a[x] for x in p)
                r = random.choice(p)
                w = random.choice([x for x in range(n) if path(g, r, x)])
                assert t.lca(w, u, v) == lca(g, w, u, v)
                if v in g[u] and random.random() < 0.7:
                    t.cut(u, v)
                    g[u].remove(v)
                    g[v].remove(u)
            if random.random() < 0.3:
                a[u] = random.choice("xyz")
                t.set(u, a[u])
            assert t.get(v) == a[v]


def comps(n, edges, skip=()):
    c = list(range(n))
    for u, v in edges:
        if u in skip or v in skip or c[u] == c[v]:
            continue
        a, b = c[u], c[v]
        c = [a if x == b else x for x in c]
    return c


def test_offline_dynamic_connectivity():
    for _ in range(300):
        n = random.randint(1, 7)
        d = OfflineDynamicConnectivity(n)
        es = []
        want = []
        for _ in range(random.randint(0, 40)):
            u, v = random.randrange(n), random.randrange(n)
            k = random.randrange(6)
            c = comps(n, es)
            if k <= 1:
                d.add(u, v)
                es.append((u, v))
            elif k == 2 and es:
                u, v = es.pop(random.randrange(len(es)))
                d.remove(*random.choice([(u, v), (v, u)]))
            elif k == 3:
                d.same(u, v)
                want.append(c[u] == c[v])
            elif k == 4:
                d.size(u)
                want.append(c.count(c[u]))
            elif k == 5:
                d.count()
                want.append(len(set(c)))
        assert d.solve() == want


MOD = 998244353


def naive(a, b):
    c = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def rnd(n, m=MOD):
    return [random.randrange(m) for _ in range(n)]


def test_ntt():
    for mod in (MOD, 469762049, 167772161, 1224736769):
        for n, m in [(0, 3), (1, 1), (5, 40), (33, 33), (40, 100), (64, 65), (200, 57)]:
            a, b = rnd(n, mod), rnd(m, mod)
            assert ntt.convolution(mod, a, b) == [x % mod for x in naive(a, b)]
        a = rnd(50, mod)
        assert ntt.convolution(mod, a, a) == [x % mod for x in naive(a, a)]
    a = [random.randint(-10 ** 12, 10 ** 12) for _ in range(70)]
    assert ntt.convolution(MOD, a, a[:40]) == [x % MOD for x in naive(a, a[:40])]


def test_linear_recurrence():
    for _ in range(200):
        k = random.randint(1, 5)
        m = random.choice([3, MOD])
        c, a = rnd(k, m), rnd(k, m)
        s = a[:]
        for i in range(k, 40):
            s.append(sum(c[j] * s[i - 1 - j] for j in range(k)) % MOD)
        n = random.randrange(40)
        assert recurrence_kth(c, a, n) == s[n] % MOD
        assert guess_kth(s[:2 * k], n) == s[n] % MOD
        d = berlekamp_massey(s)
        assert len(d) <= k
        assert all(s[i] % MOD == sum(d[j] * s[i - 1 - j] for j in range(len(d))) % MOD for i in range(len(d), 40))
        p, q = rnd(random.randint(1, 7)), [random.randrange(1, MOD)] + rnd(random.randint(0, 4))
        # p / q を先頭から順に計算する
        g = []
        iq = pow(q[0], -1, MOD)
        for i in range(40):
            t = (p[i] if i < len(p) else 0) - sum(q[j] * g[i - j] for j in range(1, min(i, len(q) - 1) + 1))
            g.append(t * iq % MOD)
        assert bostan_mori(p, q, n) == g[n]
    fib = [0, 1]
    while len(fib) < 10:
        fib.append(fib[-1] + fib[-2])
    from matrix import mat_pow
    assert guess_kth(fib, 10 ** 18) == mat_pow([[1, 1], [1, 0]], 10 ** 18)[0][1]
    assert guess_kth([0] * 6, 100) == 0


def rs(lo, hi, k=2):
    return "".join(random.choices("abcdef"[:k], k=random.randint(lo, hi)))


def occ(s, t):
    return [i for i in range(len(s) - len(t) + 1) if s[i:i + len(t)] == t]


def test_suffix_automaton():
    for _ in range(500):
        s, t = rs(0, 12), rs(0, 8, 3)
        a = SuffixAutomaton(s)
        subs = {s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)}
        assert a.distinct() == len(subs)
        cnt = a.occurrences()
        for u in subs:
            v = a.find(u)
            assert cnt[v] == len(occ(s, u)) and a.len[a.link[v]] < len(u) <= a.len[v]
        assert (a.find(t) >= 0) == (t in s)
        k, i = a.longest_common(t)
        assert t[i:i + k] in s
        assert k == max(y - x for x in range(len(t) + 1) for y in range(x, len(t) + 1) if t[x:y] in s)


def test_ntt_can_replace_acl(monkeypatch):
    # ntt.py を貼って差し替えても同じ結果になること
    c, a = rnd(100), rnd(100)
    old = linear_recurrence.recurrence_kth(c, a, 10 ** 18)
    monkeypatch.setattr(linear_recurrence, "convolution", ntt.convolution)
    assert linear_recurrence.recurrence_kth(c, a, 10 ** 18) == old


def test_segtree_2d():
    for op, e in ((gcd, 0), (min, 100), (lambda x, y: x + y, 0)):
        for _ in range(80):
            h, w = random.randint(1, 6), random.randint(1, 6)
            g = [[random.randint(1, 30) for _ in range(w)] for _ in range(h)]
            s = SegTree2D(op, e, g)
            for _ in range(10):
                x, y, v = random.randrange(h), random.randrange(w), random.randint(1, 30)
                s.set(x, y, v)
                g[x][y] = v
                assert s.get(x, y) == v
                x1, x2 = lr(h)
                y1, y2 = lr(w)
                res = e
                for row in g[x1:x2]:
                    for v in row[y1:y2]:
                        res = op(res, v)
                assert s.prod(x1, y1, x2, y2) == res


def test_segtree_2d_compressed():
    for op, e in ((gcd, 0), (min, 10 ** 9), (max, -10 ** 9), (lambda x, y: x + y, 0)):
        for _ in range(150):
            w = random.choice([3, 8, 10 ** 9])
            xy = [(random.randint(-w, w), random.randint(-w, w)) for _ in range(random.randint(0, 12))]
            init = [(x, y, random.choice([e, random.randint(1, 30)])) for x, y in xy]
            s = SegTree2DCompressed(op, e, init)
            d = {}
            for x, y, v in init:
                d[x, y] = op(d.get((x, y), e), v)
            for _ in range(15):
                if xy:
                    x, y = random.choice(xy)
                    d[x, y] = random.choice([e, random.randint(1, 30)])
                    s.set(x, y, d[x, y])
                    assert s.get(x, y) == d[x, y]
                xs = [p[0] for p in xy] + [-w - 1, w + 1]
                ys = [p[1] for p in xy] + [-w - 1, w + 1]
                x1, x2, y1, y2 = [random.choice(c) + random.randint(0, 1) for c in (xs, xs, ys, ys)]
                res = e
                for (x, y), v in d.items():
                    if x1 <= x < x2 and y1 <= y < y2:
                        res = op(res, v)
                assert s.prod(x1, y1, x2, y2) == res
