"""Small independent attempts at falsification of the counting steps in D."""
from itertools import combinations
from random import Random
from math import comb, sqrt
from collections import Counter
from fractions import Fraction as F
rng=Random(643004)

def test(b):
    if not b: raise ArithmeticError

def sets(A,t):
    return [frozenset(T) for T in combinations(sorted(A),t)]

def disjoint(H):
    return 2*sum(not (x&y) for x,y in combinations(H,2))

def covers(H,k):
    for a in range(1,min(4,k+1)):
        if any(all(x&t for x in H) for t in sets(set.union(*map(set,H)),a)):return a
    return 4

def records(I,n,p):
    # Actual ordered witness counts for each record point. Give both columns
    # the smallest possible sizes that allow ALL these common completions.
    b=p-1
    s=comb(n,b)/n
    lam=max(Counter(z for x in I for z in sets(x,3)).values(),default=0)/s
    if not I:return
    W=[]
    for v in range(n):
        H=[x-{v} for x in I if v in x]
        D=disjoint(H)/s**2
        u=max(Counter(i for T in H for i in T).values(),default=0)/s
        if D:W.append((D,u))
    test(sum(D for D,u in W)*s**2+1e-7>=2*sum(len(x&y)==1 for x,y in combinations(I,2)))
    c=covers(I,p)
    for a,t in [(1,2.45),(3,2.45),(.5,3),(1.4,1.6)]:
        y=sum(D/max(sqrt(D),a,t*u)**2 for D,u in W)
        if c==1:test(y<1.00000001)
        if c==2:
            B=b*b*lam
            z=max(min(3,6/t**2),1+2*p*p*lam/t/a,
                  min(2+2*(B/a)**2,4*B/t/a+4*(B/a)**2))
            test(y<=z+1e-7)
        if c==3:test(y<=(3*p*p*lam/a)**2+1e-7)
        if c>3:test(len(I)<=p**4*comb(n,p-4))
    return c

def systems():
    # Every orientation of the complement pairs of triples on six points.
    V=set(range(6))
    P=[A for A in sets(V,3) if 0 in A]
    z=Counter()
    for bits in range(1024):
        G=[A if bits>>i&1 else V-A for i,A in enumerate(P)]
        z[records(G,8,3)]+=1
    for p in range(3,9):
        n=3*p+2
        for j in range(250):
            H=set()
            for i in range(70):
                A=frozenset(rng.sample(range(n-2),p))
                if all(A&T for T in H):H.add(A)
            z[records(H,n,p)]+=1
    print("intersecting systems by cover (4 includes larger)",sorted(z.items()))

def family(n,k):
    V=set(range(n))
    pool=sets(V,k)
    rng.shuffle(pool)
    if rng.randrange(2):
        pool.sort(key=lambda a:0 not in a or rng.random()<.3)
    H=[];known=set()
    for A in pool:
        U={A|B for B in H if not A&B}
        if known&U:continue
        known.update(U)
        H.append(A)
    return H

