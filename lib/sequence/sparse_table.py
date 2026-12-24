# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/sparse_table.py
class SparseTable:
    """
    値が変わらない列の区間 min / max / gcd など。構築 O(N log N)、クエリ O(1)

    op は op(x, x) == x を満たすもの (min, max, gcd, &, |)。足し算には使えない

    st = SparseTable(a, min)
    st.prod(l, r)  # a[l:r] の最小値 (l < r)
    """

    def __init__(self, a, op=min):
        self.op = op
        self.table = [list(a)]
        w = 1
        while 2 * w <= len(a):
            t = self.table[-1]
            self.table.append([op(t[i], t[i + w]) for i in range(len(a) - 2 * w + 1)])
            w *= 2

    def prod(self, l, r):
        assert l < r
        k = (r - l).bit_length() - 1
        t = self.table[k]
        return self.op(t[l], t[r - (1 << k)])
