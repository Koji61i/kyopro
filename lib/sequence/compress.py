# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/compress.py
def compress(a):
    """
    座標圧縮。大小関係を保ったまま 0, 1, 2, ... に置き換える。O(N log N)

    返り値 (b, vals): b[i] = 圧縮後の番号、vals[b[i]] = 元の値
    """
    vals = sorted(set(a))
    index = {x: i for i, x in enumerate(vals)}
    return [index[x] for x in a], vals
