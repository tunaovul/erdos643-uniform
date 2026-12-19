"""Range 2k+1 <= n <= 3k for 6 <= k < 200. Written by GPT-6.3 Astra (OpenAI).

The inequalities are those of referees/reviewed_text_base_range.md. Run with Python 3.9 or newer:
    python3 -B scripts/astra/verify643.py
Expected output: scripts/expected/astra_base.txt
"""
from fractions import Fraction as F
from math import comb as C

def require(ok):
    if not ok:
        raise ArithmeticError("inequality failed")

def balanced(total, boxes):
    a, b = divmod(total, boxes)
    return boxes*C(a, 2) + b*a

def local(k, c, q):
    # Total co-occurrences of pairs of extras in 2k-sets containing the center.
    m = q-2
    v = balanced(q*k, 2*k+c-1)
    p = C(q, 2)
    a, b = divmod(v, p)
    w = p*C(c+a-1, c) + b*C(c+a-1, c-1)
    L = max(h for h in range(k) if C(c+h-1, c) <= m)
    def bound(points):
        return max(j for j in range(1, q+1)
                   if balanced(j*k, points) <= L*C(j, 2))
    d = bound(2*k-1)
    r = bound(k+c-1)
    T = (2*w + d-1)//d
    require(balanced(T, q) > C(m, 2)*r)

def check(k, c):
    n = 2*k+c
    N = C(n, k)
    S = C(n-1, k-1)
    B = C(n-2, k-1)
    W = C(n, c)
    D = C(n-k-1, k-1)
    gap = D-C(n-k-3, k-3)
    E = F(2*W-2*D, gap)
    t = 4*E/B
    V = F((S+2)*(N-S-2), N)
    require(0 <= t < F(1, 3))
    require(n*B*t*t/4 < V-E)
    require(2*(n-2)*B*(1-t)**2/n > V)
    require(k*(S+2) < (n-1)*B*(1-t))
    Q = (2*(n-k)+4*(n-1)*E)//n
    while Q >= 4:
        H = 1-F((2*Q-2)*n, N)
        if H > 0 and (2*Q-2)*H > E:
            Q = 1 + E//(2*H)
        elif D-Q+2 > 0 and Q*(D-Q+2) > W:
            Q = W//(D-Q+2)
        else:
            break
    z = 4
    while z <= Q:
        pairs = C(z, 2)
        h = (balanced(z*k, n-1)+pairs-1)//pairs
        y = 2+C(c+h-1, c)
        if y <= z:
            for q in range(z, Q+1):
                local(k, c, q)
            return Q-z+1
        z = y
    return 0

if __name__ == '__main__':
    total = fine = rarer = 0
    for k in range(6, 200):
        for c in range(1, k+1):
            count = check(k, c)
            total += 1
            fine += count
            rarer += (count > 0)
    print("parameter pairs", total)
    print("pairs needing local count", rarer)
    print("individual q checks", fine)
    print("OK")
