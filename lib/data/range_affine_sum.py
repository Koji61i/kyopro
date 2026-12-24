# https://github.com/Koji61i/kyopro/blob/main/lib/data/range_affine_sum.py
from atcoder.lazysegtree import LazySegTree


class RangeAffineSum:
    """
    区間の各要素 v を b * v + c に変更、区間の和 (mod)。各操作 O(log N)
    mod は 2^30 以下、要素数は 2^30 未満

    s = RangeAffineSum(a)
    s.apply(l, r, b, c)  # a[l:r] の各要素 v を b * v + c にする
    s.sum(l, r)          # a[l:r] の和 % mod

    b = 1 なら加算、b = 0 なら c への変更、c = 0 なら b 倍
    """

    def __init__(self, a, mod=998244353):
        # 速くするため、(和, 要素数) と (b, c) をそれぞれ 1 つの整数 (上位, 下位 30 bit) で持つ
        M = (1 << 30) - 1

        def op(x, y):
            return ((x >> 30) + (y >> 30)) % mod << 30 | (x & M) + (y & M)

        def mapping(f, x):
            n = x & M
            return ((f >> 30) * (x >> 30) + (f & M) * n) % mod << 30 | n

        def composition(f, g):
            b = f >> 30
            return b * (g >> 30) % mod << 30 | (b * (g & M) + (f & M)) % mod

        self.mod = mod
        self.seg = LazySegTree(op, 0, mapping, composition, 1 << 30, [x % mod << 30 | 1 for x in a])

    def apply(self, l, r, b, c):
        self.seg.apply(l, r, b % self.mod << 30 | c % self.mod)

    def sum(self, l, r):
        return self.seg.prod(l, r) >> 30
