# https://github.com/Koji61i/kyopro/blob/main/lib/data/binary_trie.py
class BinaryTrie:
    """
    0 以上 2^bits 未満の整数の多重集合。XOR した値の最小・最大・k 番目を答える。各操作 O(bits)

    t = BinaryTrie(30)
    t.add(v, k=1)           # v を k 個追加
    t.remove(v, k=1)        # v を k 個削除 (k 個以上入っていること)
    t.count(v)
    t.kth(k, x=0)           # v ^ x を小さい順に並べた k 番目 (0-indexed)
    t.xor_min(x)            # v ^ x の最小値
    t.xor_max(x)            # v ^ x の最大値
    t.count_less(lim, x=0)  # v ^ x < lim となる個数
    len(t)

    kth, xor_min, xor_max が返すのは v ^ x。元の v は (返り値) ^ x
    """

    def __init__(self, bits):
        self.bits = bits
        self.child = [0, 0]  # 頂点 i の子は child[2i], child[2i + 1]
        self.cnt = [0]

    def add(self, v, k=1):
        child, cnt = self.child, self.cnt
        p = 0
        cnt[0] += k
        for b in range(self.bits - 1, -1, -1):
            c = 2 * p + (v >> b & 1)
            if child[c] == 0:
                child[c] = len(cnt)
                cnt.append(0)
                child.append(0)
                child.append(0)
            p = child[c]
            cnt[p] += k

    def remove(self, v, k=1):
        self.add(v, -k)

    def count(self, v):
        p = 0
        for b in range(self.bits - 1, -1, -1):
            p = self.child[2 * p + (v >> b & 1)]
            if p == 0:
                return 0
        return self.cnt[p]

    def kth(self, k, x=0):
        child, cnt = self.child, self.cnt
        p = res = 0
        for b in range(self.bits - 1, -1, -1):
            d = x >> b & 1
            q = child[2 * p + d]
            c = cnt[q] if q else 0
            if k < c:
                p = q
            else:
                k -= c
                res |= 1 << b
                p = child[2 * p + (d ^ 1)]
        return res

    def xor_min(self, x):
        return self.kth(0, x)

    def xor_max(self, x):
        return self.kth(self.cnt[0] - 1, x)

    def count_less(self, lim, x=0):
        if lim >> self.bits:
            return self.cnt[0] if lim > 0 else 0
        p = res = 0
        for b in range(self.bits - 1, -1, -1):
            d = x >> b & 1
            if lim >> b & 1:
                q = self.child[2 * p + d]
                if q:
                    res += self.cnt[q]
                d ^= 1
            p = self.child[2 * p + d]
            if p == 0:
                break
        return res

    def __len__(self):
        return self.cnt[0]
