"""Sufficient checker for a finite range in the remote annulus question."""

import json, sys
from pathlib import Path
from flint import fmpq as Q, fmpq_mpoly_ctx

ring = fmpq_mpoly_ctx.get(["z", "w"])
z, w = ring.gens()
zero = 0 * z


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def add(a, key, c):
    a[key] = a.get(key, 0) + c
    if not a[key]:
        a.pop(key)


def velocity(f, R):
    q = R * R
    g = {}
    h = {}
    mass = Q(0)
    for (a, b), c in f.to_dict().items():
        A = c / (4 * (a + 1) * (b + 1))
        add(g, (a + 1, b + 1), A)
        m, n = max(a, b), min(a, b)
        k = m - n
        if k == 0:
            mass += c * q ** (a + 1) / (a + 1)
            continue
        C = -c * q ** (m + 1) / (4 * k * (m + 1))
        l = (k, 0) if a > b else (0, k)
        add(g, l, C * (q ** (-k) - 1) - A * q ** (n + 1))
        add(h, (-l[1], -l[0]), C)
        add(h, l, -C)
    need(not mass, "circulation")
    p = ring.from_dict(g)
    need(4 * p.derivative(0).derivative(1) == f, "Poisson")
    u, v = {}, {}
    for (i, j), t in h.items():
        if j:
            add(u, (i, j - 1), 2 * j * t)
        if i:
            add(v, (i - 1, j), -2 * i * t)
    return (2 * p.derivative(1), -2 * p.derivative(0)), (u, v)


def transport(f, R, N):
    omega = [f]
    vel = []
    for k in range(N):
        inner, outer = velocity(omega[k], R)
        yield outer
        vel.append(inner)
        if k < N - 1:
            h = -sum(
                u * omega[k - j].derivative(0) + v * omega[k - j].derivative(1)
                for j, (u, v) in enumerate(vel)
            ) / (k + 1)
            omega.append(h)


def jets(f, R, N):
    vel = list(transport(f, R, N))
    prev = [{(1, 0): Q(1)}] + [{} for _ in range(N)]
    for k in range(1, N + 1):
        nxt = []
        for j in range(N - k + 1):
            out = {key: (j + 1) * a for key, a in prev[j + 1].items()}
            for m in range(j + 1):
                for (i, l), c in prev[j - m].items():
                    for p, r in enumerate([i, l]):
                        if r:
                            for (a, b), d in vel[m][p].items():
                                add(
                                    out, (i + a - (p == 0), l + b - (p == 1)), c * r * d
                                )
            nxt.append({key: c / k for key, c in out.items() if c})
        prev = nxt
        yield prev[0]


def example(k, R):
    return (z + w) / 128 * (1 - z * w / (R * R)) ** k


def floor(p):
    a, b = Q(1, 2), Q(3, 4)
    if not p:
        return Q(0)
    i, j = max(p, key=lambda ij: abs(p[ij]) * a ** sum(ij))
    ratio = (
        sum(
            abs(c / p[i, j]) * max(a ** (l + k - i - j), b ** (l + k - i - j))
            for (l, k), c in p.items()
        )
        - 1
    )
    return max(Q(0), 1 - ratio) * abs(p[i, j]) * min(a ** (i + j), b ** (i + j))


def verify(data):
    need(
        type(data) == dict and set(data) == {"power", "radius", "orders", "ratio"},
        "fields",
    )
    k = data["power"]
    need(type(k) == int and 3 <= k <= 15, "power")
    need(
        all(
            type(data[t]) == list
            and len(data[t]) == 2
            and all(type(j) == int and j > 0 for j in data[t])
            for t in ["orders", "radius", "ratio"]
        ),
        "positive integer pairs",
    )
    start, end = data["orders"]
    need(start <= end <= k - 2, "orders")
    R = Q(*data["radius"])
    need(R <= Q(1, 4), "support")
    q = Q(*data["ratio"])
    count = 0
    for n, p in enumerate(jets(example(k, R), R, end), 1):
        if n < start:
            continue
        count += len(p)
        need(floor(p) >= (q * (1 + (n - 1).bit_length())) ** n, "threshold " + str(n))
    return dict(orders=[start, end], radius=str(R), power=k, ratio=str(q), terms=count)


if __name__ == "__main__":
    try:
        need(len(sys.argv) == 2, "one file")
        print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text()))))
    except (ValueError, OSError) as e:
        print(json.dumps({"rejected": str(e)}))
        sys.exit(1)
