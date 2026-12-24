# https://github.com/Koji61i/kyopro/blob/main/lib/math/floor_ranges.py
def floor_ranges(n):
    """
    n // i の値が同じになる i の範囲をまとめる。O(√n)

    返り値 [(l, r, q), ...]: l <= i <= r のとき n // i == q (r も含む)
    """
    res = []
    l = 1
    while l <= n:
        q = n // l
        r = n // q
        res.append((l, r, q))
        l = r + 1
    return res
