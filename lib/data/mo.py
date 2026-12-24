# https://github.com/Koji61i/kyopro/blob/main/lib/data/mo.py
def mo(n, queries, add, remove, get):
    """
    Mo's algorithm。区間を 1 つずつ伸び縮みさせて、すべてのクエリに答える。
    add / remove の呼び出し O(N√Q) 回

    queries = [(l, r), ...]  (l 以上 r 未満)
    add(i)    : 添字 i の要素を区間に加える
    remove(i) : 添字 i の要素を区間から除く
    get()     : 今の区間の答え
    返り値: クエリの順に並んだ答え
    """
    q = len(queries)
    if q == 0:
        return []
    width = max(1, int(n / q ** 0.5))

    def key(i):
        l, r = queries[i]
        b = l // width
        return b, -r if b & 1 else r

    ans = [None] * q
    l = r = 0
    for i in sorted(range(q), key=key):
        ql, qr = queries[i]
        while l > ql:
            l -= 1
            add(l)
        while r < qr:
            add(r)
            r += 1
        while l < ql:
            remove(l)
            l += 1
        while r > qr:
            r -= 1
            remove(r)
        ans[i] = get()
    return ans
