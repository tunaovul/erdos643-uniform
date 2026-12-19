"""Exact rational certificates for Part II of EXTENSION_K4.md (the text reviewed as E). Python 3.9+.

Run from scripts/k4 with python3 -B verify643e.py. The only imported
proof routines are coarse4 and check from the Part I certificate.
"""
from fractions import Fraction as F
from functools import cache
from math import ceil, comb as C, isqrt
from pathlib import Path

from cert643d import check, coarse4


def down(x):
    return F(isqrt(int(x * 10**16)), 10**8)


def up(x):
    return down(x) + F(1, 10**8)


# Incidence bounds. The two square-root expressions in (4) agree
# at the transition. Use the interior maximum only when A > B.
def gain(A, B, T):
    if A > B and T < 4 * (A - B)**2:
        return A + F(T, 4 * (A - B))
    return B + up(T)


def central(d):
    """Bound B(d) for intersecting triples with no common point."""
    return (0, 7, 13)[d] if d < 3 else max(16, 3*d + 1)


def weighted(v, w, d, m, nu=2):
    P = F(v-3, v-4)
    b = F(2*d-1, 2)
    V = b*P + F((v-2)*max(3, d), v-4)
    return gain(w*central(d), w*V, nu*w*F(3*m, v-4)**2 + (w*b*P)**2)


@cache
def inside(u, w):
    """The cost (3) for k=4."""
    return F(u*C(w, 2), 3) + C(u, 2)*w + 3*C(u, 3) + 4*coarse4(u)


@cache
def missed(v, d):
    """The lower bound M_d from (9), counting only misses hitting D."""
    if d == 0:
        return 0
    other = C(v-3-d, 3)
    return C(v-3, 3) - other - (C(v-2, 3) - other)//(d+1)


