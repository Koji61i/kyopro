from meguru_bisect import meguru_bisect


def test_all_boundaries():
    for lo in range(-8, 8):
        for hi in range(lo + 1, 9):
            for border in range(lo + 1, hi + 1):
                def check(x):
                    assert lo < x < hi  # 両端は呼ばれない
                    return x >= border

                # border 以上が ok / border 未満が ok
                assert meguru_bisect(lo, hi, check) == border
                assert meguru_bisect(hi, lo, lambda x: not check(x)) == border - 1


def test_docstring_examples():
    assert meguru_bisect(-1, 10 ** 9, lambda x: x * x >= 50) == 8
    assert meguru_bisect(10 ** 9, 0, lambda x: x * x <= 50) == 7
