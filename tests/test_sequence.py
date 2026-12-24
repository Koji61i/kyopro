import random
from itertools import combinations, groupby
from math import gcd

from compress import compress
from cumsum_2d import CumSum2D
from imos_2d import Imos2D
from inversion import inversion
from lis import lis
from nearest_smaller import largest_rectangle, nearest_smaller
from rotate import rotate_left, rotate_right, transpose
from run_length import run_length
from sliding_window import sliding_max, sliding_min
from sparse_table import SparseTable


def arrays(count, max_n=9, lo=-4, hi=4):
    for _ in range(count):
        yield [random.randint(lo, hi) for _ in range(random.randint(0, max_n))]


def test_compress_run_length_inversion():
    for a in arrays(500):
        b, vals = compress(a)
        assert [vals[i] for i in b] == a and vals == sorted(set(a))
        assert run_length(a) == [(k, len(list(g))) for k, g in groupby(a)]
        assert inversion(a) == sum(x > y for x, y in combinations(a, 2))
    assert run_length("aabccc") == [("a", 2), ("b", 1), ("c", 3)]


def test_lis():
    for a in arrays(400, 8):
        for strict in (True, False):
            def ok(b):
                return all(x < y or (x == y and not strict) for x, y in zip(b, b[1:]))
            best = max(k for k in range(len(a) + 1) if any(ok(c) for c in combinations(a, k)))
            idx = lis(a, strict)
            assert len(idx) == best and idx == sorted(set(idx)) and ok([a[i] for i in idx])


def test_2d():
    for _ in range(200):
        H, W = random.randint(1, 5), random.randint(1, 5)
        g = [[random.randint(-5, 5) for _ in range(W)] for _ in range(H)]
        s = CumSum2D(g)
        im = Imos2D(H, W)
        want = [[0] * W for _ in range(H)]
        for _ in range(10):
            x1, x2 = sorted(random.choices(range(H + 1), k=2))
            y1, y2 = sorted(random.choices(range(W + 1), k=2))
            assert s.sum(x1, y1, x2, y2) == sum(g[i][j] for i in range(x1, x2) for j in range(y1, y2))
            v = random.randint(-3, 3)
            im.add(x1, y1, x2, y2, v)
            for i in range(x1, x2):
                for j in range(y1, y2):
                    want[i][j] += v
        assert im.build() == want
        assert rotate_right(g) == [[g[H - 1 - i][j] for i in range(H)] for j in range(W)]
        assert rotate_left(rotate_right(g)) == g == transpose(transpose(g))


def test_window_and_stack():
    for a in arrays(500):
        n = len(a)
        for k in range(1, n + 1):
            assert sliding_min(a, k) == [min(a[i:i + k]) for i in range(n - k + 1)]
            assert sliding_max(a, k) == [max(a[i:i + k]) for i in range(n - k + 1)]
        left, right = nearest_smaller(a)
        for i in range(n):
            assert left[i] == max([j for j in range(i) if a[j] < a[i]], default=-1)
            assert right[i] == min([j for j in range(i + 1, n) if a[j] < a[i]], default=n)
        h = [abs(x) for x in a]
        assert largest_rectangle(h) == max([min(h[l:r]) * (r - l) for l in range(n) for r in range(l + 1, n + 1)],
                                           default=0)


def test_sparse_table():
    for a in arrays(300):
        ts = [(SparseTable(a, min), min), (SparseTable(a, max), max), (SparseTable(a, gcd), lambda b: gcd(*b))]
        for l in range(len(a)):
            for r in range(l + 1, len(a) + 1):
                assert all(t.prod(l, r) == f(a[l:r]) for t, f in ts)
