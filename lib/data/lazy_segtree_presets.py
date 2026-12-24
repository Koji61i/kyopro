# https://github.com/Koji61i/kyopro/blob/main/lib/data/lazy_segtree_presets.py
from atcoder.lazysegtree import LazySegTree

# ACL の遅延セグ木の、よく使う組み合わせ。必要な関数だけコピーして使う
#   seg = range_add_min(a)
#   seg.apply(l, r, x)  # a[l:r] に操作する
#   seg.prod(l, r)      # a[l:r] の答え

INF = 10 ** 18


def range_add_min(a):
    """区間に x を加算、区間の最小値"""
    return LazySegTree(min, INF, lambda f, x: f + x, lambda f, g: f + g, 0, a)


def range_add_max(a):
    """区間に x を加算、区間の最大値"""
    return LazySegTree(max, -INF, lambda f, x: f + x, lambda f, g: f + g, 0, a)


def range_assign_min(a):
    """区間を x に変更、区間の最小値"""
    return LazySegTree(min, INF,
                       lambda f, x: x if f is None else f,
                       lambda f, g: g if f is None else f, None, a)


def range_assign_max(a):
    """区間を x に変更、区間の最大値"""
    return LazySegTree(max, -INF,
                       lambda f, x: x if f is None else f,
                       lambda f, g: g if f is None else f, None, a)


def range_assign_sum(a):
    """区間を x に変更、区間の和。prod の返り値は (和, 要素数)"""
    return LazySegTree(lambda x, y: (x[0] + y[0], x[1] + y[1]), (0, 0),
                       lambda f, x: x if f is None else (f * x[1], x[1]),
                       lambda f, g: g if f is None else f, None,
                       [(x, 1) for x in a])


def range_flip_sum(a):
    """0/1 の列。区間の 0 と 1 を反転、区間の 1 の個数。apply(l, r, 1)。
    prod の返り値は (1 の個数, 要素数)"""
    return LazySegTree(lambda x, y: (x[0] + y[0], x[1] + y[1]), (0, 0),
                       lambda f, x: (x[1] - x[0], x[1]) if f else x,
                       lambda f, g: f ^ g, 0, [(x, 1) for x in a])
