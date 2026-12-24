# https://github.com/Koji61i/kyopro/blob/main/lib/data/wavelet_matrix.py
from bisect import bisect_left


class WaveletMatrix:
    """
    変更のない列の区間 [l, r) について、順位や個数を答える。構築 O(N log N)、各クエリ O(log N)

    w = WaveletMatrix(a)       # 値は負でも大きくてもよい (内部で座標圧縮する)
    w.kth(l, r, k)             # 小さい方から k 番目 (0-indexed)
    w.kth_largest(l, r, k)     # 大きい方から k 番目 (0-indexed)
    w.count_less(l, r, x)      # x 未満の個数
    w.count(l, r, lo, hi)      # lo 以上 hi 未満の個数
    w.sum_less(l, r, x)        # x 未満の値の和
    w.sum_smallest(l, r, k)    # 小さい方から k 個の和
    w.prev(l, r, x)            # x 未満で最大の値 (なければ None)
    w.next(l, r, x)            # x 以上で最小の値 (なければ None)
    """

    def __init__(self, a):
        self.xs = sorted(set(a))
        idx = {x: i for i, x in enumerate(self.xs)}
        cur = [idx[x] for x in a]
        self.log = max(len(self.xs) - 1, 0).bit_length()
        self.zeros = []  # zeros[i][j] = 上から i 段目で、先頭 j 個のうち bit が 0 の個数
        self.sums = [self._cumsum(cur)]
        for b in range(self.log - 1, -1, -1):
            z = [0]
            c = 0
            left = []
            right = []
            for x in cur:
                if x >> b & 1:
                    right.append(x)
                else:
                    left.append(x)
                    c += 1
                z.append(c)
            self.zeros.append(z)
            cur = left + right
            self.sums.append(self._cumsum(cur))

    def _cumsum(self, cur):
        s = [0]
        t = 0
        xs = self.xs
        for i in cur:
            t += xs[i]
            s.append(t)
        return s

    def kth(self, l, r, k):
        res = 0
        for z in self.zeros:
            l0, r0 = z[l], z[r]
            res <<= 1
            if k < r0 - l0:
                l, r = l0, r0
            else:
                k -= r0 - l0
                l += z[-1] - l0
                r += z[-1] - r0
                res |= 1
        return self.xs[res]

    def kth_largest(self, l, r, k):
        return self.kth(l, r, r - l - 1 - k)

    def sum_less(self, l, r, x):
        i = bisect_left(self.xs, x)
        if i == len(self.xs):
            return self.sums[0][r] - self.sums[0][l]
        total = 0
        b = self.log
        for z, s in zip(self.zeros, self.sums[1:]):
            b -= 1
            l0, r0 = z[l], z[r]
            if i >> b & 1:
                total += s[r0] - s[l0]
                l += z[-1] - l0
                r += z[-1] - r0
            else:
                l, r = l0, r0
        return total

    def count_less(self, l, r, x):
        i = bisect_left(self.xs, x)
        if i == len(self.xs):
            return r - l
        cnt = 0
        b = self.log
        for z in self.zeros:
            b -= 1
            l0, r0 = z[l], z[r]
            if i >> b & 1:
                cnt += r0 - l0
                l += z[-1] - l0
                r += z[-1] - r0
            else:
                l, r = l0, r0
        return cnt

    def count(self, l, r, lo, hi):
        return max(0, self.count_less(l, r, hi) - self.count_less(l, r, lo))

    def sum_smallest(self, l, r, k):
        if k >= r - l:
            return self.sums[0][r] - self.sums[0][l]
        res = total = 0
        for z, s in zip(self.zeros, self.sums[1:]):
            l0, r0 = z[l], z[r]
            res <<= 1
            if k < r0 - l0:
                l, r = l0, r0
            else:
                k -= r0 - l0
                total += s[r0] - s[l0]
                l += z[-1] - l0
                r += z[-1] - r0
                res |= 1
        return total + k * self.xs[res]

    def prev(self, l, r, x):
        c = self.count_less(l, r, x)
        return self.kth(l, r, c - 1) if c else None

    def next(self, l, r, x):
        c = self.count_less(l, r, x)
        return self.kth(l, r, c) if c < r - l else None
