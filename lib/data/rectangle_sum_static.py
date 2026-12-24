# https://github.com/Koji61i/kyopro/blob/main/lib/data/rectangle_sum_static.py
def rectangle_sum_static(points, queries):
    """
    点がすべて先に決まっているときの、長方形の和 (重みを 1 にすれば個数)。O((N + Q) log N)
    途中で点を足すなら rectangle_sum を使う

    points = [(x, y, 重み), ...]
    queries = [(x1, y1, x2, y2), ...]   # x1 <= x < x2, y1 <= y < y2 の和
    ans = rectangle_sum_static(points, queries)
    """
    from bisect import bisect_left
    n = len(points)
    by_y = sorted(range(n), key=lambda i: points[i][1])
    ys = [points[i][1] for i in by_y]
    rank = [0] * n
    for k, i in enumerate(by_y, 1):
        rank[i] = k
    by_x = sorted(range(n), key=lambda i: points[i][0])
    xs = [points[i][0] for i in by_x]
    # at[k] = x が小さい方から k 個の点だけを使って答える質問
    at = [[] for _ in range(n + 1)]
    bounds = []
    for q, (x1, y1, x2, y2) in enumerate(queries):
        at[bisect_left(xs, x1)].append(~q)
        at[bisect_left(xs, x2)].append(q)
        bounds.append((bisect_left(ys, y1), bisect_left(ys, y2)))
    bit = [0] * (n + 1)
    ans = [0] * len(queries)
    for k in range(n + 1):
        for q in at[k]:
            j, i = bounds[q if q >= 0 else ~q]
            s = 0
            while i:
                s += bit[i]
                i &= i - 1
            while j:
                s -= bit[j]
                j &= j - 1
            if q >= 0:
                ans[q] += s
            else:
                ans[~q] -= s
        if k < n:
            i = by_x[k]
            w = points[i][2]
            i = rank[i]
            while i <= n:
                bit[i] += w
                i += i & -i
    return ans
