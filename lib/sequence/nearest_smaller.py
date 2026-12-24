# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/nearest_smaller.py
def nearest_smaller(a):
    """
    左右それぞれで、a[i] より小さい一番近い要素の位置を求める。O(N)

    返り値 (left, right): なければ left は -1、right は len(a)
    left[i] < j < right[i] の範囲では a[j] >= a[i]
    「より大きい」を探すときは、[-x for x in a] を渡す
    """
    n = len(a)
    left = [-1] * n
    right = [n] * n
    stack = []
    for i in range(n):
        while stack and a[stack[-1]] > a[i]:
            right[stack.pop()] = i
        if stack:
            j = stack[-1]
            left[i] = left[j] if a[j] == a[i] else j
        stack.append(i)
    return left, right


def largest_rectangle(h):
    """ヒストグラムに入る最大の長方形の面積。O(N)"""
    left, right = nearest_smaller(h)
    return max(((r - l - 1) * x for l, r, x in zip(left, right, h)), default=0)
