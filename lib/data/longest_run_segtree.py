# https://github.com/Koji61i/kyopro/blob/main/lib/data/longest_run_segtree.py
class LongestRunSegTree:
    """
    1 点を変更しながら、区間の中の「同じ値が連続する最大の長さ」を答える。各操作 O(log N)

    s = LongestRunSegTree(a)   # 文字列でも整数のリストでもよい
    s.set(p, x)
    s.prod(l, r)
    """

    def __init__(self, a):
        self.a = a = list(a)
        self.n = n = 1 << max(len(a) - 1, 0).bit_length()
        # 頂点ごとの、左端から・右端から・全体で連続する長さ
        self.pre = [0] * n + [1] * len(a) + [0] * (n - len(a))
        self.suf = self.pre[:]
        self.best = self.pre[:]
        w = 1
        k = n >> 1
        while k:
            for i in range(k):
                self._pull(k + i, i * 2 * w, w)
            k >>= 1
            w *= 2

    def _pull(self, k, start, w):
        """頂点 k は [start, start + 2w) を受け持つ"""
        l, r = 2 * k, 2 * k + 1
        pre, suf, best = self.pre, self.suf, self.best
        p, s = pre[l], suf[r]
        b = best[l] if best[l] > best[r] else best[r]
        m = start + w
        if m < len(self.a) and self.a[m - 1] == self.a[m]:
            x = suf[l] + pre[r]
            if x > b:
                b = x
            if p == w:
                p += pre[r]
            if s == w:
                s += suf[l]
        pre[k] = p
        suf[k] = s
        best[k] = b

    def set(self, p, x):
        self.a[p] = x
        k = (p + self.n) >> 1
        w = 1
        while k:
            self._pull(k, p // (2 * w) * (2 * w), w)
            k >>= 1
            w *= 2

    def prod(self, l, r):
        a = self.a
        i = l
        l += self.n
        r += self.n
        left = []
        right = []
        w = 1
        while l < r:
            if l & 1:
                left.append((l, w))
                l += 1
            if r & 1:
                r -= 1
                right.append((r, w))
            l >>= 1
            r >>= 1
            w *= 2
        best = cur = 0
        for k, w in left + right[::-1]:
            # cur = i の直前で終わる連続の長さ
            if cur and a[i - 1] != a[i]:
                cur = 0
            x = cur + self.pre[k]
            best = max(best, x, self.best[k])
            cur = x if self.pre[k] == w else self.suf[k]
            i += w
        return best
