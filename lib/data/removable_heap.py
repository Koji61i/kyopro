# https://github.com/Koji61i/kyopro/blob/main/lib/data/removable_heap.py
from heapq import heapify, heappush, heappop


class RemovableHeap:
    """
    好きな要素を削除できる優先度付きキュー (最小値を取り出す)。各操作 ならし O(log N)

    h = RemovableHeap([3, 1, 2])
    h.push(x)
    h.remove(x)  # x を 1 個削除する。必ず入っている値を渡すこと
    h.min()      # 最小値を見る
    h.pop()      # 最小値を取り出す
    len(h)
    """

    def __init__(self, a=()):
        self.heap = list(a)
        heapify(self.heap)
        self.trash = []  # 削除予定の要素。最小値になったときに実際に消す

    def push(self, x):
        heappush(self.heap, x)

    def remove(self, x):
        heappush(self.trash, x)

    def min(self):
        while self.trash and self.heap[0] == self.trash[0]:
            heappop(self.heap)
            heappop(self.trash)
        return self.heap[0]

    def pop(self):
        self.min()
        return heappop(self.heap)

    def __len__(self):
        return len(self.heap) - len(self.trash)
