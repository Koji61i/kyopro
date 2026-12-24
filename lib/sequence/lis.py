# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/lis.py
from bisect import bisect_left, bisect_right


def lis(a, strict=True):
    """
    最長増加部分列。O(N log N)

    strict=True : 狭義 (a < b < c)、strict=False : 広義 (a <= b <= c)
    返り値: 選ぶ要素の添字のリスト。長さだけなら len(lis(a))
    """
    search = bisect_left if strict else bisect_right
    tail = []      # tail[k] = 長さ k+1 の増加部分列の、末尾の最小値
    tail_idx = []
    prev = [-1] * len(a)
    for i, x in enumerate(a):
        k = search(tail, x)
        if k == len(tail):
            tail.append(x)
            tail_idx.append(i)
        else:
            tail[k] = x
            tail_idx[k] = i
        if k > 0:
            prev[i] = tail_idx[k - 1]
    res = []
    i = tail_idx[-1] if tail_idx else -1
    while i != -1:
        res.append(i)
        i = prev[i]
    return res[::-1]
