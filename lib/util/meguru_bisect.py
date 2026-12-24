# https://github.com/Koji61i/kyopro/blob/main/lib/util/meguru_bisect.py
def meguru_bisect(ng, ok, is_ok):
    """
    is_ok(ok) = True, is_ok(ng) = False として、境界の ok 側の整数を返す。

    ng と ok の大小はどちらでもよい。両端の is_ok は呼ばれないので、
    答えの候補の 1 つ外側を渡してよい。判定回数 O(log |ok - ng|)

    最小値を探す: meguru_bisect(-1, 10**9, lambda x: x * x >= 50)  # 8
    最大値を探す: meguru_bisect(10**9, 0, lambda x: x * x <= 50)   # 7
    """
    while abs(ok - ng) > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    return ok
