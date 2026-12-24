# https://github.com/Koji61i/kyopro/blob/main/lib/graph/grid_bfs.py
from collections import deque

DIR4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]
DIR8 = DIR4 + [(1, 1), (1, -1), (-1, -1), (-1, 1)]


def grid_bfs(grid, starts, wall='#', dirs=DIR4):
    """
    グリッドの最短距離 (多始点可)。O(HW)

    grid[i][j] == wall のマスは通れない。starts = [(行, 列), ...]
    返り値 dist[i][j]: 届かないマスは -1
    """
    H, W = len(grid), len(grid[0])
    dist = [[-1] * W for _ in range(H)]
    for i, j in starts:
        dist[i][j] = 0
    que = deque(starts)
    while que:
        i, j = que.popleft()
        for di, dj in dirs:
            ni, nj = i + di, j + dj
            if 0 <= ni < H and 0 <= nj < W and grid[ni][nj] != wall and dist[ni][nj] == -1:
                dist[ni][nj] = dist[i][j] + 1
                que.append((ni, nj))
    return dist


def find_cells(grid, c):
    """文字 c があるマスの (行, 列) のリスト"""
    return [(i, j) for i, row in enumerate(grid) for j, x in enumerate(row) if x == c]
