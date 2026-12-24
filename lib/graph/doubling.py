# https://github.com/Koji61i/kyopro/blob/main/lib/graph/doubling.py
class Doubling:
    """
    「v から to[v] へ進む」を k 回くり返した結果。構築 O(N log K)、各クエリ O(log k)

    to[v] = v の行き先、max_k = 進む回数の最大値
    cost[v] を渡すと、v から進むときのコストの合計も求められる

    d = Doubling(to, 10**18)
    d.jump(v, k)  # k 回進んだ先

    d = Doubling(to, 10**18, cost)
    d.jump_cost(v, k)  # (k 回進んだ先, コストの合計)
    """

    def __init__(self, to, max_k, cost=None):
        self.to = [list(to)]
        self.cost = None if cost is None else [list(cost)]
        for _ in range(max_k.bit_length() - 1):
            t = self.to[-1]
            if cost is not None:
                c = self.cost[-1]
                self.cost.append([c[v] + c[t[v]] for v in range(len(t))])
            self.to.append([t[x] for x in t])

    def jump(self, v, k):
        i = 0
        while k:
            if k & 1:
                v = self.to[i][v]
            k >>= 1
            i += 1
        return v

    def jump_cost(self, v, k):
        total = 0
        i = 0
        while k:
            if k & 1:
                total += self.cost[i][v]
                v = self.to[i][v]
            k >>= 1
            i += 1
        return v, total
