"""Extra falsification tests for E. Run with Python 3.9+ beside verify643e.py."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb, sqrt
from random import Random

import verify643e as e
from stress643d import family, sets

random = Random(64305)


def require(cond, *details):
    if not cond:
        raise ArithmeticError(*details)


def check_link(L):
    if not L or set.intersection(*map(set, L)):
        return
    d = max(Counter(T for A in L for T in combinations(sorted(A), 2)).values())
    require(len(L) <= e.central(d))
    if len(L) > 16:
        require(any(all(A & R for A in L) for R in sets(set().union(*L), 2)))


def systems():
    # Enumerate maximal intersecting triple systems via maximal cliques.
    triples = sets(set(range(7)), 3)
    neighbors = {A: {B for B in triples if A != B and A & B} for A in triples}

    def visit(L, possible, seen):
        if not (possible or seen):
            check_link(L)
            return 1
        j = max(possible | seen, key=lambda i: len(neighbors[i] & possible))
        total = 0
        for i in possible - neighbors[j]:
            total += visit(L + [i], possible & neighbors[i], seen & neighbors[i])
            possible.remove(i)
            seen.add(i)
        return total

    num = visit([], set(triples), set())
    print("maximal intersecting triple systems on seven points", num)


def groups(V, H, star, W, nu):
    # Test all choices of group centre locally. Independently track orientations.
    v = len(V)
    m = comb(v, 3) - len(star)
    d = max(Counter(T for A in H for T in sets(A, 3)).values(), default=0)
    if not d or v <= 6:
        return 0
    seen = Counter()
    count = 0
    for a in W:
        L = [A - {a} for A in H if a in A and A - {a} in star]
        if not L:
            continue
        count += len(L)
        check_link(L)
        centers = set.intersection(*map(set, L))
        for j in centers:
            rows = [A - {j} for A in L]
            for y in V - {a, j}:
                R = [T for T in rows if y not in T and T | {y} in star]
                require(all(t & u for t, u in combinations(R, 2)))
                require(len(R) <= max(3, d))
            mass = {T: sum(T | {y} not in star for y in V - T) for T in rows}
            z = sum(mass.values())
            require(z >= (v-4)*len(rows) - (v-2)*max(3, d))
            dis = 0
            for t, u in combinations(rows, 2):
                if not t & u:
                    dis += 2*mass[t]*mass[u]
                    if j == min(centers):
                        seen[frozenset([t,u])] += 1
            require(dis >= z*(z - (2*d-1)*(v-3)))
    require(max(seen.values(), default=0) <= nu)
    require(count <= e.weighted(v, len(W), d, m, nu))
    return count


def sample(n, edges, x):
    v = n-1
    V = set(range(n)) - {x}
    H = [A for A in edges if x not in A]
    star = {A - {x} for A in edges if x in A}
    missing = set(sets(V, 3)) - star
    m = len(missing)
    ext = defaultdict(set)
    for A in H:
        for a in A:
            ext[A - {a}].add(a)
    if not ext:
        return 0
    T = max(ext, key=lambda t: len(ext[t]))
    D = ext[T]
    d = len(D)
    require(sum(not (A & T) and bool(A & D) for A in missing) >= e.missed(v, d))
    W = V - D
    a = 0
    for pts in ext.values():
        while len(pts & W) > 1:
            W.difference_update(random.sample(sorted(pts & W), 2))
            a += 1
    require(all(len(pts & W) <= 1 for pts in ext.values()))
    u = v-len(W)
    require(u == d+2*a)
    if a and v-d >= 5:
        t = min(2*a-2, v-d-5)
        weights = [Q(1, 1+(i<t)+(j<t)) for i,j in combinations(range(v-d-5), 2)]
        require(a*sum(weights) <= sum(not A & D for A in missing))
    g = groups(V,H,star,W,2)
    if d == 2:
        groups(V,H,star,V,3)
    for j in [0, Q(1,3), 1]:
        rhs = (1+j)*(g+m) + 4*sum(A <= V-W for A in H)
        rhs += sum(max(0,Q(i,4-i)-j)*comb(u,i)*comb(v-u,3-i) for i in [1,2,3])
        require(4*len(H) <= rhs)
    A = Counter(i for R in star for i in R)
    count = 0
    for B in sets(V, 2):
        L = [E for E in edges if B <= E]
        w = sum(x in E for E in L)
        h = max(Counter(i for E in L for i in E-B-{x}).values(), default=0)
        P = sum(bool(R & B) for R in star)
        require(P + w == sum(A[i] for i in B))
        require(P + m >= comb(v,3)-comb(v-2,3)+e.missed(v,max(0,h-1)))
        count += 1
    B = frozenset(random.sample(sorted(V), 2))
    groups(V-B, [A for A in H if not A & B], {A for A in star if not A & B},
           {i for i in V-B if B | {i} in star}, 2)
    return count


def graphs():
    # Compare the disjoint-pair lower bound directly on simple graphs.
    for i in range(4000):
        n = random.randrange(8, 35)
        pairs = list(combinations(range(n-2), 2))
        H = random.sample(pairs, random.randint(1, len(pairs)))
        if i % 2:
            H = pairs[:len(H)]
        deg = Counter(a for E in H for a in E)
        actual = len(H)**2 + len(H) - sum(t*t for t in deg.values())
        delta = max(deg.values())
        require(actual*(2*delta+1) >=
                (2*delta-3)*len(H)**2 - (2*delta**2-2*delta-1)*len(H))
        if n <= 11:
            require(actual == 2*sum(not set(A)&set(B) for A,B in combinations(H,2)))
    print("graph inequalities", 4000)


def losses():
    # Test the envelope on arbitrary real arguments including its breakpoints.
    trials = 12000
    for _ in range(trials):
        v = random.randrange(23,125)
        lam = Q(2,v)
        U = random.randint(2, v-2)*lam
        A = Q(random.randint(110,550),100)
        J = Q(random.randint(72,100),100)
        c = Q(random.randint(85,100),100)
        shift = (4-2*random.randrange(v-1))*lam
        loss = float(e.flex(U,lam,shift,A,c,J))
        A,J,c,U,lam,shift = map(float, (A,J,c,U,lam,shift))
        k = 1-4*lam/(2*U+lam)
        h = shift-lam+2*U*U/(2*U+lam)
        H = shift+2*U-lam
        for d in [random.random()*v, (H-h)/(1-k), (H+sqrt(H*H+4*A*A))/2,
                  (h+sqrt(h*h+4*k*A*A))/(2*k)]:
            D = max(0,k*d*d-h*d,d*d-H*d)
            g = 1/max(A,sqrt(D))
            require(D*g*(1-J*g/2) >= c*d-loss-1e-9)
    print("loss probes", trials*4)


if __name__ == "__main__":
    systems()
    graphs()
    losses()
    counts = []
    for i in range(100):
        n = 9+i%5
        edges = family(n,4)
        for x in range(n):
            counts.append(sample(n,edges,x))
    print("centres and pairs", len(counts), sum(counts))
