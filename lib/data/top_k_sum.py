# https://github.com/Koji61i/kyopro/blob/main/lib/data/top_k_sum.py
from sortedcontainers import SortedList


class TopKSum:
    """
    追加・削除しながら、大きい方から k 個の和を管理する (k 個未満なら全部の和)。各操作 O(log N)

    t = TopKSum(k)
    t.add(x)
    t.remove(x)   # 必ず入っている値を渡すこと
    t.sum         # 大きい方から k 個の和

    小さい方から k 個の和: すべて符号を逆にして入れ、-t.sum
    """

    def __init__(self, k):
        self.k = k
        self.top = SortedList()
        self.rest = SortedList()
        self.sum = 0

    def add(self, x):
        self.top.add(x)
        self.sum += x
        if len(self.top) > self.k:
            y = self.top.pop(0)
            self.sum -= y
            self.rest.add(y)

    def remove(self, x):
        if self.top and x >= self.top[0]:
            self.top.remove(x)
            self.sum -= x
            if self.rest:
                y = self.rest.pop()
                self.sum += y
                self.top.add(y)
        else:
            self.rest.remove(x)
