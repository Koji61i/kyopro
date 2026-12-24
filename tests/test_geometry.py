import random
from fractions import Fraction
from math import atan2, pi

from geometry import convex_hull, cross, polygon_area2, segments_intersect, sort_by_angle


def pt(k=4):
    return random.randint(-k, k), random.randint(-k, k)


def test_convex_hull():
    for _ in range(500):
        p = [pt() for _ in range(random.randint(1, 10))]
        h = convex_hull(p)
        assert set(h) <= set(p) and len(h) == len(set(h))
        if len(h) >= 3:
            for i in range(len(h)):
                a, b, c = h[i - 2], h[i - 1], h[i]
                assert cross(a, b, c) > 0                      # 反時計回りで、直線の頂点がない
                assert all(cross(b, c, x) >= 0 for x in p)     # 全部の点が左側
            assert polygon_area2(h) == abs(sum(cross(h[0], h[i], h[i + 1]) for i in range(1, len(h) - 1)))
        else:
            assert all(cross(h[0], h[-1], x) == 0 for x in p)
            assert {min(p), max(p)} == set(h)


def test_polygon_area():
    assert polygon_area2([(0, 0), (4, 0), (4, 3), (0, 3)]) == 24
    assert polygon_area2([(0, 0), (4, 0), (1, 1), (0, 4)]) == 8  # へこんだ四角形


def naive_intersect(a, b, c, d):
    """a + s(b-a) = c + t(d-c), 0 <= s, t <= 1 を分数で解く"""
    def on(p, q, x):
        return (cross(p, q, x) == 0 and min(p[0], q[0]) <= x[0] <= max(p[0], q[0])
                and min(p[1], q[1]) <= x[1] <= max(p[1], q[1]))
    if on(a, b, c) or on(a, b, d) or on(c, d, a) or on(c, d, b):
        return True
    ux, uy, vx, vy = b[0] - a[0], b[1] - a[1], d[0] - c[0], d[1] - c[1]
    den = ux * vy - uy * vx
    if den == 0:
        return False
    wx, wy = c[0] - a[0], c[1] - a[1]
    s, t = Fraction(wx * vy - wy * vx, den), Fraction(wx * uy - wy * ux, den)
    return 0 <= s <= 1 and 0 <= t <= 1


def test_segments_intersect():
    for _ in range(20000):
        s = [pt(3) for _ in range(4)]
        assert segments_intersect(*s) == naive_intersect(*s)


def test_sort_by_angle():
    for _ in range(300):
        p = [q for q in (pt() for _ in range(10)) if q != (0, 0)]
        ang = [atan2(y, x) % (2 * pi) for x, y in sort_by_angle(p)]
        assert all(a <= b + 1e-12 for a, b in zip(ang, ang[1:]))
        assert sorted(sort_by_angle(p)) == sorted(p)
