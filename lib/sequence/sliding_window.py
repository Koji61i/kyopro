# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/sliding_window.py
from collections import deque


def sliding_min(a, k):
    """長さ k の連続する区間それぞれの最小値。res[i] = min(a[i:i+k])。O(N)"""
    res = []
    que = deque()  # 最小値の候補の添字。a の値は左から昇順
    for i, x in enumerate(a):
        while que and a[que[-1]] >= x:
            que.pop()
        que.append(i)
        if que[0] == i - k:
            que.popleft()
        if i >= k - 1:
            res.append(a[que[0]])
    return res


def sliding_max(a, k):
    """長さ k の連続する区間それぞれの最大値。res[i] = max(a[i:i+k])。O(N)"""
    return [-x for x in sliding_min([-x for x in a], k)]
