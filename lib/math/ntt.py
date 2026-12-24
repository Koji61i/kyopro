# https://github.com/Koji61i/kyopro/blob/main/lib/math/ntt.py
_ROOTS = {}


def _roots(mod):
    """NTT で使う 1 の累乗根 (段ごとに掛けていく値) を用意する"""
    if mod not in _ROOTS:
        s = ((mod - 1) & (1 - mod)).bit_length() - 1
        g = 2
        while pow(g, (mod - 1) // 2, mod) == 1:
            g += 1
        w = pow(g, (mod - 1) >> s, mod)  # 位数 2^s
        root = [pow(w, 1 << (s - i), mod) for i in range(s + 1)]
        iroot = [pow(r, -1, mod) for r in root]
        rate = []
        irate = []
        p = q = 1
        for i in range(s - 1):
            rate.append(root[i + 2] * p % mod)
            irate.append(iroot[i + 2] * q % mod)
            p = p * iroot[i + 2] % mod
            q = q * root[i + 2] % mod
        _ROOTS[mod] = rate + [0], irate + [0]
    return _ROOTS[mod]


def ntt(a, mod=998244353):
    """長さ 2^k のリスト a をその場で変換する (結果の並びは特殊。intt とセットで使う)"""
    rate = _roots(mod)[0]
    n = len(a)
    w = n >> 1
    while w:
        r = 1
        for b, i in enumerate(range(0, n, 2 * w), 1):
            for j in range(i, i + w):
                x = a[j]
                y = a[j + w] * r % mod
                z = x + y
                a[j] = z - mod if z >= mod else z
                z = x - y
                a[j + w] = z + mod if z < 0 else z
            r = r * rate[(b & -b).bit_length() - 1] % mod
        w >>= 1


def intt(a, mod=998244353):
    """ntt の逆変換 (その場で変更)"""
    irate = _roots(mod)[1]
    n = len(a)
    w = 1
    while w < n:
        r = 1
        for b, i in enumerate(range(0, n, 2 * w), 1):
            for j in range(i, i + w):
                x = a[j]
                y = a[j + w]
                z = x + y
                a[j] = z - mod if z >= mod else z
                a[j + w] = (x - y) * r % mod
            r = r * irate[(b & -b).bit_length() - 1] % mod
        w <<= 1
    k = pow(n, -1, mod)
    for i in range(n):
        a[i] = a[i] * k % mod


def convolution(mod, a, b):
    """
    畳み込み c[k] = Σ a[i] b[k - i]。O(N log N)
    ACL (Python 版) の convolution と使い方は同じで、PyPy ではずっと速い

    mod - 1 が 2^k (答えの長さ以上) で割り切れる素数であること (998244353 なら長さ 2^23 まで)
    """
    n, m = len(a), len(b)
    if not n or not m:
        return []
    if min(n, m) <= 32:
        if n < m:
            a, b, n, m = b, a, m, n
        res = [0] * (n + m - 1)
        for j, y in enumerate(b):
            if y:
                for i, x in enumerate(a, j):
                    res[i] = (res[i] + x * y) % mod
        return res
    size = 1 << (n + m - 2).bit_length()
    fa = [x % mod for x in a] + [0] * (size - n)
    ntt(fa, mod)
    if a is b:
        fb = fa
    else:
        fb = [x % mod for x in b] + [0] * (size - m)
        ntt(fb, mod)
    fa = [x * y % mod for x, y in zip(fa, fb)]
    intt(fa, mod)
    return fa[:n + m - 1]
