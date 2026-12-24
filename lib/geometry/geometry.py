# https://github.com/Koji61i/kyopro/blob/main/lib/geometry/geometry.py
from functools import cmp_to_key

# 点はすべて (x, y) のタプル。座標が整数なら誤差なしで計算できる


def cross(a, b, c):
    """
    a から見た b と c の外積 (b - a) × (c - a)。
    正: a → b の左側に c がある、負: 右側、0: 一直線上
    """
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def polygon_area2(p):
    """多角形の面積の 2 倍。頂点は周に沿って並べる"""
    s = 0
    for i in range(len(p)):
        s += p[i - 1][0] * p[i][1] - p[i - 1][1] * p[i][0]
    return abs(s)


def convex_hull(points):
    """
    凸包の頂点を反時計回りで返す (辺の途中にある点は含まない)。O(N log N)
    """
    p = sorted(set(points))
    if len(p) <= 2:
        return p

    def half(p):
        res = []
        for x in p:
            while len(res) >= 2 and cross(res[-2], res[-1], x) <= 0:
                res.pop()
            res.append(x)
        return res[:-1]

    return half(p) + half(p[::-1])


def segments_intersect(a, b, c, d):
    """線分 ab と線分 cd が共有点を持つか (端点で触れるだけでも True)"""
    for i in range(2):  # 一直線上にある場合のために、x と y の範囲を先に比べる
        if max(a[i], b[i]) < min(c[i], d[i]) or max(c[i], d[i]) < min(a[i], b[i]):
            return False
    return (cross(a, b, c) * cross(a, b, d) <= 0
            and cross(c, d, a) * cross(c, d, b) <= 0)


def sort_by_angle(points):
    """
    原点から見た偏角の順に並べる (x 軸の正の向きから反時計回り)。O(N log N)
    整数だけで計算するので誤差がない。(0, 0) は渡さないこと
    """
    def half(p):
        return 0 if p[1] > 0 or (p[1] == 0 and p[0] > 0) else 1

    def cmp(p, q):
        if half(p) != half(q):
            return half(p) - half(q)
        c = p[0] * q[1] - p[1] * q[0]
        return -1 if c > 0 else 1 if c < 0 else 0

    return sorted(points, key=cmp_to_key(cmp))
