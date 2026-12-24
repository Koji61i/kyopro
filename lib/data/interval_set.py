# https://github.com/Koji61i/kyopro/blob/main/lib/data/interval_set.py
from sortedcontainers import SortedList


class IntervalSet:
    """
    整数の集合を、重ならない区間 [l, r) の集まりとして管理する。
    くっついた区間は自動で 1 つにまとめる。各操作 ならし O(log N) 程度

    s = IntervalSet()
    s.add(l, r)        # l 以上 r 未満を追加
    s.remove(l, r)     # l 以上 r 未満を削除
    s.interval(x)      # x を含む区間 (l, r)。なければ None
    s.mex(x)           # x 以上で、集合に入っていない最小の整数
    s.total            # 入っている整数の個数
    s.intervals()      # 区間のリスト (昇順)
    """

    def __init__(self):
        self.L = SortedList()  # 区間の左端
        self.R = {}            # 左端 → 右端
        self.total = 0

    def _insert(self, l, r):
        self.L.add(l)
        self.R[l] = r
        self.total += r - l

    def _pop(self, i):
        l = self.L.pop(i)
        r = self.R.pop(l)
        self.total -= r - l
        return l, r

    def add(self, l, r):
        if l >= r:
            return
        i = self.L.bisect_right(l) - 1
        if i < 0 or self.R[self.L[i]] < l:
            i += 1
        # i 番目から、[l, r) に触れる区間をすべて吸収する
        while i < len(self.L) and self.L[i] <= r:
            a, b = self._pop(i)
            l = min(l, a)
            r = max(r, b)
        self._insert(l, r)

    def remove(self, l, r):
        if l >= r:
            return
        i = self.L.bisect_right(l) - 1
        if i < 0 or self.R[self.L[i]] <= l:
            i += 1
        rest = []
        while i < len(self.L) and self.L[i] < r:
            a, b = self._pop(i)
            if a < l:
                rest.append((a, l))
            if r < b:
                rest.append((r, b))
        for a, b in rest:
            self._insert(a, b)

    def interval(self, x):
        i = self.L.bisect_right(x) - 1
        if i >= 0 and x < self.R[self.L[i]]:
            return self.L[i], self.R[self.L[i]]
        return None

    def mex(self, x=0):
        t = self.interval(x)
        return x if t is None else t[1]

    def intervals(self):
        return [(l, self.R[l]) for l in self.L]