def sample(n,k,H):
    V=set(range(n));b=k-2;p=k-1
    pairs=sets(V,2)
    s=comb(n,b)/n
    cols={C:{A-C for A in H if C<=A} for C in pairs}
    weights={C:rng.randint(1,9) for C in pairs}
    sums=Counter()
    terms=0
    for C,Z in cols.items():
        d=len(Z)
        for A,B in combinations(Z,2):
            if not A&B:sums[frozenset([A,B])]+=weights[C]
        terms+=disjoint(Z)*weights[C]**2
        if d:
            D=disjoint(Z)
            deg=Counter(i for A in Z for i in A)
            U=max(deg.values())
            L=max(Counter(P for A in Z for P in sets(A,2)).values())
            x=sum(m*m for m in deg.values())
            test(x*x<=U*x*d+L*(b*b*d*d-x)*d)
            test(D>=d*d-x)
    for C in pairs:
        y,z=C
        I={A-{y} for A in H if y in A}&{A-{z} for A in H if z in A}
        for w in V-C:
            r=disjoint([A-{w} for A in I if w in A])
            terms+=2*weights[frozenset([y,w])]*weights[frozenset([z,w])]*r
    test(terms==2*sum(x*x for x in sums.values()))
    test((2*sum(sums.values()))**2<=comb(n,b)*comb(n-b,b)*terms)
    for step in range(12):
        x=rng.randrange(n)
        B=frozenset(rng.sample(sorted(V-{x}),b))
        T=B|{x}
        W=set().union(*(A-T for A in H if T<=A))
        U=V-T-W
        w=len(W);u=len(U)
        stars={A-{x} for A in H if x in A}
        H0=[A for A in H if not A&T]
        test(sum(len(A&U) for A in H0)<=
             sum(F(j*comb(u,j)*comb(w,p-j),k-j) for j in range(1,k))+
             k*sum(A<=U for A in H0))
        Dt=comb(u,k-3)+sum(F(comb(u,k-3-i)*comb(w,i-1),i) for i in range(1,k-2))
        test(max(Counter(J for A in H0 for J in sets(A,3)).values(),default=0)<=Dt)
        seen=set();cnt=Counter();good=0
        for a in W:
            G=[A-{a} for A in H0 if a in A]
            test(not seen.intersection(G))
            seen.update(G)
            link=stars.intersection(G)
            good+=len(link)
            test(all(A&D for A,D in combinations(link,2)))
            if not link:continue
            centres=set.intersection(*map(set,link))
            if not centres:
                test(len(link)<=p*p*Dt)
                continue
            j=rng.choice(sorted(centres))
            Z=[A-{j} for A in link]
            test(len(Z)*(len(Z)-b*Dt)<=disjoint(Z))
            for A,D in combinations(Z,2):
                if A&D:continue
                cnt[frozenset([A,D])]+=1
                test(sum((A|{i}) in stars and (D|{i}) in stars for i in V-T-A-D)<=2)
        test(max(cnt.values(),default=0)<=2)
        R=comb(n-p,b);present=sum(not B&A for A in stars)
        Q=min(R*comb(n-p-b,b),R**2-(p*p*present**2/(n-p)-2*R**2)/(n-p))
        test(2*len(cnt)<=Q+1e-8)
        D=w*b*Dt;A=w*p*p*Dt;Z=2*w*Q
        test(good<=1e-7+(A+Z/(4*(A-D)) if Z<4*(A-D)**2 else D+sqrt(Z)))
        test(len(seen)-good<=comb(n-p,p)-present)

def numeric():
    # Check discrete chords and both first-moment lower bounds
    for k in range(4,10):
        p=k-1
        for n in range(2*k+1,200):
            N=n-p
            q=[F(comb(N+1,k)-comb(N-w,k),w+1)+comb(N-w,p) for w in range(N+1)]
            test(all(a>=b and a+c>=2*b for a,b,c in zip(q,q[1:],q[2:])))
            for w in [1,N-1,N,rng.randrange(N)]:
                y=F(N-w,N)
                test(q[w]<=comb(N,p)*(sum(y**j for j in range(k))/k+y**p+F(p,2*N)))
    for i in range(30000):
        u=rng.uniform(.5,3);H=rng.uniform(.1,4)
        c=rng.uniform(.6,1)
        a=rng.uniform(1,5);A=max(a,2.45*u)
        d=rng.uniform(0,15)
        D=max(0,c*c*d*d-H*d)+rng.random()
        g=1/max(A,sqrt(D))
        J=rng.uniform(.1,a)
        B=A*A/(A-J/2)
        L=max((H+sqrt(H*H+4*c*c*a*a))/(2*c)-a+J/2,
              H/c+max(B*c-H,0)**2/(4*B*c*c))
        test(D*g*(1-J*g/2)>=c*d-L-1e-8)
        test(D*g>=c*d-(c*A+H)**2/(4*A*c*c)-1e-8)
    print("chord ranks 4..9 through 199, loss tests 30000")
if __name__=="__main__":
    numeric()
    systems()
    for k in [4,5,6]:
        for i in range(80):
            n=2*k+1+i%3
            sample(n,k,family(n,k))
    print("weighted identities 240, restricted families 2880")
