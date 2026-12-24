# https://github.com/Koji61i/kyopro/blob/main/lib/data/dynamic_segtree.py
class DynamicSegTree:
    """
    動的セグ木。使った場所だけ頂点を作るので、添字が 10^18 でも座標圧縮なしで使える
    各操作 O(log N)

    s = DynamicSegTree(op, e, n)  # 添字は 0 <= p < n
    s.set(p, x)
    s.get(p)
    s.prod(l, r)
    """

    def __init__(self, op, e, n):
        self.op = op
        self.e = e
        self.size = 1 << max(n - 1, 0).bit_length()
        # 番号 0 は「中身がすべて e」の頂点、1 が根
        self.left = [0, 0]
        self.right = [0, 0]
        self.val = [e, e]

    def set(self, p, x):
        left, right, val, op = self.left, self.right, self.val, self.op
        v = 1
        path = []
        half = self.size >> 1
        while half:
            path.append(v)
            child = right if p & half else left
            if child[v] == 0:
                child[v] = len(val)
                left.append(0)
                right.append(0)
                val.append(self.e)
            v = child[v]
            half >>= 1
        val[v] = x
        for v in reversed(path):
            val[v] = op(val[left[v]], val[right[v]])

    def get(self, p):
        v = 1
        half = self.size >> 1
        while half and v:
            v = self.right[v] if p & half else self.left[v]
            half >>= 1
        return self.val[v]

    def prod(self, l, r):
        if l >= r:
            return self.e
        left, right, val, op = self.left, self.right, self.val, self.op
        v = 1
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
