"""The finite part of PROOF.md (Section 11). Standard library only, Python 3.9 or later.

    python3 -B -I scripts/check.py

The output should be identical to scripts/expected/check.txt. The run takes about two minutes.

Parts A to D are needed for the proof. Each of them covers its whole range, nothing is sampled.

A. Proposition 8:   all pairs (k,n) with 32 <= k < 200 and 2k+1 <= n <= 3k.
B. Proposition 13:  all pairs (k,n) with 32 <= k < 300 and 3k+1 <= n <= k^3.
C. Proposition 10:  all pairs (k,n) with 32 <= k < 300 and k^3+1 <= n <= ceil(4k^7/5).
D. Proposition 14:  inequality (8.5) for 32 <= k < 300, at the smallest v of both cases.

Part E evaluates the constants of Section 9 for 32 <= k <= 400 and the closed estimates of
Sections 5 to 7 for some k >= 200. The proof derives these by hand, so part E is only a control.

All decisions use integers or fractions. In parts B and D sums of fractions are replaced by sums of
integers, after multiplication by 2^200 and rounding in the direction that makes the test harder.
"""
from fractions import Fraction as F
from math import comb as C, isqrt

SHIFT = 200


def need(ok, *where):
    if not ok:
        raise ArithmeticError(where)


def ceildiv(a, b):
    return -(-a // b)


def balanced(total, boxes):
    """The least value of the sum of C(d,2) when `total` is split into `boxes` integers d >= 0."""
    d, e = divmod(total, boxes)
    return boxes * C(d, 2) + e * d


# ---------------------------------------------------------------- A, Proposition 8

def base(k, c):
    """Show q <= 3 for n = 2k+c, 1 <= c <= k. Returns True if the bound (5.4) was needed."""
    n = 2 * k + c
    N, S, B = C(n, k), C(n - 1, k - 1), C(n - 2, k - 1)
    D = C(n - 1 - k, k - 1)
    G = D - C(n - k - 3, k - 3)
    M = S + 2
    E = (2 * C(n, 2 * k) - F(2 * D * M, S)) / G
    W = M - F(M * M, N)
    t = 4 * E / B
    need(0 <= t < F(1, 3), k, n)                                # (5.1)
    need(n * B * t * t / 4 < W - E, k, n)
    need(2 * (n - 2) * B * (1 - t)**2 > n * W, k, n)
    need(k * M < (n - 1) * B * (1 - t), k, n)
    Q = (2 * (n - k) + 4 * (n - 1) * E) // n                    # (5.2)
    while Q > 3:
        old = Q
        H = 1 - F((2 * Q - 2) * n, N)
        if H > 0:
            Q = min(Q, 1 + E // (2 * H))                        # (5.3)
        if D - Q + 2 > 0:
            Q = min(Q, C(n - 1, 2 * k - 1) // (D - Q + 2))      # Lemma 6, m = q-2 <= Q-2
        if Q >= old:
            break
    if Q <= 3:
        return False
    z = 4                                                       # (5.4): suppose q >= z
    while z <= Q:
        h = ceildiv(balanced(z * k, n - 1), C(z, 2))
        y = 2 + C(c + h - 1, c)
        need(y > z, k, n, z, Q)
        z = y
    return True


# ---------------------------------------------------------------- B and C

def q_bound(k, a, b):
    """An upper bound for q, valid for every n in [a,b], by (6.2). None if R' >= 1."""
    S, D = C(a - 1, k - 1), C(a - 1 - k, k - 1)
    G = D - C(a - k - 3, k - 3)
    u = k * k * C(2 * k, k)
    num, den = b * u * G + 2 * b * (b - k) * S * D, D * u * G   # R' = num/den
    if num >= den:
        return None
    return C(b - 1, k) * den // (C(2 * k - 1, k) * (den - num))


def forced(k, c):
    """If m >= 2, some two outside edges meet in at least this many points (Lemma 5)."""
    L, h = F(1), 2
    while 2 * h < k:
        w = C(c + h - 1, c)
        L += F(2 * h * C(k - 1, h - 1), w)
        if (k - L) * w <= k - 1:
            break
        h += 1
    return h


def middle(k, a, b):
    """True if m <= 1 is proved for every n in [a,b]."""
    Q = q_bound(k, a, b)
    if Q is None:
        return False
    r, c, v = (a - 1) // k, a - 2 * k, b - 1

    def w(h):
        return C(c + h - 1, c)

    h = forced(k, c)                            # suppose m >= 2, then q >= l
    l = w(h) + r
    while True:
        g = max(h, ceildiv(k * (l * k - v), v * (l - 1)))
        if w(g) + r <= l:
            break
        h, l = g, w(g) + r
    if l > Q:
        return True
    terms, x, y, z = [], 1, 1, 1                # x = C(c-1,s-1), y = C(k,s), z = C(v,s)
    for s in range(1, k + 1):
        y, z = y * (k - s + 1) // s, z * (v - s + 1) // s
        if s > 1:
            x = x * (c - s + 1) // (s - 1)
        terms.append((x * y, y, z))
    todo = [(l, Q)]
    while todo:                                 # exclude l <= q <= t
        l, t = todo.pop()
        if l > t:
            continue
        lo, hi = 1, k                           # lo = largest h with w(h) <= t-r
        while hi - lo > 1:
            mid = (lo + hi) // 2
            lo, hi = (mid, hi) if w(mid) <= t - r else (lo, mid)
        if lo < 2:
            continue
        d = C(2 * k - 1, k) // C(2 * k - 2 - lo, k - 1 - lo)    # Lemma 11
        upper = ceildiv(d * (t - r) << SHIFT, t)
        lower = 0                                               # Lemma 12
        for f, y, z in terms:
            if y * l <= z or lower > upper:
                break
            lower += (f * (y * l - z) << SHIFT) // (z * l)
        if lower > upper:
            continue
        if t <= 4 * l:
            return False
        mid = isqrt(l * t)
        todo += [(l, mid), (mid + 1, t)]
    return True


def small_ratio(k, a, b):
    """True if q <= S/1000 is proved for every n in [a,b]."""
    Q = q_bound(k, a, b)
    return Q is not None and 1000 * Q <= C(a - 1, k - 1)


def cover(k, a, b, test):
    """Split [a,b] until `test` succeeds on every piece. Raises if a single n fails."""
    todo, pieces = [(a, b)], 0
    while todo:
        a, b = todo.pop()
        if test(k, a, b):
            pieces += 1
            continue
        need(a < b, k, a, test.__name__)
        mid = (a + b) // 2 if b < 2 * a else isqrt(a * b)
        todo += [(mid + 1, b), (a, mid)]
    return pieces


# ---------------------------------------------------------------- D, Proposition 14

def local(k, v, eps, const):
    """Returns the two terms on the right of (8.5), after checking that (8.5) fails."""
    p, c = k - 1, v + 1 - 2 * k

    def a(i):
        return F(2 * C(p, i - 1), C(c + i - 1, i - 1))

    def beta(i):                                # (8.4) written as a sum, each term rounded up
        total, factor = 0, 1
        for j in range(i, k):
            total += ceildiv(2 * C(p, j - 1) * factor << SHIFT, C(c + j - 1, j - 1))
            factor *= k - j
        return F(total, 1 << SHIFT)

    z = F(1, C(c + 4, 4))
    first = 2 * v * (beta(3) + z + (k - 2)**2 * (beta(4) + z))
    square = F(2 * v, p) * a(2)**2 * (2 + const * eps / p * v)
    rest = 1 - F(3, p * p) - first
    need(rest > 0 and rest * rest > square, k, v)
    return float(first), float(square)**0.5


# ---------------------------------------------------------------- E, controls

def large_constants(k):
    b, n = k - 2, ceildiv(4 * k**7, 5)
    Q2, e, v = C(n, 2), F(k * k, n * n), n - 1
    need(30 * C(n, 4) >= n**4 and F(C(n, k - 4), C(n, k - 2)) <= e if k < 60 else True, k)
    need(2 * b * b * (81 * n * C(b, 2) + k**8 + F(30, n)) < F(Q2, 100), k)
    need(3 + F(2 * k**10, n * n) + F(k**3, n) < F(301, 100), k)
    need(k - F(3 * k * k, n) > k - F(1, 100), k)
    no_point = F((k + 1) * k**4, n) + F((k + 1) * k**6, n * (k - 6) * (k - 7))
    need(no_point < F(6, 1000), k)
    tau = (k + 1) * sum(C(b, i) * F(62, 100)**(b - i - 1) * F(38, 100)**i for i in range(5))
    need(tau < F(157, 1000), k)
    need(1 - F(403, 500) - F(6, 1000) - F(157, 1000) > F(3, 100), k)
    var = F(1, 4 * (k - 3)) + F(3, n)
    cheb = var / (var + F(118, 1000)**2)
    need(F(62, 100) * (1 - F(3, n)) > F(619, 1000) and cheb < F(383, 1000), k)
    need(F((k - 1) * (k - 4), n - 5) < F(5, 10000), k)
    need(F(Q2, 300) > 4000 * k * n and 383 * n < 390 * v, k)
    total = 1 + F(39, 100) / (F(61, 100) - F(k - 2, v)) + 2 * k * F(39, 100)**(k - 1)
    need(total < F(165, 100), k)
    return [round(float(x), 5) for x in (no_point, tau, cheb, total)]


def tails():
    x = F(27, 16)
    for k in list(range(200, 260)) + [500, 1000]:               # Section 5
        need(144 * k * (2 * k + 1) * 9 * k * k < 2**k, k)
        u = 3 * k // 10
        need(5 * (2 * k + 1) * C(k + u, u) > 2**k, k)
        need(C(3 * k, k) * 4**k <= 2 * (2 * k + 1) * C(2 * k - 1, k) * 27**k, k)
        need(F(32, 27)**k > 20 * (2 * k + 1)**2, k)
    for k in list(range(300, 340)) + [500, 1000]:               # Section 7
        J, e = C(2 * k - 1, k), x**k
        need(F(2 * (2 * k + 1) * k**7, 4**k)
             + F(8, 3) * k**12 * (2 * k + 1)**2 * F(27, 64)**k < F(1, 2), k)
        need(2000 * k**6 < J, k)
        need(F(2**k, 5 * (2 * k + 1))**25 > (4 * (2 * k + 1) * e)**25 * F(3, 2)**(3 * k), k)
        need(2**k > 4 * (k + 1) * 3**((k - 1) // 2), k)
        R0 = 9 * (2 * k + 1) * e
        need((J / (2 * R0))**4 > 20**k, k)
        f = k // 4
        need(C(k - 1 + f, f) > 2 * (k + 1) * R0, k)
        need(J > 2 * k * k * F(9, 8)**k * F(11, 4)**k, k)       # 11/4 > e


def main():
    needed = sum(base(k, c) for k in range(32, 200) for c in range(1, k + 1))
    pairs = sum(range(32, 200))
    print(f"A. 32 <= k < 200, 2k < n <= 3k: ok, {pairs} pairs (k,n), (5.4) used for {needed}", flush=True)

    blocks = sum(cover(k, 3 * k + 1, k**3, middle) for k in range(32, 300))
    print(f"B. 32 <= k < 300, 3k < n <= k^3: m <= 1, {blocks} intervals", flush=True)

    blocks = sum(cover(k, k**3 + 1, ceildiv(4 * k**7, 5), small_ratio) for k in range(32, 300))
    print(f"C. 32 <= k < 300, k^3 < n <= ceil(4k^7/5): q <= S/1000, {blocks} intervals", flush=True)

    worst = [(0, 0), (0, 0)]
    for k in range(32, 300):
        one = local(k, k**3, F(1, 1000), F(5, 2))
        two = local(k, ceildiv(4 * k**7, 5) - 1, F(165, 100 * k), F(23, 10))
        worst = [max(worst[0], (sum(one), k)), max(worst[1], (sum(two), k))]
    print("D. 32 <= k < 300, right side of (8.5) at most "
          f"{worst[0][0]:.4f} in case I (k = {worst[0][1]}) and {worst[1][0]:.4f} in case II "
          f"(k = {worst[1][1]}), left side at least {float(1 - F(3, 31**2)):.4f}", flush=True)

    for k in range(32, 401):
        row = large_constants(k)
        if k == 32:
            print("E. Section 9 at k = 32: no common point {}, common point {}, "
                  "Chebyshev {}, kq/S {}".format(*row))
    tails()
    print("E. constants of Section 9 for 32 <= k <= 400, closed estimates for sampled k >= 200: ok")


if __name__ == "__main__":
    main()
