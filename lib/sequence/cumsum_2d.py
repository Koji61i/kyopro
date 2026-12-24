# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/cumsum_2d.py
class CumSum2D:
    """
    二次元累積和。構築 O(HW)、長方形の和 O(1)

    s = CumSum2D(grid)
    s.sum(x1, y1, x2, y2)  # x1 <= 行 < x2, y1 <= 列 < y2 の和
    """

    def __init__(self, grid):
        W = len(grid[0])
        self.s = [[0] * (W + 1)]
        for row in grid:
            above = self.s[-1]
            cur = [0] * (W + 1)
            t = 0
            for j, x in enumerate(row):
                t += x
                cur[j + 1] = above[j + 1] + t
            self.s.append(cur)

    def sum(self, x1, y1, x2, y2):
        s = self.s
        return s[x2][y2] - s[x1][y2] - s[x2][y1] + s[x1][y1]
