# https://github.com/Koji61i/kyopro/blob/main/lib/data/fast_set.py
class FastSet:
    """
    0 以上 n 未満の整数の集合。前後の要素をとても速く探せる (SortedSet より速い)。各操作 O(log_32 N)

    s = FastSet(n)
    s.add(x)
    s.discard(x)     # なくてもよい
    x in s
    s.next(x)        # x 以上で最小の要素 (なければ -1)
    s.prev(x)        # x 以下で最大の要素 (なければ -1)
    """

    def __init__(self, n):
        self.seg = []
        while True:
            n = (n + 31) >> 5
            self.seg.append([0] * max(n, 1))
            if n <= 1:
                break

    def add(self, x):
        for s in self.seg:
            s[x >> 5] |= 1 << (x & 31)
            x >>= 5

    def discard(self, x):
        for s in self.seg:
            s[x >> 5] &= ~(1 << (x & 31))
            if s[x >> 5]:
                break
            x >>= 5

    def __contains__(self, x):
        return self.seg[0][x >> 5] >> (x & 31) & 1 == 1

    def next(self, x):
        if x < 0:
            x = 0
        seg = self.seg
        for h in range(len(seg)):
            if x >> 5 >= len(seg[h]):
                return -1
            d = seg[h][x >> 5] >> (x & 31)
            if d:
                x += (d & -d).bit_length() - 1
                for g in range(h - 1, -1, -1):
                    d = seg[g][x]
                    x = x << 5 | (d & -d).bit_length() - 1
                return x
            x = (x >> 5) + 1
        return -1

    def prev(self, x):
        seg = self.seg
        x = min(x, (len(seg[0]) << 5) - 1)
        for h in range(len(seg)):
            if x < 0:
                return -1
            d = seg[h][x >> 5] & (2 << (x & 31)) - 1
            if d:
                x = x >> 5 << 5 | d.bit_length() - 1
                for g in range(h - 1, -1, -1):
                    x = x << 5 | seg[g][x].bit_length() - 1
                return x
            x = (x >> 5) - 1
        return -1
