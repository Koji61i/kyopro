# https://github.com/Koji61i/kyopro/blob/main/lib/data/max_subarray_segtree.py
class MaxSubarraySegTree:
    """
    1 点を変更しながら、区間の中の「連続部分列の和の最大値」を答える。各操作 O(log N)

    s = MaxSubarraySegTree(a)
    s.set(p, x)
    s.prod(l, r)   # a[l:r] の連続部分列 (1 個以上) の和の最大値。l < r であること
                   # 0 個でもよいなら max(0, s.prod(l, r))
    """

    def __init__(self, a):
        INF = 1 << 60
        self.n = n = 1 << max(len(a) - 1, 0).bit_length()
        pad = n - len(a)
        self.sum = [0] * n + list(a) + [0] * pad
        self.pre = [0] * n + list(a) + [-INF] * pad  # 左端から始まる和の最大
        self.suf = self.pre[:]                       # 右端で終わる和の最大
        self.best = self.pre[:]
        for k in range(n - 1, 0, -1):
            self._pull(k)

    def _pull(self, k):
        l, r = 2 * k, 2 * k + 1
        sm, pre, suf, best = self.sum, self.pre, self.suf, self.best
        sm[k] = sm[l] + sm[r]
        x, y = pre[l], sm[l] + pre[r]
        pre[k] = x if x > y else y
        x, y = suf[r], sm[r] + suf[l]
        suf[k] = x if x > y else y
        x, y = best[l], best[r]
        if y > x:
            x = y
        y = suf[l] + pre[r]
        best[k] = x if x > y else y

    def set(self, p, x):
        k = p + self.n
        self.sum[k] = self.pre[k] = self.suf[k] = self.best[k] = x
        k >>= 1
        while k:
            self._pull(k)
            k >>= 1

    def prod(self, l, r):
        l += self.n
        r += self.n
        nodes = []
        right = []
        while l < r:
            if l & 1:
                nodes.append(l)
                l += 1
            if r & 1:
                r -= 1
                right.append(r)
            l >>= 1
            r >>= 1
        # best = 今までの最大、cur = 今の右端で終わる和の最大
        best = cur = -1 << 60
        for k in nodes + right[::-1]:
            best = max(best, self.best[k], cur + self.pre[k])
            cur = max(cur + self.sum[k], self.suf[k])
        return best
