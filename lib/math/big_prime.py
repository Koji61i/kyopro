# https://github.com/Koji61i/kyopro/blob/main/lib/math/big_prime.py
from math import gcd


def is_prime(n):
    """n < 2^64 の素数判定 (ミラー・ラビン法、必ず正しい)。O(log n)"""
    if n < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in bases:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def find_factor(n):
    """合成数 n の、1 と n 以外の約数を 1 つ返す (ポラード・ロー法)"""
    if n % 2 == 0:
        return 2
    c = 0
    while True:
        c += 1
        x = y = 2
        g = 1
        while g == 1:
            # 差の積をためて、gcd を 128 回に 1 回だけ計算する
            sx, sy, q = x, y, 1
            for _ in range(128):
                x = (x * x + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
        if g == n:  # 行きすぎたので、ためる前に戻って 1 回ずつ調べる
            x, y, g = sx, sy, 1
            while g == 1:
                x = (x * x + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                g = gcd(abs(x - y), n)
        if g != n:
            return g


def factorize(n):
    """1 <= n < 2^64 の素因数分解を (素因数, 指数) の昇順で返す。およそ O(n^(1/4))"""
    count = {}
    stack = [n]
    while stack:
        x = stack.pop()
        if x == 1:
            continue
        if is_prime(x):
            count[x] = count.get(x, 0) + 1
        else:
            d = find_factor(x)
            stack += [d, x // d]
    return sorted(count.items())
