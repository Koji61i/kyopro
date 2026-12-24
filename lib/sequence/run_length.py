# https://github.com/Koji61i/kyopro/blob/main/lib/sequence/run_length.py
def run_length(s):
    """
    ランレングス圧縮。文字列でもリストでもよい。O(N)

    run_length("aabccc") = [("a", 2), ("b", 1), ("c", 3)]
    """
    res = []
    for x in s:
        if res and res[-1][0] == x:
            res[-1][1] += 1
        else:
            res.append([x, 1])
    return [(x, c) for x, c in res]
