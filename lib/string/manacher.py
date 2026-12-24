# https://github.com/Koji61i/kyopro/blob/main/lib/string/manacher.py
def manacher(s):
    """
    すべての中心について、最長の回文を求める。O(N)

    返り値 (odd, even)
      odd[i]  : i を中心とする奇数長の最長回文は s[i-odd[i]+1 : i+odd[i]]    (長さ 2*odd[i]-1)
      even[i] : i-1 と i の間を中心とする偶数長の最長回文は s[i-even[i] : i+even[i]] (長さ 2*even[i])
    """
    n = len(s)
    t = [None] * (2 * n + 1)  # 文字の間に区切りを入れて、奇数長だけにする
    t[1::2] = s
    m = len(t)
    rad = [0] * m
    i = j = 0
    while i < m:
        while i - j >= 0 and i + j < m and t[i - j] == t[i + j]:
            j += 1
        rad[i] = j
        k = 1
        while i - k >= 0 and k + rad[i - k] < j:
            rad[i + k] = rad[i - k]
            k += 1
        i += k
        j -= k
    odd = [rad[2 * i + 1] // 2 for i in range(n)]
    even = [(rad[2 * i] - 1) // 2 for i in range(n)]
    return odd, even


def is_palindrome(odd, even, l, r):
    """s[l:r] が回文か。O(1)"""
    if l >= r:
        return True
    c = (l + r) // 2
    if (r - l) % 2:
        return odd[c] >= (r - l + 1) // 2
    return even[c] >= (r - l) // 2
