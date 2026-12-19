"""Cartesian angular moments in a moving frame. Tests (10) and (11)."""

from flint import fmpq_mpoly_ctx, fmpq as Q
from math import factorial as fact, comb
import sympy as S
from functools import lru_cache

ring = fmpq_mpoly_ctx.get(["x", "y"])
x, y = ring.gens()
O = 0 * x
t = S.Symbol("t")
I = S.I


@lru_cache(None)
def mean(i, j):
    if i % 2 or j % 2:
        return Q(0)
    a, b = i // 2, j // 2
    return Q(fact(i) * fact(j), 4 ** (a + b) * fact(a) * fact(b) * fact(a + b))


def projected(f, k):
    ans = [Q(0), Q(0)]
    for (i, j), c in f.to_dict().items():
        for l in range(k + 1):
            ans[l % 2] += (-1) ** (l // 2) * comb(k, l) * c * mean(i + k - l, j + l)
    return [S.Rational(int(v.numerator), int(v.denominator)) for v in ans]


def test(a, b, z, N):
    M = S.Matrix([[1 + a * b, a], [b, 1]])
    D = (M.diff(t) * M.adjugate()).applyfunc(S.expand)
    assert S.expand(M.det()) == 1
    beta = I * (a + b).diff(t).subs(t, 0) / 2
    e = []
    for j in range(N):
        A = M.applyfunc(lambda u: int(S.expand(u).coeff(t, j)))
        e.append([int(A[i, 0]) * x + int(A[i, 1]) * y for i in range(2)])
    den = [
        sum(e[j][i] * e[k - j][i] for j in range(k + 1) for i in range(2))
        for k in range(N)
    ]
    h = []
    W = [[O, O]]
    for k in range(N):
        # 2 pi times the direct planar velocity: J Me / |Me|^2.
        B = [-e[k][1], e[k][0]]
        for j in range(1, k + 1):
            for i in range(2):
                B[i] -= den[j] * h[k - j][i]
        h.append(B)
        W.append(
            [
                (
                    B[i]
                    + sum(
                        int(D[i, l].coeff(t, j)) * W[k - j][l]
                        for j in range(k)
                        for l in range(2)
                    )
                )
                / (k + 1)
                for i in range(2)
            ]
        )
    for n in range(2, N + 1):
        # Complex product (Me)^+ W^+ at order n-1, scaled by 2 pi.
        A = sum(
            e[j][0] * W[n - 1 - j][0] - e[j][1] * W[n - 1 - j][1] for j in range(n - 1)
        )
        B = sum(
            e[j][0] * W[n - 1 - j][1] + e[j][1] * W[n - 1 - j][0] for j in range(n - 1)
        )
        for k in [2 * n - 2, 2 * n]:
            for j, (u, v) in enumerate(zip(projected(A, k), projected(B, k))):
                actual = -I * ((u + I * v) / z**3 + z * (u - I * v)) / n
                H = (-beta) ** (n - 2)
                expected = (
                    (S.conjugate(H) * I**j / z**3 - z * H * (-I) ** j)
                    / (2 * n * (n - 1))
                    if k == 2 * n - 2
                    else 0
                )
                assert S.expand_complex(actual - expected).simplify() == 0
                if k == 2 * n - 2 and n == 3 and j == 0 and z != 1:
                    assert S.expand_complex(actual + expected).simplify() != 0
    print("moments through", N, "observer", z, "beta", beta)


test(2 * t - t**2, t + t**3, S.Rational(3, 5), 12)
test(t + 3 * t**2, 3 * t - t**3, S.Rational(3, 8) + I / 2, 10)
test(t**2, -(t**3), S.Integer(1), 8)
