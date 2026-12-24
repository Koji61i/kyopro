import random

import pytest
from bucket_list import BucketList
from interval_set import IntervalSet
from lazy_segtree_presets import (range_add_max, range_add_min, range_assign_max, range_assign_min,
                                  range_assign_sum, range_flip_sum)
from mo import mo
from range_add_sum import RangeAddSum
from range_affine_sum import RangeAffineSum
from removable_heap import RemovableHeap
from weighted_union_find import WeightedUnionFind

INF = 10 ** 18


def lr(n):
    return sorted(random.choices(range(n + 1), k=2))


def test_weighted_union_find():
    for _ in range(300):
        n = random.randint(1, 8)
        uf = WeightedUnionFind(n)
        val = [0] * n
        group = [{i} for i in range(n)]
        for _ in range(15):
            x, y, w = random.randrange(n), random.randrange(n), random.randint(-3, 3)
            if y in group[x]:
                assert uf.union(x, y, w) == (val[y] - val[x] == w)
            else:
                assert uf.union(x, y, w)
                d = val[x] + w - val[y]
                for v in group[y]:
                    val[v] += d
                g = group[x] | group[y]
                for v in g:
                    group[v] = g
            for a in range(n):
                assert uf.size(a) == len(group[a])
                for b in range(n):
                    assert uf.same(a, b) == (b in group[a])
                    assert uf.diff(a, b) == (val[b] - val[a] if b in group[a] else None)


def test_range_add_sum():
    for _ in range(200):
        n = random.randint(1, 10)
        a = [random.randint(-5, 5) for _ in range(n)]
        r = RangeAddSum(a)
        if random.random() < 0.3:
            r, a = RangeAddSum(n), [0] * n
        for _ in range(20):
            l, h = lr(n)
            x = random.randint(-5, 5)
            r.add(l, h, x)
            a[l:h] = [v + x for v in a[l:h]]
            l, h = lr(n)
            assert r.sum(l, h) == sum(a[l:h])


@pytest.mark.parametrize("make, apply, prod", [
    (range_add_min, lambda f, v: v + f, lambda b: min(b, default=INF)),
    (range_add_max, lambda f, v: v + f, lambda b: max(b, default=-INF)),
    (range_assign_min, lambda f, v: f, lambda b: min(b, default=INF)),
    (range_assign_max, lambda f, v: f, lambda b: max(b, default=-INF)),
    (range_assign_sum, lambda f, v: f, lambda b: (sum(b), len(b))),
    (range_flip_sum, lambda f, v: v ^ f, lambda b: (sum(b), len(b))),
])
def test_lazy_segtree(make, apply, prod):
    for _ in range(150):
        n = random.randint(1, 10)
        flip = make is range_flip_sum
        a = [random.randint(0, 1) if flip else random.randint(-5, 5) for _ in range(n)]
        seg = make(a)
        for _ in range(20):
            l, r = lr(n)
            f = random.randint(-5, 5)
            if flip:
                f = random.randint(0, 1)
            seg.apply(l, r, f)
            a[l:r] = [apply(f, v) for v in a[l:r]]
            l, r = lr(n)
            assert seg.prod(l, r) == prod(a[l:r])


def test_range_affine_sum():
    for mod in (998244353, 10 ** 9 + 7, 2 ** 30, 7):
        for _ in range(60):
            n = random.randint(1, 10)
            a = [random.randint(-10 ** 10, 10 ** 10) for _ in range(n)]
            s = RangeAffineSum(a, mod)
            for _ in range(20):
                l, r = lr(n)
                b, c = random.choice([-1, 0, 1, 2, mod - 1]), random.choice([-3, 0, 5, mod - 1])
                s.apply(l, r, b, c)
                a[l:r] = [b * v + c for v in a[l:r]]
                l, r = lr(n)
                assert s.sum(l, r) == sum(a[l:r]) % mod


def test_interval_set():
    for _ in range(500):
        s, naive = IntervalSet(), set()
        for _ in range(15):
            l, r = lr(12)
            if random.random() < 0.6:
                s.add(l, r)
                naive |= set(range(l, r))
            else:
                s.remove(l, r)
                naive -= set(range(l, r))
            iv = s.intervals()
            assert {x for a, b in iv for x in range(a, b)} == naive and s.total == len(naive)
            assert all(a < b for a, b in iv) and all(p[1] < q[0] for p, q in zip(iv, iv[1:]))
            for x in range(-1, 14):
                hit = [t for t in iv if t[0] <= x < t[1]]
                assert s.interval(x) == (hit[0] if hit else None)
                assert s.mex(x) == next(y for y in range(x, 20) if y not in naive)


def test_removable_heap():
    for _ in range(300):
        a = [random.randint(0, 5) for _ in range(random.randint(0, 5))]
        h = RemovableHeap(a)
        for _ in range(30):
            t = random.random()
            if t < 0.5 or not a:
                x = random.randint(0, 5)
                h.push(x)
                a.append(x)
            elif t < 0.75:
                x = random.choice(a)
                h.remove(x)
                a.remove(x)
            else:
                assert h.pop() == min(a)
                a.remove(min(a))
            assert len(h) == len(a) and (not a or h.min() == min(a))


def test_mo():
    for _ in range(200):
        n = random.randint(1, 12)
        a = [random.randint(0, 4) for _ in range(n)]
        queries = [tuple(lr(n)) for _ in range(random.randint(0, 15))]
        cnt = [0] * 5
        kinds = 0

        def add(i):
            nonlocal kinds
            cnt[a[i]] += 1
            kinds += cnt[a[i]] == 1

        def remove(i):
            nonlocal kinds
            cnt[a[i]] -= 1
            kinds -= cnt[a[i]] == 0

        assert mo(n, queries, add, remove, lambda: kinds) == [len(set(a[l:r])) for l, r in queries]


def test_bucket_list():
    a, b = [], BucketList()
    for _ in range(3000):
        if random.random() < 0.6 or not a:
            i, x = random.randint(0, len(a)), random.random()
            a.insert(i, x)
            b.insert(i, x)
        else:
            i = random.randrange(len(a))
            assert a.pop(i) == b.pop(i)
        assert len(a) == len(b)
    assert list(b) == a
