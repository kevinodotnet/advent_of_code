import math
from collections import defaultdict

TEST_INPUT = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def d01(input, desc = True):
    numbers = [int(x) for x in input.strip().splitlines()]
    counts = defaultdict(int)
    for i, n in enumerate(numbers):
        counts[n] += 1

    ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    if desc:
        selected = ranked[:3]
    else:
        selected = ranked[-3:]
    product = math.prod(n for n, _ in selected)
    # breakpoint()
    print(f"product: {product}")
    return product

def d01p1(input = TEST_INPUT):
    return d01(input, True)

def d01p2(input = TEST_INPUT):
    return d01(input, False)

# assert d01p1() == 186276, d01p1()
# assert d01p1(open("d01.txt").read()) == 289762200, d01p1(open("d01.txt").read())
# assert d01p2() == 193050, d01p2()
assert d01p2(open("d01.txt").read()) == 67156852, d01p2(open("d01.txt").read())
