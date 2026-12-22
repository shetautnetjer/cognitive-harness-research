"""Finite examples for the Aya mathematics index. Run with Python 3."""
from itertools import product


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def broadcast_bits(triples):
    count = len(set(triples))
    if not count:
        raise ValueError("at least one state is required")
    return (count - 1).bit_length()


def main():
    states = list(product((0, 1), repeat=3))
    check(broadcast_bits([(0, 0, 0)]), 0)
    check(broadcast_bits([(a, a, a) for a, _, _ in states]), 1)
    check(broadcast_bits(states[:3]), 2)
    check(broadcast_bits(states), 3)
    print("MATH-01: 4 broadcast examples passed")

    bins = set(product(range(65), repeat=2))
    bins.update((p, 32767 - p) for p in (0, 1, 16383, 16384, 32766, 32767))
    for p, n in sorted(bins):
        for h in (0, 1):
            signed = (2 * h - 1) * (p - n)
            check(p + n - signed, 2 * (n if h else p))
    print(f"LANG-01: {2 * len(bins)} integer cases passed")

    for reads, expected in ((3, 84), (6, 78)):
        check(5 * 18 - 2 * reads, expected)
    print("CRYSTAL-05: both score examples passed")


if __name__ == "__main__":
    main()
