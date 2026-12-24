# https://github.com/Koji61i/kyopro/blob/main/lib/util/rotate.py
# 二次元リスト (文字列のリストでもよい) の回転・反転。返り値はリストのリスト


def rotate_right(g):
    """時計回りに 90 度回転"""
    return [list(row) for row in zip(*g[::-1])]


def rotate_left(g):
    """反時計回りに 90 度回転"""
    return [list(row) for row in zip(*g)][::-1]


def transpose(g):
    """行と列を入れ替える"""
    return [list(row) for row in zip(*g)]
