# https://github.com/Koji61i/kyopro/blob/main/lib/math/matrix.py
def mat_mul(A, B, mod=998244353):
    """行列の積 A × B。O(N^3)"""
    res = []
    for row in A:
        r = [0] * len(B[0])
        for a, b_row in zip(row, B):
            if a:
                for j, b in enumerate(b_row):
                    r[j] = (r[j] + a * b) % mod
        res.append(r)
    return res


def mat_pow(A, k, mod=998244353):
    """正方行列 A の k 乗 (k >= 0)。O(N^3 log k)"""
    n = len(A)
    res = [[int(i == j) % mod for j in range(n)] for i in range(n)]
    while k:
        if k & 1:
            res = mat_mul(res, A, mod)
        A = mat_mul(A, A, mod)
        k >>= 1
    return res


def mat_vec(A, x, mod=998244353):
    """行列とベクトルの積 A × x。O(N^2)"""
    return [sum(a * b for a, b in zip(row, x)) % mod for row in A]
