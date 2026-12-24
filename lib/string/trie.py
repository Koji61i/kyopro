# https://github.com/Koji61i/kyopro/blob/main/lib/string/trie.py
class Trie:
    """
    文字列の集合を、先頭の文字から枝分かれする木で管理する。各操作 O(文字列の長さ)

    t = Trie()
    t.add(s)           # s を追加 (追加したノードの番号を返す)
    t.count(s)         # s が何個入っているか
    t.count_prefix(s)  # s から始まる文字列が何個入っているか
    t.walk(s)          # s を 1 文字ずつたどったノード番号のリスト (途切れたらそこまで)
    t.end[v]           # ノード v で終わる文字列の個数
    t.sub[v]           # ノード v を通る文字列の個数
    """

    def __init__(self):
        self.child = [{}]  # child[v][文字] = 次のノード。根は 0
        self.end = [0]
        self.sub = [0]

    def add(self, s):
        v = 0
        self.sub[0] += 1
        for c in s:
            u = self.child[v].get(c)
            if u is None:
                u = len(self.child)
                self.child[v][c] = u
                self.child.append({})
                self.end.append(0)
                self.sub.append(0)
            v = u
            self.sub[v] += 1
        self.end[v] += 1
        return v

    def walk(self, s):
        v = 0
        res = []
        for c in s:
            v = self.child[v].get(c)
            if v is None:
                break
            res.append(v)
        return res

    def _find(self, s):
        path = self.walk(s)
        if len(path) < len(s):
            return None
        return path[-1] if path else 0

    def count(self, s):
        v = self._find(s)
        return 0 if v is None else self.end[v]

    def count_prefix(self, s):
        v = self._find(s)
        return 0 if v is None else self.sub[v]
