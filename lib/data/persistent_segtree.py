# https://github.com/Koji61i/kyopro/blob/main/lib/data/persistent_segtree.py
class PersistentSegTree:
    """
    永続セグ木。更新しても前の状態が残るセグ木。更新・取得 O(log N)

    st = PersistentSegTree(op, e, a)
    root = st.root               # 最初の状態
    root2 = st.set(root, p, x)   # root の p 番目を x に変えた新しい状態 (root は変わらない)
    st.get(root2, p)
    st.prod(root2, l, r)         # [l, r) の総積
    """

    def __init__(self, op, e, a):
        self.op = op
        self.e = e
        self.size = 1 << max(len(a) - 1, 0).bit_length()
        # 番号 0 は「中身がすべて e」の頂点
        self.left = [0]
        self.right = [0]
        self.val = [e]
        level = [self._node(0, 0, x) for x in a] + [0] * (self.size - len(a))
        while len(level) > 1:
            level = [self._merge(level[i], level[i + 1]) for i in range(0, len(level), 2)]
        self.root = level[0]

    def _node(self, l, r, x):
        self.left.append(l)
        self.right.append(r)
        self.val.append(x)
        return len(self.val) - 1

    def _merge(self, l, r):
        return self._node(l, r, self.op(self.val[l], self.val[r])) if l or r else 0

    def set(self, root, p, x):
        path = []
        half = self.size >> 1
        v = root
        while half:
            path.append(v)
            v = self.right[v] if p & half else self.left[v]
            half >>= 1
        new = self._node(0, 0, x)
        half = 1
        for v in reversed(path):
            if p & half:
                new = self._merge(self.left[v], new)
            else:
                new = self._merge(new, self.right[v])
            half <<= 1
        return new

    def get(self, root, p):
        half = self.size >> 1
        while half:
            root = self.right[root] if p & half else self.left[root]
            half >>= 1
        return self.val[root]

    def prod(self, root, l, r):
        if l >= r:
            return self.e
        left, right, val, op = self.left, self.right, self.val, self.op
        v = root
        s = self.size
        # [l, r) が左右に分かれるところまで下りる
        while r - l < s:
            s >>= 1
            if r <= s:
                v = left[v]
            elif l >= s:
                v = right[v]
                l -= s
                r -= s
            else:
                break
        else:
            return val[v]
        # 左側の子の [l, s) と、右側の子の [0, r - s)
        a = b = self.e
        u, w = left[v], right[v]
        r -= s
        t = s
        while l:
            t >>= 1
            if l < t:
                a = op(val[right[u]], a)
                u = left[u]
            else:
                l -= t
                u = right[u]
        while r < s:
            s >>= 1
            if r > s:
                b = op(b, val[left[w]])
                w = right[w]
                r -= s
            else:
                w = left[w]
        return op(op(val[u], a), op(b, val[w]))
