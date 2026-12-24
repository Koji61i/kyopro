# https://github.com/Koji61i/kyopro/blob/main/lib/math/linear_recurrence.py
from atcoder.convolution import convolution  # 10 倍速くするなら、この行を消して ntt.py を貼る


def bostan_mori(p, q, n, mod=998244353):
    """[x^n] P(x) / Q(x)。q[0] != 0。次数を K として O(K log K log N)"""
    if not p:
        return 0
    while n:
        r = [x if i % 2 == 0 else -x % mod for i, x in enumerate(q)]
        p = convolution(mod, p, r)[n & 1::2]
        q = convolution(mod, q, r)[::2]
        n >>= 1
        if not p:
            return 0
        p = p[:n + 1]
        q = q[:n + 1]
    return p[0] * pow(q[0], -1, mod) % mod


def recurrence_kth(c, a, n, mod=998244353):
    """
    a[i] = c[0] a[i-1] + c[1] a[i-2] + ... + c[K-1] a[i-K] で決まる数列の n 番目 (0-indexed)
    a = 最初の K 項。O(K log K log N)
    """
    k = len(c)
    if n < len(a):
        return a[n] % mod
    q = [1] + [-x % mod for x in c]
    p = convolution(mod, [x % mod for x in a[:k]], q)[:k]
    return bostan_mori(p, q, n, mod)


def berlekamp_massey(a, mod=998244353):
    """数列 a が満たす最短の漸化式の係数 c (recurrence_kth の c と同じ形)。O(N^2)"""
    c = [1]
    b = [1]
    size = 0   # 今の漸化式の長さ
    last = 1   # b がうまくいかなかったときのずれ
    shift = 1
    for i in range(len(a)):
        d = 0
        for j in range(min(len(c), i + 1)):
            d += c[j] * a[i - j]
        d %= mod
        if d == 0:
            shift += 1
            continue
        k = d * pow(last, -1, mod) % mod
        old = c
        c = c + [0] * (len(b) + shift - len(c))
        for j, x in enumerate(b, shift):
            c[j] = (c[j] - k * x) % mod
        if 2 * size <= i:
            size = i + 1 - size
            b, last, shift = old, d, 1
        else:
            shift += 1
    c += [0] * (size + 1 - len(c))
    return [-x % mod for x in c[1:size + 1]]


def guess_kth(a, n, mod=998244353):
    """
    数列の最初の方 a から漸化式を推測して、n 番目 (0-indexed) を答える
    漸化式の長さ K の 2 倍以上の項を渡すこと (小さい場合を愚直に計算して作る)
    """
    if n < len(a):
        return a[n] % mod
    c = berlekamp_massey(a, mod)
    return recurrence_kth(c, a[:len(c)], n, mod) if c else 0
