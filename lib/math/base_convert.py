# https://github.com/Koji61i/kyopro/blob/main/lib/math/base_convert.py
def to_base(n, b):
    """n (>= 0) を b 進法にして、上の桁から並べたリストで返す。to_base(6, 2) = [1, 1, 0]"""
    if n == 0:
        return [0]
    res = []
    while n:
        n, r = divmod(n, b)
        res.append(r)
    return res[::-1]


def from_base(digits, b):
    """上の桁から並んだ b 進法の数を整数に戻す。from_base([1, 1, 0], 2) = 6"""
    n = 0
    for d in digits:
        n = n * b + d
    return n