@cache
def local(n):
    """Maximum possible z for each outside triple degree, under m >= 2."""
    v = n-1
    S = C(v, 3)
    r = v//4

    def J(t):
        a, b = divmod(t, v)
        return v*C(a, 2) + b*a

    # Eliminate maximum intersection two by the balanced-box count.
    for m in range(v-6, S//4 + 1):
        q = m+r
        lower = 2 * (J(4*q) + (n-9)*((J(3*q+r) + 1)//2))
        check(lower > 2*q*m + m*(m-1), n, m, "intersection two")

    out = {}
    for d in range(2, v-2):
        best = S
        for a in range((v-d)//2 + 1):
            # Remove a largest extension set and match in the rest, (10).
            u = d + 2*a
            w = v-u
            m = missed(v, d)
            if a and v-d >= 5:
                t = min(2*a-2, v-d-5)
                padding = sum(F(C(t, i)*C(v-d-5-t, 2-i), 1+i) for i in range(3))
                m += ceil(a*padding)
            if m >= best:
                continue
            g = weighted(v, w, d, m)
            if d == 2 and weighted(v, v, d, m, 3) < 2*m:
                continue
            # Retain 4r only with nonnegative remaining constant.
            if inside(u, w) >= 4*r and inside(u, w) + g - 4*r < 3*m:
                continue
            for j in (F(0), F(1, 3)):
                extra = sum(max(0, F(i, 4-i)-j)*C(u, i)*C(w, 3-i) for i in (1, 2, 3))
                if (1+j)*(m+g) + 4*coarse4(u) + extra < 4*m:  # (11)
                    break
            else:
                best = m
        out[d] = 1 - F(best, S)
    return out


# Diagonal inequality and graph losses.
def rhs(n, a, J, t):
    v = n-1
    lam = F(2, v)
    check(a >= J > 0 and t > 0)
    Y = max(1, 6/t**2 + 6*lam/t/a, 2/t**2 + 16*lam/t/a,
            16*lam/t/a + (8*lam/a)**2, (16*lam/a)**2)
    return Y*J + F(n*C(n-2, 2), v*C(n, 2))/J


def flex(U, lam, shift, A, c, J):
    """Upper bound for the loss using the maximum of two quadratics."""
    check(A >= J > 0 and 0 < c <= 1)
    B = A*A/(A-J/2)
    g = 1 - 4*lam/(2*U+lam)
    check(g > 0)
    h = U - lam - lam*U/(2*U+lam) + shift
    H = 2*U - lam + shift
    d = (H-h)/(1-g)
    cross = d*d - H*d
    switch = c*d - down(cross) + J/2 if cross >= A*A else F(0)
    losses = []
    roots = []
    for G, b in ((g, h), (F(1), H)):
        y = (b + up(b*b + 4*G*A*A))/(2*G)
        roots.append(y)
        z = min(y, max(F(0), (c*B+b)/(2*G)))
        losses.append(c*z - (G*z*z-b*z)/B)
    return max(F(0), switch, c*min(roots) - A + J/2, min(losses))


# Direct test for n=45,...,125. All parameters and breakpoints are fixed.
def low(n):
    v = n-1
    S = C(v, 3)
    N = n-3
    M = S + v//4
    lam = F(2, v)
    a, c, J = F("1.8"), F(".98"), F(".91")
    z1, beta = F(".33"), F("2.86")
    t = 3*lam/a + up(6+(3*lam/a)**2)
    mean = (F(8*M, n) - F(6*M, C(n, 2)))/S
    limit = c*F(4*(n-2)*(n-3)*M, n*v*S) - rhs(n, a, J, t)
    margins = []
    for w in range(N+1):
        R = coarse4(N-w) + (C(N+1, 4)-C(N-w, 4))//(w+1)
        b = max(F(M+w-R, S)-z1, F(0))
        loss = flex(max(w*lam, F(1, 2)), lam, 0, max(a, t*w*lam), c, J)
        margins.append(limit + beta*(b-mean) - loss)
    return min(margins)


def centered(n, l, r, mx):
    v = n-1
    S = C(v, 3)
    N = n-3
    lam = F(2, v)
    top = N*lam
    a, c, J = F("1.6"), F(".98"), F(".91")
    U = mx*lam
    t = 3*lam/a + up(6+(3*lam/a)**2)
    Lx = flex(top, lam, 0, max(a, t*top), F(1), J)
    I = F(4*(n-2)*(n-3), n*v)
    base = rhs(n, a, J, t) + Lx*F(2, n)

    def loss(w):
        u = w*lam
        return flex(U, lam, 4*lam-2*u, max(a, t*u, t*(U+lam)), c, J)

    start = loss(0)
    slope = max((loss(w)-start)*N/w for w in range(1, N+1))
    ends = []
    for z in (l, r):
        q = 1-z+F(v//4, S)
        limit = (I*(c*q+z/2)-base)*n/(n-2)
        ends.append(limit - start - slope*z)
    return min(ends)


def large(n):
    table = local(n)
    hi = max(table.values())
    check(hi <= F(".63"), n, "local", hi)
    first = low(n)
    check(first > 0, n, "low", first)
    pts = (33, 36, 42, 48, 54, 60, 63) if n < 64 else (33, 63)
    margins = []
    for i, j in zip(pts, pts[1:]):
        l, r = F(i, 100), F(j, 100)
        mx = max((d for d in table if table[d] >= l), default=0)
        if mx:
            m = centered(n, l, r, mx)
            check(m > 0, n, "centered", i, j, m)
            margins.append(m)
    return hi, first, min(margins)


# Degree certificates for n=24,...,44. Here alone use induction inside R.
def ext(N, h):
    u = N-h
    inner = C(u-1, 3) + (u-1)//4 if u >= 8 else C(u, 4)
    return inner + (C(N+1, 4)-C(u, 4))//(h+1)


@cache
def basis(n, A, D, J):
    v = n-1
    a = max(F(A, 100), F(32, v))
    c = F(D, 100)
    j = F(J, 100)
    t = F(6, v)/a + up(6+(F(6, v)/a)**2)
    top = F(2*(n-3), v)
    Lx = flex(top, F(2, v), 0, max(a, t*top), F(1), j)
    return a, c, j, t, rhs(n, a, j, t)+Lx*F(2, n)


@cache
def cost(n, A, D, J, w, h):
    lam = F(2, n-1)
    a, c, j, t, _ = basis(n, A, D, J)
    Z = max(w, h)*lam
    q = max(a, t*Z)
    outside = flex(max(h, 2)*lam, lam, 4*lam-2*w*lam, q, c, j)
    full = flex(max(Z, F(1, 2)), lam, 0, q, c, j) - c*w*lam
    return min(outside, full)


def bounds(n, l, r, cap):
    """For an interval [l,r], return the list of P_w in (13)."""
    v = n-1
    S = C(v, 3)
    N = n-3
    mm = (1-l)*S
    out = []
    for w in range(N+1):
        u = N-w
        d = min(cap, u+1)
        g = weighted(N, w, d, mm)
        h = F(inside(u, w) + g - 4*(v//4), S)
        out.append(max(F(0), 3*(1-r)-h))
    return out


def constraints(n, l, r):
    """Vertices of (13) on both sides of the positive-part kink in (14)."""
    v = n-1
    N = n-3
    S = C(v, 3)
    M = S + v//4
    T = S - C(v-2, 3)
    mx = max(d for d, z in local(n).items() if z >= l)
    for w, hit in enumerate(bounds(n, l, r, mx)):
        outside = M - r*S - ext(N, w)
        m1 = T + S*hit if hit > 0 else F(0)
        for h in range(mx+2):
            i = max(w, h)
            p0 = max(w, T+missed(v, max(0, h-1))-(1-l)*S)
            p1 = T-N+w
            if p0 > p1:
                continue
            q0 = max(0, outside, h-1)
            g0 = max(M+i-r*S-ext(N, i), M-C(v-2, 3)-(v-2)//4)
            U = 2*r*S - w - max(0, h-1)
            L = max(g0, p0+q0, F(m1+3*p0, 4))
            if L > U:
                continue
            # b = P + Q'. The upper endpoint of P is a minimum of three lines.
            for b in (L, U, (r+F(3, v))*S, p1+q0, F(3*p1+m1, 4), m1-3*q0):
                if L <= b <= U:
                    for p in (p0, min(p1, b-q0, F(4*b-m1, 3))):
                        yield w, h, F(p, S), F(b-p, S), max(0, F(b, S)-r-F(3, v))


def obj(n, l, r, z):
    """Means and upper bounds for averaging the right side of (14)."""
    v = n-1
    S = C(v, 3)
    mu = 1 + F(v//4, S)
    return (1, z, z*(1-F(C(v-2, 3), S)), (mu-z)*(1-F(C(v-4, 2), C(v, 2))),
            ((4*mu-l-3)/v)**2/(r-F(3, v)), -6*l*l/v)


def target(n, z, A, D, J):
    v = n-1
    _, c, _, _, base = basis(n, A, D, J)
    I = F(4*(n-2)*(n-3), n*v)
    return (I*(c*(1-z+F(v//4, C(v, 3)))+z/2)-base)*n/(n-2)


@cache
def survives(n):
    """All integer maximum degrees passing the spectral and local tests."""
    v = n-1
    S = C(v, 3)
    r = v//4
    M = S+r
    B1 = C(v-2, 3)
    K = C(v, 4)
    L = C(v-1, 2) + r - (v-1)//4
    T = 4*M - n*L
    g = up(F(6, (v-4)*(v-5)))
    z_star = max(local(n).values())
    out = []
    for d in range(ceil(F(4*M, n)), S):
        q = M-d
        H = d-L
        U = T-H
        check(H > 0 and 0 < g < 1 and U >= 0)
        a, rem = divmod(U, H)
        G = a*H**2 + rem**2 - F(U**2, v)
        cap = F(3*(S-d), v)
        fhi = H - F(U, v)
        B = min(cap*U, G/4 - a*max(0, fhi/2-cap)**2)
        z = F(d, S)
        diff = z - F(K, 35*q) - (1-g)*B/(B1*q)
        if diff > 0 and diff**2 > g*g*F(3*(K-q)*(q-r), K*(v-4)*q)*z:
            continue
        if z <= z_star:
            out.append(d)
    return out


def small(n, cert):
    v = n-1
    N = n-3
    S = C(v, 3)
    still = set(survives(n))
    margins = []
    for k, i, j, A, D, J, *vals in cert:
        if n != k:
            continue
        l, r = F(i, S), F(j, S)
        check(F(3, v) < l <= r <= max(local(n).values()) and A >= J > 0 and 0 < D <= 100)
        a, b, c, d, e, f = (F(x, 10**7) for x in vals)
        check(e >= 0 and f >= 0)
        mx = None
        for w, h, p, q, ex in constraints(n, l, r):
            x = F(w, N)
            y = cost(n, A, D, J, w, h) - b*x - c*p - d*q - e*ex + f*x*(p+F(w, S))
            if mx is None or y > mx:
                mx = y
        check(mx is not None and a >= mx, n, i, j, "affine bound", mx, a)
        ends = []
        for z in (l, r):
            _, _, P, Q, X, Z = obj(n, l, r, z)
            ends.append(target(n, z, A, D, J) - (a+b*z+c*P+d*Q+e*X+f*Z))
        check(min(ends) > 0, n, i, j, "surplus", ends)
        margins.append(min(ends))
        still.difference_update(range(i, j+1))
    check(not still, n, "uncovered", len(still))
    return len(margins), min(margins)


def verify():
    path = Path(__file__).with_name("cert643e.txt")
    cert = [list(map(int, row.split())) for row in path.read_text().splitlines()]
    check(all(len(row) == 12 and 24 <= row[0] <= 44 for row in cert))
    for n in range(24, 45):
        count, m = small(n, cert)
        print(n, len(survives(n)), count, int(m*10**6))
    for l, r in ((45, 63), (64, 124), (125, 125)):
        caps, first, last = zip(*(large(n) for n in range(l, r+1)))
        print(l, r, ceil(max(caps)*10**6), int(min(first)*10**6), int(min(last)*10**6))


if __name__ == "__main__":
    verify()
