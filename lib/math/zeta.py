# https://github.com/Koji61i/kyopro/blob/main/lib/math/zeta.py
def subset_sum(f):
    """
    g[S] = (S の部分集合 T すべての f[T] の和)。O(N 2^N)
    f の長さは 2^N。f は変更せず、新しいリストを返す
    """
    g = f[:]
    bit = 1
    while bit < len(g):
        for s in range(len(g)):
            if s & bit:
                g[s] += g[s ^ bit]
        bit <<= 1
    return g


def subset_sum_inv(g):
    """subset_sum の逆変換"""
    f = g[:]
    bit = 1
    while bit < len(f):
        for s in range(len(f)):
            if s & bit:
                f[s] -= f[s ^ bit]
        bit <<= 1
    return f


def superset_sum(f):
    """g[S] = (S を含む集合 T すべての f[T] の和)。O(N 2^N)"""
    g = f[:]
    bit = 1
    while bit < len(g):
        for s in range(len(g)):
            if not s & bit:
                g[s] += g[s | bit]
        bit <<= 1
    return g


def superset_sum_inv(g):
    """superset_sum の逆変換"""
    f = g[:]
    bit = 1
    while bit < len(f):
        for s in range(len(f)):
            if not s & bit:
                f[s] -= f[s | bit]
        bit <<= 1
    return f
