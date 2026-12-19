"""4 <= k <= 31 up to the limits in EXTENSION.md, table 1. Written by Claude (Anthropic) as a referee.

This is an independent second check of the ranges that scripts/astra/verify643b.py covers for k <= 31.
The formulas were derived again by the referee, and the code was written from scratch. It was
shortened and merged into one file for publication. Python 3.9 or newer, about two minutes:
    python3 -B -I scripts/referee/small_k.py
Expected output: scripts/expected/referee_small_k.txt

The names (C), (D), (E), (F), (G) are those of the displays in referees/reviewed_text.md.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb as C, isqrt


def cd(a, b):
    return -(-a // b)


def J2(a, b):
    x, y = divmod(a, b)
    return (b - y) * C(x, 2) + y * C(x + 1, 2)


# ------------------------------------------------ one n at a time, all tests

@lru_cache(None)
def pack(k, h, u):
    """Upper bound for the number of k-sets in u points with pairwise intersections <= h."""
    z = C(u, k)
    for t in range(1, u + 1):
        i = (t + h) // 2 + 1                    # 2i-t >= h+1
        s = sum(C(t, x) * C(u - t, k - x) for x in range(i, min(t, k) + 1))
        if s:
            z = min(z, C(u, k) // s)
    while z > 1 and J2(z * k, u) > h * C(z, 2):
        z -= 1
    return z


class Single:
    """Excludes every q in [r+2, Q] for one pair (k,n), on intervals l <= q <= t."""

    def __init__(s, k, n):
        s.k, s.n = k, n
        v = s.v = n - 1
        s.c, s.r, s.S = n - 2 * k, v // k, C(v, k - 1)
        s.M, s.N, s.B = s.S + s.r, C(n, k), C(n - 2, k - 1)
        s.D, s.D1 = C(v - k, k - 1), C(v - k - 1, k - 2)
        s.G, s.K, s.W = s.D - C(v - k - 2, k - 3), C(v, k), C(v, 2 * k - 1)
        s.eps = s.r - (v - 1) // k
        s.L = C(n - 2, k - 2) + s.eps
        s.E = (F(2 * C(n, 2 * k)) - F(s.D * s.M * s.r, s.S)) / s.G
        s.V = s.M - F(s.M**2, s.N)
        s.T = k * s.M - n * s.L
        s.need = F(s.T**2, n) + s.B * (s.V - s.E)
        s.w = [0] + [C(s.c + i - 1, i - 1) for i in range(1, k + 1)]
        s.h0 = low_h(k, s.c)

    def centre(s, l, t):
        """True if no q in [l,t] is possible when x has maximum degree."""
        k, n, v, r = s.k, s.n, s.v, s.r
        z = s.M - l - s.L
        if z <= 0 or z * n < s.T:
            return True
        if (s.T // z) * z * z + (s.T % z)**2 < s.need:
            return True
        if 2 * l - r - F(k * (t * t + (t - r)**2), s.B) > s.E:
            return True
        if s.D > t - r and l * (s.D - t + r) > s.W:
            return True
        rho = F(k - 1, v - k)                                   # (D) and its stronger form
        lhs = F(s.S - t + r, s.S) - F(s.W, s.D * l)
        rhs = rho * (1 - F(l, s.K)) * F(s.S - l + r, s.S) * (1 - F(r, t))
        if lhs > 0 and lhs * lhs > rhs:
            return True
        z2 = max(s.M - t - s.L, 0)
        gs = F((s.T - z2) * (n * z - s.T), v)
        lhs -= (1 - rho) * gs / (4 * C(v - 2, k - 1) * l)
        return lhs > 0 and lhs * lhs > rhs * rho * rho

    def singleton_ok(s, l, t, h):
        i0, m = cd(s.w[h], 2), t - s.r
        if i0 > m:
            return False
        if s.D - m < s.D1:
            return True
        up = C(s.v - 1, 2 * s.k - 2)

        def g(i):
            return (i + s.eps) * (s.D - m + i) + max(0, l - i - s.eps) * max(0, s.D1 - i)

        if m - i0 < 3000:
            return any(g(i) <= up for i in range(i0, m + 1))
        return i0 * (s.D - m + i0) <= up

    def shadow(s, h, t):
        """Capacity of 2k-1 points, using missing traces with padding points."""
        k, v, m = s.k, s.v, t - s.r
        R = {u: min(t, pack(k, h, u)) for u in range(k, 2 * k)}

        def bad(u, j):
            tot = 0
            for sg in range(max(0, 2 * k - 1 - u), min(k - 1, v - u) + 1):
                b = 2 * k - 1 - sg
                x, y = divmod(max(J2(j * k, u), (2 * k - u) * C(j, 2)), C(j, 2))

                def g(i):
                    return C(u - 2 * k + i, i - 1 - sg) if i > sg and u - 2 * k + i >= 0 else 0

                mult = (C(j, 2) - y) * g(x) + y * g(x + 1)
                need = max(j * C(u - k, k - 1 - sg) - C(u, b), cd(2 * mult, R[b]))
                if need > 0:
                    tot += C(v - u, sg) * cd(need, R[u - k + 1 + sg])
                if tot > m:
                    return True
            return False

        for u in range(k, 2 * k):
            lo, hi = 1, R[u] + 1
            while hi - lo > 1:
                j = (lo + hi) // 2
                lo, hi = (lo, j) if bad(u, j) else (j, hi)
            R[u] = lo
        return R[2 * k - 1]

    def local(s, l, t):
        """True if no q in [l,t] is possible with m >= 2."""
        k, v, c, r, w = s.k, s.v, s.c, s.r, s.w
        if t - r < w[s.h0]:
            return True
        l = max(l, r + w[s.h0])
        h = k - 1
        while h >= 2 and (w[h] > t - r or not s.singleton_ok(l, t, h)):
            h -= 1
        if h < max(2, s.h0) or l > pack(k, h, v):
            return True
        p = C(l, 2)
        inter = J2(l * k, v)
        x, y = divmod(inter, p)
        if x >= h and (x > h or y > 0):
            return True
        Z = (p - y) * w[x] + y * w[x + 1]
        top_s = range(1, min(k, c) + 1)
        Z = max(Z, sum(C(c - 1, a - 1) * J2(l * C(k, a), C(v, a)) for a in top_s))
        Zr = max(F(2 * Z, t * t), sum(C(c - 1, a - 1) * C(k, a)
                                      * max(F(0), F(C(k, a), C(v, a)) - F(1, l)) for a in top_s))
        m0 = max(0, l - r)
        ded = cd(2 * J2((k - 1) * m0, v) + (k - 1) * m0, k - 1)
        top = min(F(t - r, t), F(t - r, t) - F(ded, t * t))
        if top <= 0:
            return Zr > 0
        if h == 2:
            Zr = max(Zr, F(2 * (inter + (c - 1) * cd(J2((k - 1) * l + r, v), 2)), t * t))
            if Zr > 2 * top + F((t - r) * (t - r - 1), t * t):
                return True
        if Zr > top * min(t, pack(k, h, 2 * k - 1)):
            return True
        return Zr > top * s.shadow(h, t)

    def run(s, low=None, centre_only=False):
        todo = [(s.r + 2 if low is None else low, s.M - cd(s.k * s.M, s.n))]
        steps = 0
        while todo:
            l, t = todo.pop()
            if l > t:
                continue
            steps += 1
            if s.centre(l, t) or not centre_only and t <= 4 * l + 10 and s.local(l, t):
                continue
            if l == t or steps > 20000:
                return False
            mid = isqrt(l * t) if t > 2 * l + 2 else (l + t) // 2
            todo += [(l, mid), (mid + 1, t)]
        return True


# ------------------------------------------------ whole intervals of n

def low_h(k, c):
    lam, h = F(1), 2
    while 2 * h < k:
        w = C(c + h - 1, c)
        lam += F(2 * h * C(k - 1, h - 1), w)
        if not (k - lam) * w > k - 1:
            break
        h += 1
    return h


def block_bound(k, a, b):
    S, D = C(a - 1, k - 1), C(a - k - 1, k - 1)
    G = D - C(a - k - 3, k - 3)
    R = F(b, D) + F(2 * b * (b - k) * S, k * k * C(2 * k, k) * G)
    return None if R >= 1 else int(F(C(b - 1, k), C(2 * k - 1, k)) / (1 - R))


def block(k, a, b):
    """True if m <= 1 for all n in [a,b], by the tests (E), (F), (G) only."""
    Q = block_bound(k, a, b)
    if Q is None:
        return False
    r, c, v = (a - 1) // k, a - 2 * k, b - 1
    if Q <= r + 1:
        return True
    h0 = low_h(k, c)
    l = C(c + h0 - 1, c) + r
    for _ in range(3):
        ha = max(cd(l * k * k - v * k, v * (l - 1)), h0)
        l = max(l, C(c + ha - 1, c) + r)
    if l > Q:
        return True
    costs = [(C(c - 1, s - 1) * C(k, s), C(k, s), C(v, s)) for s in range(1, k + 1)]
    segs = [(l, Q)]
    while segs:
        l, t = segs.pop()
        if l > t:
            continue
        h = max([1] + [i for i in range(2, k) if C(c + i - 1, c) <= t - r])
        if h < 2:
            continue
        limit = min(t, pack(k, h, 2 * k - 1)) * (1 - F(r, t))
        Z = F(0)
        for f, i, u in costs:
            if i * l <= u or Z > limit:
                break
            Z += f * (F(i, u) - F(1, l))
        if Z > limit:
            continue
        if t <= 4 * l:
            return False
        mid = isqrt(l * t)
        segs += [(l, mid), (mid + 1, t)]
    return True


def bridge(k, a, b, eps):
    """True if m/S <= eps for all n in [a,b], by (C) and (D)."""
    S, D = C(a - 1, k - 1), C(a - k - 1, k - 1)
    G = D - C(a - k - 3, k - 3)
    H = F(b, S) + F(2 * b * (b - k), k * k * C(2 * k, k)) * F(D, G)
    if H <= eps:
        return True
    if H >= 1:
        return False
    p = F(b - k, k * C(2 * k - 1, k))
    t = min(eps * (1 - eps), H * (1 - H))
    return t > p and (1 - p / t)**2 > F(k - 1, a - 1 - k) / (1 - H)


def cover(a, b, test):
    todo = [(a, b)]
    while todo:
        a, b = todo.pop()
        if test(a, b):
            continue
        if a == b:
            raise ArithmeticError(a)
        mid = (a + b) // 2 if b < 2 * a else isqrt(a * b)
        todo += [(mid + 1, b), (a, mid)]


# ------------------------------------------------ the local argument, smallest v

def near(k, v, eps):
    p, c = k - 1, v + 1 - 2 * k

    def w(i):
        return C(c + i - 1, i - 1)

    assert low_h(k, c) >= 5
    A = {i: F(2 * C(p, i - 1), w(i)) for i in range(2, k)}
    beta = F(0)
    for i in range(k - 1, 2, -1):
        beta = A[i] + (k - i) * beta
        if i == 4:
            beta4 = beta
    z = F(1, w(5))
    X, Y = v * (beta + z), v * (k - 2)**2 * (beta4 + z)
    if k <= 12:
        R = 1 - max(X, Y)
        assert R > 0 and R * (R - X - Y) > 4 * v * A[2]**2 / p, k
        return
    alpha, const = F(46, 100), F(5, 2)
    assert F(w(k - 1), C(v - 1, k - 2)) >= 2 * alpha
    y = eps / (alpha**2 - eps)
    assert 0 < y < alpha and (alpha - y / 2) * const >= 1
    t0 = const * eps / p
    assert const / (1 - t0 - F(k - 2, v)) + F(7, 2) * k * const * t0**(k - 2) < 3
    rest = 1 - F(3, p * p) - 2 * (X + Y)
    assert rest > 0 and rest * rest > F(2 * v, p) * A[2]**2 * (2 + t0 * v), k


def base(k, c):
    """n = 2k+c <= 3k, see referees/reviewed_text_base_range.md."""
    n = 2 * k + c
    N, S, B, D = C(n, k), C(n - 1, k - 1), C(n - 2, k - 1), C(n - k - 1, k - 1)
    M, G = S + 2, D - C(n - k - 3, k - 3)
    E = (2 * C(n, 2 * k) - F(2 * D * M, S)) / G
    V, t = M - F(M * M, N), 4 * E / B
    assert 0 <= t < F(1, 3) and n * B * t * t / 4 < V - E
    assert F(2 * (n - 2), n) * B * (1 - t)**2 > V and k * M < (n - 1) * B * (1 - t)
    Q = int(M - (k * M + (n - 1) * B * (1 - t)) / n)
    while True:
        old, H = Q, 1 - F((2 * Q - 2) * n, N)
        if H > 0:
            Q = min(Q, int(1 + E / (2 * H)))
        if D - Q + 2 > 0:
            Q = min(Q, C(n - 1, 2 * k - 1) // (D - Q + 2))
        if Q >= old:
            break
    z = 4
    while z <= Q:
        y = 2 + C(c + cd(J2(z * k, n - 1), C(z, 2)) - 1, c)
        if y <= z:
            break
        z = y
    assert all(pairtest(k, c, q) for q in range(z, Q + 1)), (k, c)


def pairtest(k, c, q):
    m, v, pairs = q - 2, 2 * k + c - 1, C(q, 2)

    def w(h):
        return C(c + h - 1, c) if h > 0 else 0

    a, b = divmod(J2(q * k, v), pairs)
    Z = (pairs - b) * w(a) + b * w(a + 1)
    hmax = max(h for h in range(k) if w(h) <= m)

    def R(u):
        return max([1] + [j for j in range(2, q + 1) if J2(j * k, u) <= hmax * C(j, 2)])

    return J2(cd(2 * Z, R(2 * k - 1)), q) > C(m, 2) * R(k + c - 1)


def main():
    for k in range(6, 32):
        for c in range(1, k + 1):
            base(k, c)
    print("6 <= k <= 31, 2k < n <= 3k: ok")
    for k, last in ((4, 23), (5, 38), (6, 81), (7, 160), (8, 278)):
        n = 2 * k + 1
        while Single(k, n).run():
            n += 1
        assert n == last + 1
        print(f"k = {k}: every n from {2 * k + 1} to {last}, the tests fail at {n}", flush=True)
    for k in range(9, 32):
        last = isqrt(k * k * C(2 * k, k) // 2)
        v0 = {9: 530, 10: 680, 11: 820, 12: 1000}.get(k, k**3)
        eps = {9: F(2, 100), 10: F(7, 1000), 11: F(4, 1000), 12: F(2, 1000)}.get(k, F(1, 1000))
        cover(3 * k + 1, v0, lambda a, b: block(k, a, b) or a == b and Single(k, a).run())

        def ratio(a, b):
            if bridge(k, a, b, eps):
                return True
            if a < b:
                return False
            s = Single(k, a)
            return s.run(low=s.r + int(eps * s.S) + 1, centre_only=True)

        cover(v0 + 1, last, ratio)
        if k <= 12:                             # no heavy singleton
            for n in range(v0 + 1, last + 1):
                s = Single(k, n)
                i, m = cd(s.w[k - 1], 2), int(eps * s.S)
                assert i > m or s.D - m >= s.D1 and i * (s.D - m + i) > C(s.v - 1, 2 * k - 2)
        near(k, v0, eps)
        print(f"k = {k}: every n from {3 * k + 1} to {last}", flush=True)


if __name__ == "__main__":
    main()
