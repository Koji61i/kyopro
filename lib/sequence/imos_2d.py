# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/imos_2d.py
class Imos2D:
    """
    二次元いもす法。長方形への加算を O(1) でため、最後に O(HW) で全マスの値を求める

    im = Imos2D(H, W)
    im.add(x1, y1, x2, y2, v)  # x1 <= 行 < x2, y1 <= 列 < y2 に v を足す
    grid = im.build()          # 足し終わった後の H × W の表
    """

    def __init__(self, H, W):
        self.H, self.W = H, W
        self.d = [[0] * (W + 1) for _ in range(H + 1)]

    def add(self, x1, y1, x2, y2, v=1):
        self.d[x1][y1] += v
        self.d[x1][y2] -= v
        self.d[x2][y1] -= v
        self.d[x2][y2] += v

    def build(self):
        res = []
        above = [0] * self.W
        for i in range(self.H):
            t = 0
            cur = []
            for j in range(self.W):
                t += self.d[i][j]
                cur.append(above[j] + t)
            res.append(cur)
            above = cur
        return res
