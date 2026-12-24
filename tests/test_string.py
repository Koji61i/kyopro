import random

from manacher import is_palindrome, manacher
from rolling_hash import RollingHash
from trie import Trie


def rand_str(max_n=9, chars='ab'):
    return ''.join(random.choices(chars, k=random.randint(0, max_n)))


def test_rolling_hash():
    for _ in range(300):
        s, t = rand_str(), rand_str()
        hs, ht = RollingHash(s), RollingHash(t)
        for i in range(len(s) + 1):
            for j in range(len(t) + 1):
                k = 0
                while i + k < len(s) and j + k < len(t) and s[i + k] == t[j + k]:
                    k += 1
                assert RollingHash.lcp(hs, i, ht, j) == k
                for a in range(i, len(s) + 1):
                    for b in range(j, len(t) + 1):
                        assert (hs.get(i, a) == ht.get(j, b)) == (s[i:a] == t[j:b])
    h = RollingHash([0, 0, 1, 0, 0])
    assert h.get(0, 2) == h.get(3, 5) != h.get(0, 1)


def test_manacher():
    for _ in range(500):
        s = rand_str(10)
        odd, even = manacher(s)
        n = len(s)
        for i in range(n):
            assert odd[i] == max(k for k in range(1, n + 1) if i - k + 1 >= 0 and i + k <= n
                                 and s[i - k + 1:i + k] == s[i - k + 1:i + k][::-1])
            assert even[i] == max(k for k in range(n + 1) if i - k >= 0 and i + k <= n
                                  and s[i - k:i + k] == s[i - k:i + k][::-1])
        for l in range(n + 1):
            for r in range(l, n + 1):
                assert is_palindrome(odd, even, l, r) == (s[l:r] == s[l:r][::-1])


def test_trie():
    for _ in range(300):
        words = [rand_str(5) for _ in range(random.randint(0, 8))]
        t = Trie()
        for w in words:
            v = t.add(w)
            assert ([0] + t.walk(w))[-1] == v
        for _ in range(20):
            s = rand_str(6)
            assert t.count(s) == words.count(s)
            assert t.count_prefix(s) == sum(w.startswith(s) for w in words)
