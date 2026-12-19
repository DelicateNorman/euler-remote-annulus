"""Exterior area and Cauchy-invariant tests at rational formal and physical labels."""

from check import Q, example, jets


def block(series, z, w, sign):
    # Four derivatives (Z_z,Z_w,W_z,W_w) in formal s time.
    rows = []
    for k, p in enumerate(series):
        a, b, c, d = Q(0), Q(0), Q(0), Q(0)
        for (i, j), v in p.items():
            x = v * z**i * w**j
            y = sign**k * v * w**i * z**j
            a += i * x / z
            b += j * x / w
            c += j * y / z
            d += i * y / w
        rows.append((a, b, c, d))

    def wedge(a, b, c, d):
        return a * d - b * c

    area = []
    pull = []
    for k in range(1, len(rows)):
        det = Q(0)
        W = Q(0)
        for i in range(k + 1):
            j = k - i
            a, b, c, d = rows[i]
            A, B, C, D = rows[j]
            det += wedge(a, b, C, D)
            W += j * (wedge(A, B, c, d) + wedge(C, D, a, b))
        area.append(det)
        pull.append(W)
    return not any(area) and not any(pull)


R = Q(1, 16)
a = [{(1, 0): Q(1)}] + list(jets(example(15, R), R, 13))
for z, w in [(Q(1, 2), Q(1, 2)), (Q(2, 3), Q(3, 4)), (Q(-3, 4), Q(-3, 4))]:
    assert block(a, z, w, -1)
    assert not block(a, z, w, 1)
b = a[:]
b[7] = a[7] | {(1, 0): Q(1, 10**99)}
assert not block(b, Q(1, 2), Q(1, 2), -1)
print(
    "area and pulled-back curl through 13 at three points; wrong signs and degree-seven alteration detected"
)
