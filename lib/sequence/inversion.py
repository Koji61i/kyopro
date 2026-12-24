# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/inversion.py
def inversion(a):
    """
    転倒数。i < j かつ a[i] > a[j] となる組の数。O(N log N)

    隣どうしの交換だけで昇順に並べるときの、最小の交換回数と同じ
    """
    index = {x: i + 1 for i, x in enumerate(sorted(set(a)))}
    n = len(index)
    bit = [0] * (n + 1)
    res = 0
    for cnt, x in enumerate(a):
        i = k = index[x]
        res += cnt  # これまでに出た数から、x 以下の個数を引く
        while i > 0:
            res -= bit[i]
            i -= i & -i
        while k <= n:
            bit[k] += 1
            k += k & -k
    return res
