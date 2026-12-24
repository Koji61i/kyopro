# https://github.com/Koji61i/kyopro/blob/main/lib/math/xor_basis.py
class XorBasis:
    """
    いくつかの数を選んで XOR した値の集合を管理する (XOR 基底)。各操作 O(bit 数)

    b = XorBasis()
    b.add(x)       # x を追加する。それまでの数で作れる値だったら False
    b.contains(x)  # x を作れるか (何も選ばない 0 は常に作れる)
    b.max(x)       # x と作れる値の XOR の最大値
    len(b)         # 基底の個数。作れる値は 2 ** len(b) 通り
    """

    def __init__(self):
        self.basis = {}  # 最上位 bit → 値

    def _reduce(self, x):
        while x:
            b = self.basis.get(x.bit_length())
            if b is None:
                break
            x ^= b
        return x

    def add(self, x):
        x = self._reduce(x)
        if x == 0:
            return False
        self.basis[x.bit_length()] = x
        return True

    def contains(self, x):
        return self._reduce(x) == 0

    def max(self, x=0):
        for k in sorted(self.basis, reverse=True):
            x = max(x, x ^ self.basis[k])
        return x

    def __len__(self):
        return len(self.basis)
