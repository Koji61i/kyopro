# https://github.com/Koji61i/kyopro/blob/main/lib/data/segtree_beats.py
class SegTreeBeats:
    """
    区間 chmin・chmax・加算と、区間の和・最小・最大。各操作 ならし O(log^2 N) 以下
    値の絶対値は 2^60 より十分小さいこと。定数倍は重い。PyPy で N = Q = 5 * 10^4 なら約 1.5 秒、2 * 10^5 なら約 8 秒

    s = SegTreeBeats(a)
    s.chmin(l, r, x)  # a[l:r] の各要素を min(a[i], x) にする
    s.chmax(l, r, x)  # a[l:r] の各要素を max(a[i], x) にする
    s.add(l, r, x)    # a[l:r] の各要素に x を足す
    s.sum(l, r)
    s.min(l, r)       # l < r であること
    s.max(l, r)
    """

    INF = 1 << 60

    def __init__(self, a):
        INF = self.INF
        self.log = max(len(a) - 1, 0).bit_length()
        self.n = n = 1 << self.log
        pad = n - len(a)
        # 最大値・2 番目に大きい値・最大値の個数 (最小値も同様)
        self.mx = [0] * n + list(a) + [-INF] * pad
        self.mx2 = [-INF] * (2 * n)
        self.mxc = [0] * n + [1] * len(a) + [0] * pad
        self.mn = [0] * n + list(a) + [INF] * pad
        self.mn2 = [INF] * (2 * n)
        self.mnc = self.mxc[:]
        self.sm = [0] * n + list(a) + [0] * pad
        self.cnt = self.mxc[:]
        self.lz = [0] * (2 * n)
        for k in range(n - 1, 0, -1):
            self.cnt[k] = self.cnt[2 * k] + self.cnt[2 * k + 1]
            self._pull(k)

    def _pull(self, k):
        l, r = 2 * k, 2 * k + 1
        self.sm[k] = self.sm[l] + self.sm[r]
        mx, mx2, mxc = self.mx, self.mx2, self.mxc
        if mx[l] < mx[r]:
            l, r = r, l
        mx[k] = mx[l]
        if mx[l] == mx[r]:
            mxc[k] = mxc[l] + mxc[r]
            mx2[k] = max(mx2[l], mx2[r])
        else:
            mxc[k] = mxc[l]
            mx2[k] = max(mx2[l], mx[r])
        mn, mn2, mnc = self.mn, self.mn2, self.mnc
        if mn[l] > mn[r]:
            l, r = r, l
        mn[k] = mn[l]
        if mn[l] == mn[r]:
            mnc[k] = mnc[l] + mnc[r]
            mn2[k] = min(mn2[l], mn2[r])
        else:
            mnc[k] = mnc[l]
            mn2[k] = min(mn2[l], mn[r])

    def _tag_min(self, k, x):
        old = self.mx[k]
        self.sm[k] += (x - old) * self.mxc[k]
        if self.mn[k] == old:
            self.mn[k] = x
        elif self.mn2[k] == old:
            self.mn2[k] = x
        self.mx[k] = x

    def _tag_max(self, k, x):
        old = self.mn[k]
        self.sm[k] += (x - old) * self.mnc[k]
        if self.mx[k] == old:
            self.mx[k] = x
        elif self.mx2[k] == old:
            self.mx2[k] = x
        self.mn[k] = x

    def _tag_add(self, k, x):
        self.sm[k] += x * self.cnt[k]
        self.mx[k] += x
        self.mx2[k] += x
        self.mn[k] += x
        self.mn2[k] += x
        self.lz[k] += x

    def _push(self, k):
        x = self.lz[k]
        if x:
            self._tag_add(2 * k, x)
            self._tag_add(2 * k + 1, x)
            self.lz[k] = 0
        mx, mn = self.mx, self.mn
        a, b = mx[k], mn[k]
        for c in (2 * k, 2 * k + 1):
            if mx[c] > a:
                self._tag_min(c, a)
            if mn[c] < b:
                self._tag_max(c, b)

    def _push_path(self, l, r):
        """葉 l, r - 1 の上にある、範囲からはみ出す頂点の値を下に伝える"""
        for i in range(self.log, 0, -1):
            if l >> i << i != l:
                self._push(l >> i)
            if r >> i << i != r and ((r - 1) >> i != l >> i or l >> i << i == l):
                self._push((r - 1) >> i)

    def _cover(self, l, r):
        """[l, r) をちょうど覆う頂点"""
        res = []
        while l < r:
            if l & 1:
                res.append(l)
                l += 1
            if r & 1:
                r -= 1
                res.append(r)
            l >>= 1
            r >>= 1
        return res

    def _pull_path(self, l, r):
        for i in range(1, self.log + 1):
            a, b = l >> i, (r - 1) >> i
            if a << i != l:
                self._pull(a)
            if r >> i << i != r and (a != b or a << i == l):
                self._pull(b)

    def chmin(self, l, r, x):
        if l >= r:
            return
        l += self.n
        r += self.n
        mx, mx2 = self.mx, self.mx2
        self._push_path(l, r)
        stack = self._cover(l, r)
        while stack:
            k = stack.pop()
            if k < 0:
                self._pull(~k)
            elif mx[k] > x:
                if mx2[k] < x:
                    self._tag_min(k, x)
                else:
                    self._push(k)
                    stack.append(~k)
                    stack.append(2 * k)
                    stack.append(2 * k + 1)
        self._pull_path(l, r)

    def chmax(self, l, r, x):
        if l >= r:
            return
        l += self.n
        r += self.n
        mn, mn2 = self.mn, self.mn2
        self._push_path(l, r)
        stack = self._cover(l, r)
        while stack:
            k = stack.pop()
            if k < 0:
                self._pull(~k)
            elif mn[k] < x:
                if mn2[k] > x:
                    self._tag_max(k, x)
                else:
                    self._push(k)
                    stack.append(~k)
                    stack.append(2 * k)
                    stack.append(2 * k + 1)
        self._pull_path(l, r)

    def add(self, l, r, x):
        if l >= r:
            return
        l += self.n
        r += self.n
        self._push_path(l, r)
        for k in self._cover(l, r):
            self._tag_add(k, x)
        self._pull_path(l, r)

    def _nodes(self, l, r):
        if l >= r:
            return []
        self._push_path(l + self.n, r + self.n)
        return self._cover(l + self.n, r + self.n)

    def sum(self, l, r):
        res = 0
        for k in self._nodes(l, r):
            res += self.sm[k]
        return res

    def min(self, l, r):
        return min([self.mn[k] for k in self._nodes(l, r)])

    def max(self, l, r):
        return max([self.mx[k] for k in self._nodes(l, r)])
