# https://github.com/Koji61i/kyopro/blob/main/lib/data/implicit_treap.py
class ImplicitTreap:
    """
    途中への挿入・削除・区間の反転・区間の移動・区間の総積ができる列 (平衡二分木)。各操作 O(log N)
    定数倍は重い。N, Q <= 10^5 くらいが目安

    t = ImplicitTreap(a, op, e)       # 総積がいらなければ ImplicitTreap(a)
    t.insert(i, x)
    t.pop(i)
    t.get(i), t.set(i, x)
    t.reverse(l, r)                   # a[l:r] を逆順にする
    t.move(l, r, i)                   # a[l:r] を抜き取り、残った列の i 番目の前に入れる
    t.prod(l, r)
    t.tolist(), len(t)
    """

    def __init__(self, a=(), op=lambda x, y: None, e=None):
        self.op = op
        self.e = e
        self.L, self.R = [0], [0]
        self.size = [0]
        self.val = [e]
        self.acc = [e]    # 部分木の総積
        self.racc = [e]   # 逆順の総積
        self.rev = [False]
        self.seed = 88172645463325252
        self.root = self._build(list(a), 0, len(a))

    def _new(self, x):
        self.L.append(0)
        self.R.append(0)
        self.size.append(1)
        self.val.append(x)
        self.acc.append(x)
        self.racc.append(x)
        self.rev.append(False)
        return len(self.val) - 1

    def _build(self, a, l, r):
        if l >= r:
            return 0
        m = (l + r) >> 1
        v = self._new(a[m])
        self.L[v] = self._build(a, l, m)
        self.R[v] = self._build(a, m + 1, r)
        self._pull(v)
        return v

    def _pull(self, v):
        l, r = self.L[v], self.R[v]
        self.size[v] = self.size[l] + self.size[r] + 1
        x = y = self.val[v]
        if l:
            x = self.op(self.acc[l], x)
            y = self.op(y, self.racc[l])
        if r:
            x = self.op(x, self.acc[r])
            y = self.op(self.racc[r], y)
        self.acc[v] = x
        self.racc[v] = y

    def _flip(self, v):
        if v:
            self.L[v], self.R[v] = self.R[v], self.L[v]
            self.acc[v], self.racc[v] = self.racc[v], self.acc[v]
            self.rev[v] = not self.rev[v]

    def _push(self, v):
        if self.rev[v]:
            self._flip(self.L[v])
            self._flip(self.R[v])
            self.rev[v] = False

    def _merge(self, a, b):
        if a == 0 or b == 0:
            return a or b
        s = self.seed
        s ^= s << 7 & 0xFFFFFFFFFFFFFFF
        s ^= s >> 9
        self.seed = s
        # 大きさに比例した確率で根を選ぶ
        if s % (self.size[a] + self.size[b]) < self.size[a]:
            self._push(a)
            self.R[a] = self._merge(self.R[a], b)
            self._pull(a)
            return a
        self._push(b)
        self.L[b] = self._merge(a, self.L[b])
        self._pull(b)
        return b

    def _split(self, v, k):
        """先頭 k 個と残りに分ける"""
        if v == 0:
            return 0, 0
        self._push(v)
        s = self.size[self.L[v]]
        if k <= s:
            a, b = self._split(self.L[v], k)
            self.L[v] = b
            self._pull(v)
            return a, v
        a, b = self._split(self.R[v], k - s - 1)
        self.R[v] = a
        self._pull(v)
        return v, b

    def _split3(self, l, r):
        a, c = self._split(self.root, r)
        a, b = self._split(a, l)
        return a, b, c

    def insert(self, i, x):
        a, b = self._split(self.root, i)
        self.root = self._merge(self._merge(a, self._new(x)), b)

    def pop(self, i):
        a, b, c = self._split3(i, i + 1)
        self.root = self._merge(a, c)
        return self.val[b]

    def get(self, i):
        v = self.root
        while True:
            self._push(v)
            s = self.size[self.L[v]]
            if i == s:
                return self.val[v]
            if i < s:
                v = self.L[v]
            else:
                i -= s + 1
                v = self.R[v]

    def set(self, i, x):
        v = self.root
        path = []
        while True:
            self._push(v)
            path.append(v)
            s = self.size[self.L[v]]
            if i == s:
                break
            if i < s:
                v = self.L[v]
            else:
                i -= s + 1
                v = self.R[v]
        self.val[v] = x
        for v in reversed(path):
            self._pull(v)

    def reverse(self, l, r):
        a, b, c = self._split3(l, r)
        self._flip(b)
        self.root = self._merge(self._merge(a, b), c)

    def move(self, l, r, i):
        a, b, c = self._split3(l, r)
        a, c = self._split(self._merge(a, c), i)
        self.root = self._merge(self._merge(a, b), c)

    def prod(self, l, r):
        res = None
        first = True
        # 見る順番は左から右。~v は「頂点 v の値だけ」を表す
        stack = [(self.root, 0)]
        while stack:
            v, s = stack.pop()
            if v < 0:
                x = self.val[~v]
            else:
                t = s + self.size[v]
                if v == 0 or t <= l or r <= s:
                    continue
                if l <= s and t <= r:
                    x = self.acc[v]
                else:
                    self._push(v)
                    m = s + self.size[self.L[v]]
                    stack.append((self.R[v], m + 1))
                    if l <= m < r:
                        stack.append((~v, m))
                    stack.append((self.L[v], s))
                    continue
            res = x if first else self.op(res, x)
            first = False
        return self.e if first else res

    def tolist(self):
        res = []
        stack = []
        v = self.root
        while stack or v:
            while v:
                self._push(v)
                stack.append(v)
                v = self.L[v]
            v = stack.pop()
            res.append(self.val[v])
            v = self.R[v]
        return res

    def __len__(self):
        return self.size[self.root]
