"""Second exact arithmetic check for the degree certificates in E.

Shares local caps, the bound from (5), and column losses with verify643e.
Rechecks local matching exclusions through n=125 without rounded roots.
Checks (13)-(14) in the original two coordinates by pairwise intersections,
recomputes the means and endpoint tests, and checks coverage degree by degree.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb as C, isqrt, floor
from pathlib import Path

import verify643e as e


def require(test, *details):
    if not test:
        raise ArithmeticError(*details)


def charge(v, d, size):
    # Sum the reciprocal charge over possible sets after deleting a hit.
    return floor(sum(Q(C(d, j)*C(v-d, size-1-j), j+1) for j in range(size)))


def below(v, w, d, m, nu, limit):
    # Test G < limit without evaluating any square root. Work in units
    # of 1 / (2*(v-4)) to keep all three parameters of (4) integral.
    scale = 2*(v-4)
    noncentral = 13 if d == 2 else max(16, 3*d+1)
    A = scale*w*noncentral
    lin = w*(v-3)*(2*d-1)
    B = lin + 2*w*(v-2)*max(3,d)
    T = lin*lin + nu*w*(6*m)**2
    upper = limit*scale
    if A > B and T < 4*(A-B)**2:
        return 4*(A-B)*(upper-A) > T
    return upper > B and (upper-B)**2 > T


def check_caps(n):
    # For each proposed cap, rule out every matching size with a lower
    # deficit than the cap requires, independently of the order of the scan.
    v = n-1
    S = C(v,3)
    tested = 0
    for d, z in e.local(n).items():
        must_miss = S*(1-z)
        forced = sum(C(d,i)*C(v-3-d,3-i) for i in (1,2,3)) - charge(v-3,d,3)
        for a in range((v-d)//2+1):
            u = d+2*a
            w = v-u
            p = max(0, v-d-5)
            t = min(p, max(0, 2*a-2))
            # Vandermonde form of the padding sum in (10).
            m = forced + (a*(C(p+1,3)-C(p-t,3))+t)//(t+1)
            if m >= must_miss:
                continue
            tested += 1
            if d == 2 and below(v,v,d,m,3,2*m):
                continue
            # Solve (11) for the good count at j=0 and j=1/3.
            internal = 4*e.coarse4(u)
            c0 = Q(u*C(w,2),3) + C(u,2)*w + 3*C(u,3) + internal
            if c0 >= 4*(v//4):
                c0 -= 4*(v//4)
            c1 = Q(2*C(u,2)*w + 8*C(u,3),3) + internal
            threshold = max(3*m-c0, 2*m-3*c1/4)
            require(below(v,w,d,m,2,threshold), n, d, a, m, must_miss)
    return tested


def necessary(v, degree):
    # Recompute spectral screening, scaling centred degrees by v.
    S = C(v, 3)
    K = C(v, 4)
    M = S + v//4
    L = M - C(v-1, 3) - (v-1)//4
    q = M - degree
    m = S - degree
    H = degree - L
    U = 4*M - degree - v*L
    a, rem = divmod(U, H)
    hi = v*H - U
    score = a*hi*hi + (v*rem-U)**2 + (v-a-1)*U**2
    score -= a*max(0, hi-6*m)**2
    B = min(Q(score, 4*v*v), Q(3*m*U, v))
    sig1sq = C(v-5, 2)*C(v-4, 3)
    sig2sq = (v-6)*C(v-5, 2)
    g = Q(isqrt(10**16*sig2sq//sig1sq)+1, 10**8)
    gap = Q(q*degree, S) - Q(K, 35) - (1-g)*B/C(v-2, 3)
    bound = g*g*sig1sq*Q(q*(K-q)*m*degree, K*S*C(v-4, 3)**2)
    return gap <= 0 or gap**2 <= bound


def vertices(T, w, h, miss, avoid, n, lo, hi, mw):
    # Halfplanes a*P + b*Q >= c. Split at the kink. All constants
    # except the (5) constraint are integral. Clear its denominator.
    v = n-1
    N = n-3
    M = C(v, 3)+v//4
    i = max(w, h)
    j = max(h-1, 0)
    cut = hi + C(v-1, 2)
    lines = [
        (1, 0, max(w, lo-C(v-2, 3)+miss[j])),
        (-1, 0, N-w-T),
        (0, 1, max(j, M-hi-avoid[w])),
        (1, 1, M-min(hi+avoid[i]-i, C(v-2, 3)+(v-2)//4)),
        (-1, -1, w+j-2*hi),
        (mw.denominator, 4*mw.denominator, mw.numerator),
    ]
    corners = set()
    for (a,b,c), (d,f,g) in combinations(lines+[(1,1,cut)], 2):
        det = a*f-b*d
        if not det:
            continue
        P = c*f-b*g
        R = a*g-d*c
        if det < 0:
            P,R,det = -P,-R,-det
        if all(i*P+j*R >= k*det for i,j,k in lines):
            corners.add((Q(P,det), Q(R,det)))
    return corners


def row(n, lo, hi, A, D, J, a, b, c, d, f, g):
    v = n-1
    N = n-3
    S = C(v,3)
    T = S-C(v-2,3)
    M = S+v//4
    cap = max(h for h,z in e.local(n).items() if z*S >= lo)
    hits = e.bounds(n, Q(lo,S), Q(hi,S), cap)
    miss = [0]
    for i in range(1, cap+1):
        all_hits = sum(C(i,j)*C(v-3-i,3-j) for j in (1,2,3))
        miss.append(all_hits-charge(v-3,i,3))
    avoid = []
    for i in range(N+1):
        u = N-i
        inner = C(u,4) if u<8 else C(u-1,3)+(u-1)//4
        avoid.append(inner+charge(N,i,4))
    require(f >= 0 and g >= 0)
    count = corners = 0
    for w, hit in enumerate(hits):
        mw = T+hit*S if hit > 0 else Q(0)
        for h in range(cap+2):
            pts = vertices(T, w, h, miss, avoid, n, lo, hi, mw)
            if not pts:
                continue
            count += 1
            corners += len(pts)
            loss = e.cost(n,A,D,J,w,h)*10**7*N*S
            for P,R in pts:
                excess = max(0, P+R-hi-C(v-1,2))
                bound = (a*N+b*w)*S + N*(c*P+d*R+f*excess) - g*w*(P+w)
                require(bound >= loss, n, lo, hi, w, h, P, R)
    require(count > 0)
    # Work in units of the sum over all columns, rather than mean losses.
    pairs = C(v,2)
    s = Q(v,2)
    j = Q(J,100)
    u, _, _, t, _ = e.basis(n,A,D,J)
    Lx = e.flex(N/s, 1/s, 0, max(u,t*N/s), Q(1), j)
    y = max(1, 6/t**2+6/(t*u*s), 2/t**2+16/(t*u*s),
            16/(t*u*s)+64/(u*s)**2, 256/(u*s)**2)
    upper = C(n,2)*(y*j+Q((n-2)*(n-3),v*v)/j)
    for degree in [lo,hi]:
        p_sum = Q((pairs-C(v-3,2))*degree,S)
        q_sum = Q((pairs-C(v-4,2))*(M-degree),S)
        x_sum = Q(pairs*(4*M-lo-3*S)**2, v*v*S*(hi-C(v-1,2)))
        z_sum = -Q(2*(3*lo)**2,v*N*S)
        loss = a*pairs + Q(b*3*degree,N) + c*p_sum + d*q_sum + f*x_sum + g*z_sum
        lower = (3*degree+6*Q(D,100)*(M-degree))/s - v*Lx-loss/10**7
        require(lower > upper, n, lo, hi, degree)
    return count, corners


def audit():
    path = Path(__file__).with_name("cert643e.txt")
    rows = [list(map(int, line.split())) for line in path.read_text().splitlines()]
    cells = corners = total = survivors = 0
    for n in range(24,45):
        S = C(n-1,3)
        M = S+(n-1)//4
        limit = max(e.local(n).values())*S
        covered = set()
        for data in rows:
            if data[0] == n:
                u,w = row(*data)
                cells += u
                corners += w
                covered.update(range(data[1], data[2]+1))
        remaining = set()
        for degree in range((4*M+n-1)//n,S):
            total += 1
            if degree <= limit and necessary(n-1,degree):
                remaining.add(degree)
        require(remaining == set(e.survives(n)), n)
        require(remaining <= covered, n, remaining-covered)
        survivors += len(remaining)
    print("degree candidates, survivors, rows", total, survivors, len(rows))
    print("nonempty polygons, checked vertices", cells, corners)


if __name__ == "__main__":
    audit()
    print("matching cases requiring exclusion", sum(check_caps(n) for n in range(24,126)))
