"""Additional attempts to break the rank-four refinements and interval bounds."""
from itertools import combinations
from math import comb as C, isqrt
from fractions import Fraction as F
from random import Random
from collections import Counter
from stress643d import test,sets,disjoint
from cert643d import ff

def triples():
    # Check the 7d bound on all maximal intersecting systems on six points,
    # with one-point deletions and random subfamilies. Check star groups too.
    V=set(range(6));P=[A for A in sets(V,3) if 0 in A]
    rng=Random(6304); stats=Counter()
    for mask in range(1024):
        I=[A if mask>>j&1 else V-A for j,A in enumerate(P)]
        for L in [I]+[rng.sample(I,rng.randint(2,9)) for _ in range(8)]:
            d=max(Counter(B for A in L for B in sets(A,2)).values())
            Z=set.intersection(*map(set,L))
            if not Z:
                test(len(L)<=7*d);stats[0]+=1
            else:
                w=min(Z);G=[A-{w} for A in L]
                test(len(G)*(len(G)-2*d)<=disjoint(G))
                light=[];heavy=[]
                rng.shuffle(G)
                for A in G:
                    (light if all(A&B for B in light) else heavy).append(A)
                test(len(light)<=max(d,3))
                test(len(heavy)*(len(heavy)-2*d)<=disjoint(heavy))
                stats[1]+=1
            # directly count the cost, testing the two-cover exception bound
            for i in V:
                cross=[A for A in L if i not in A]
                if not cross or len(set.intersection(*map(set,cross)))<2:continue
                if not any(not A & set.intersection(*map(set,cross)) for A in L):continue
                side=[A-{i} for A in L if i in A]
                if len(cross)==1:test(disjoint(side)<=6*d*d)
                else:test(len(cross)<=2 and disjoint(side)<=2*d*d+4*d)
                test(sum(disjoint([A-{j} for A in L if j in A]) for j in V-{i})<=6*len(cross)*d)
                stats[2]+=1
    print("triple links, groups, cover checks",stats[0],stats[1],stats[2])

def tails():
    count=0
    for k,n0 in [(4,131),(5,56),(6,129),(7,290),(8,642),(9,1404)]:
        p=k-1;b=k-2
        for n in list(range(n0,n0+300))+[n0*2**i for i in range(1,21)]:
            v=n-1;N=n-p;S=C(v,p)
            test(p*(v-p+1)**2>b*v**2)
            test(C(N,p)*v>S*(v-p*p))
            test(v*v*C(v-5,2)>2*C(v,3))
            test(v*v*C(v+1,3)>(v+1)**2*C(v,3))
            # extension inequality including the stepwise count
            for w in (1,N//4,N*2//5,N*3//5,N-1,N):
                u=N-w
                exact=1-F(p*p,v)-F(C(N+1,k)-C(u,k)+(w+1)*C(u,p),S*(w+1))
                test(ff(k,n,F(w,N))<=exact)
                if k<=5:
                    U=sum(F(i*C(u,i)*C(w,p-i),k-i) for i in range(1,k))
                    test(U<=S*sum(F(u,N)**i for i in range(1,p+1)))
                    D=C(u,k-3)+sum(F(C(u,k-3-i)*C(w,i-1),i) for i in range(1,k-2))
                    test(D<=C(v,k-3)*F(u,N)**(k-3)+C(v,k-4))
                count+=1
    print("rational tail probes",count)
if __name__=="__main__":
    triples()
    tails()
