"""Mutations, a sharp first-order control, and the tangency identities on the wall."""

from check import *
from math import factorial
from collections import defaultdict

sample = json.loads(Path(__file__).with_name("sample.json").read_text())
for mutation, error in [
    (dict(orders=[1, 14]), "orders"),
    (dict(orders=[2, 1]), "orders"),
    (dict(orders=[1, True]), "positive integer pairs"),
    (dict(power=16), "power"),
    (dict(radius=[1, 3]), "support"),
    (dict(ratio=[1, 0]), "positive integer pairs"),
    (dict(power=True), "power"),
    (dict(orders=[1, 1], ratio=[1, 5000000000]), "threshold 1"),
    (dict(power=8, radius=[1, 100], orders=[1, 1]), "threshold 1"),
]:
    try:
        verify(sample | mutation)
    except ValueError as ex:
        assert str(ex) == error
    else:
        raise AssertionError(mutation)
print("mutation checks passed")
k = 15
R = Q(1, 16)
# Direct first complex moment divided by twice the area of the unit disk.
c = R**4 / (256 * (k + 1) * (k + 2))
m = c * (Q(4, 3) ** 2 - 1)
assert Q(1, 6000000000) < m < Q(1, 5000000000)
assert verify(
    sample | dict(orders=[1, 1], ratio=[int(m.numerator), int(m.denominator)])
)
print("first minimum", m, "attained; equality accepted")


def wall(p):
    h = defaultdict(lambda: Q(0))
    for (a, b), u in p.items():
        h[a - b] += u
    return {k: v for k, v in h.items() if v}


def trace_tests(k, R, N):
    a = [{1: Q(1)}] + list(map(wall, jets(example(k, R), R, N)))
    first = R**4 / (256 * (k + 1) * (k + 2))
    assert a[1] == {2: first, 0: first}

    def residue(n, wrong):
        u = defaultdict(lambda: Q(0))
        for j in range(n + 1):
            for l, x in a[n - j].items():
                for h, y in a[j].items():
                    u[l - h] += x * y * (1 if wrong else (-1) ** j)
        return any(u.values())

    assert not any(residue(n, False) for n in range(1, N + 1))
    assert residue(1, True)
    print("wall trace through", N, "radius", R, "conjugation control rejected")


trace_tests(15, R, 13)
trace_tests(8, Q(1, 4), 6)
