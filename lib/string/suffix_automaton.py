# https://github.com/Koji61i/kyopro/blob/main/lib/string/suffix_automaton.py
class SuffixAutomaton:
    """
    文字列のすべての部分文字列を表すオートマトン。O(N)。状態は 2N 個以下

    sa = SuffixAutomaton(s)       # 文字列でもリストでもよい
    sa.next[v]                    # 状態 v からの行き先 {文字: 状態}。最初の状態は 0
    sa.link[v], sa.len[v]         # 1 つ短い組の状態と、状態 v が表す最長の長さ
    sa.distinct()                 # 部分文字列の種類数 (空でないもの)
    sa.find(t)                    # t を読んだあとの状態 (t が部分文字列でなければ -1)
    cnt = sa.occurrences()        # cnt[sa.find(t)] = t が現れる回数
    sa.longest_common(t)          # s と t に共通する最長の部分文字列 (長さ, t での始まり)

    状態 v が表すのは、長さが len[link[v]] + 1 以上 len[v] 以下の len[v] - len[link[v]] 種類
    """

    def __init__(self, s):
        self.next = nxt = [{}]
        self.link = link = [-1]
        self.len = length = [0]
        self.prefix = []  # s[:i + 1] に対応する状態
        last = 0
        for c in s:
            v = len(nxt)
            nxt.append({})
            length.append(length[last] + 1)
            link.append(0)
            p = last
            while p >= 0 and c not in nxt[p]:
                nxt[p][c] = v
                p = link[p]
            if p >= 0:
                q = nxt[p][c]
                if length[p] + 1 == length[q]:
                    link[v] = q
                else:
                    r = len(nxt)
                    nxt.append(dict(nxt[q]))
                    length.append(length[p] + 1)
                    link.append(link[q])
                    while p >= 0 and nxt[p].get(c) == q:
                        nxt[p][c] = r
                        p = link[p]
                    link[q] = link[v] = r
            last = v
            self.prefix.append(v)

    def distinct(self):
        return sum(self.len[v] - self.len[self.link[v]] for v in range(1, len(self.len)))

    def find(self, t):
        v = 0
        for c in t:
            v = self.next[v].get(c, -1)
            if v < 0:
                return -1
        return v

    def occurrences(self):
        cnt = [0] * len(self.len)
        for v in self.prefix:
            cnt[v] = 1
        for v in sorted(range(1, len(cnt)), key=lambda v: -self.len[v]):
            cnt[self.link[v]] += cnt[v]
        return cnt

    def longest_common(self, t):
        v = k = 0
        best = pos = 0
        for i, c in enumerate(t):
            while v and c not in self.next[v]:
                v = self.link[v]
                k = self.len[v]
            if c in self.next[v]:
                v = self.next[v][c]
                k += 1
            if k > best:
                best = k
                pos = i - k + 1
        return best, pos
