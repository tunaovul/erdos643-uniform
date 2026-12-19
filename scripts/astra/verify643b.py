"""Exact certificates for 4 <= k < 300. Written by GPT-6.3 Astra (OpenAI).

The inequalities are those of referees/reviewed_text.md. They include the tests that are only needed
for k <= 31 and are not proved in PROOF.md. Run with Python 3.9 or newer:
    python3 -B scripts/astra/verify643b.py
Expected output: scripts/expected/astra_main.txt
"""
from math import comb as C, isqrt
from fractions import Fraction as F
from functools import cache

def J(a,b):
    i,j=divmod(a,b)
    return b*C(i,2)+j*i

def ceil(x):return -(-x//1)

def single(k,n,allow=0):
    v=n-1
    r=v//k
    S=C(v,k-1)
    M=S+r
    N=C(n,k)
    B=C(n-2,k-1)
    D=C(v-k,k-1)
    V=M-F(M*M,N)
    L=C(n-2,k-2)+r-(v-1)//k
    E=(2*C(n,2*k)-F(D*M*r,S))/(D-C(v-k-2,k-3))
    Q=M-ceil(F(k*M,n))
    # degree mass above L, and minimum required sum of squares above L
    t=k*M-n*L
    target=F(t*t,n)+B*(V-E)
    if target>0:
        lo,hi=0,M-L
        while hi-lo>1:
            z=(lo+hi)//2
            if (t//z)*z*z+(t%z)**2<target:lo=z
            else:hi=z
        Q=min(Q,M-L-hi)
    while Q>r+1:
        H=1-F(k*Q,B)
        if H>0 and (2*Q-r)*H>E:Q=(r+E/H)//2
        elif D>Q-r and Q*(D-Q+r)>C(v,2*k-1):
            Q=C(v,2*k-1)//(D-Q+r)
        else:break
    # Bound the cross pairs by the second singular value.
    if Q>r+max(1,allow) and n>=3*k:
        L0=C(v,k)
        B1=C(v-2,k-1)
        rho=F(k-1,v-k)
        W=C(v,2*k-1)
        total=k*M-n*L
        def forbidden(l,t):
            x=(S-t+r)*D*l-S*W
            if x<=0:return False
            rhs=F((k-1)*(L0-l)*(S-l+r)*(t-r)*S*(D*l)**2,(v-k)*t*L0)
            if x*x>rhs:return True
            cap=M-l-L
            # sum of squares off x, centred within the v points
            G=F((total-(M-t-L))*(n*cap-total),v)
            diff=x-(1-rho)*D*G*S/4/B1
            return diff>0 and diff*diff>rhs*rho*rho
        parts=[(r+1+max(1,allow),Q)]
        Q=r+max(1,allow)
        while parts:
            l,t=parts.pop()
            if forbidden(l,t):continue
            if not forbidden(t,t):
                Q=t
                break
            mid=(l+t)//2
            parts.extend([(l,mid),(mid+1,t)])
    return Q

def ratio(k,a,b):
    S=C(a-1,k-1)
    D=C(a-k-1,k-1)
    gap=D-C(a-k-3,k-3)
    return F(b+k,D)+F(2*b*(b-k)*S,k*k*C(2*k,k)*gap)

@cache
def pack(k,h,u):
    z=C(u,k)
    for j in range(h+1,min(k,u-k+h+1)+1):
        size=sum(C(2*j-h-1,i)*C(u-2*j+h+1,k-i)
                 for i in range(j,min(2*j-h-1,k)+1))
        z=min(z,C(u,k)//size)
    if k*k>u*h:z=min(z,u*(k-h)//(k*k-u*h))
    return z

def shadow(k,v,h,m,Q,stop):
    # Upper bound on the size of H inside u points, k <= u <= 2k-1
    R={u:min(Q,pack(k,h,u)) for u in range(k,2*k)}
    for u in range(k,2*k):
        terms=[]
        for s in range(2*k-1-u,min(h-1,v-u)+1):
            terms.append((s,C(v-u,s),C(u-k,k-1-s),C(u,2*k-1-s),R[u-k+1+s],R[2*k-1-s]))
        def fails(j):
            T=0
            p=C(j,2)
            y=max((2*k-u)*p*u,j*k*(j*k-u)//2)
            g,r=divmod(y,p*u)
            for s,a,b,c,e,d in terms:
                col=u-2*k+1+s
                row=u-2*k+g
                if row<col-1 and j*b<=c:continue
                z=p*u*C(row,col)+(r*C(row,col-1) if col else 0)
                loss=max(j*b-c,(2*z+u*d-1)//(u*d))
                T+=a*((loss+e-1)//e)
                if T>m:return True
            return False
        if u==2*k-1:return stop>=R[u] or fails(max(2,stop+1))
        lo,hi=1,R[u]+1
        while hi-lo>1:
            j=(lo+hi)//2
            if fails(j):hi=j
            else:lo=j
        R[u]=lo

def possible(k,n,l,t,h):
    # maximum missing degree forced by an h-intersection
    v=n-1
    r=v//k
    D=C(v-k,k-1)
    D1=C(v-k-1,k-2)
    w=C(n-2*k+h-1,n-2*k)
    i=(w+1)//2
    if i>t-r:return False
    upper=C(v-1,2*k-2)
    if D-(t-r)<D1:return True
    extra=r-(v-1)//k
    def lower(x):
        d=x+extra
        return d*(D-t+r+x)+max(0,l-d)*max(0,D1-x)
    if k==4:
        return any(lower(x)<=upper for x in range(i,t-r+1))
    return i*(D-t+r+i)<=upper

def local(k,a,b,Q):
    v=b-1
    r=(a-1)//k
    c=a-2*k
    if Q<=r+1:return True
    w=lambda h:C(c+h-1,c)
    h=2
    loss=F(1)
    while 2*h<k:
        loss+=F(2*h*C(k-1,h-1),w(h))
        if (k-loss)*w(h)<=k-1:break
        h+=1
    l=w(h)+r
    if l>Q:return True
    # For all q >= l, Z lower bounds 2 times the outside pair count divided by q^2.
    terms=[(C(c-1,j-1)*C(k,j),C(k,j),C(v,j)) for j in range(1,min(k,c)+1)]
    def segment(l,t,depth):
        h=k-1
        while h>1 and r+w(h)>t:h-=1
        if a==b:
            while h>1 and not possible(k,a,l,t,h):h-=1
        if h<2:return True
        d=min(t,pack(k,h,2*k-1))
        Z=sum(f*max(0,F(i,u)-F(1,l)) for f,i,u in terms)
        if Z*t>d*(t-r):return True
        # A second lower bound, using balanced intersection sizes
        p=C(l,2)
        j,s=divmod(J(l*k,v),p)
        W=p*w(j)+s*C(c+j-1,c-1)
        Z=max(Z,F(2*W,t*t),F(2*sum((f//i)*J(l*i,u) for f,i,u in terms),t*t))
        if h==2:
            goods=J((k-1)*l+r,v)
            Z=max(Z,F(2*(J(l*k,v)+(c-1)*((goods+1)//2)),t*t))
        top=F(t-r,t)
        mass=(k-1)*max(0,l-v//k)
        off=2*J(mass,v)+mass
        top=F(t*(t-r)-ceil(F(off,k-1)),t*t)
        if top<=0 and Z>0:return True
        if top<=0:return False
        if h==2 and Z>2*top+F((t-r)*(t-r-1),t*t):return True
        stop=ceil(Z/top)-1
        if stop>=d:return True
        if a==b and l>pack(k,h,v):return True
        if depth and stop>=1 and shadow(k,a-1,h,t-r,t,stop):return True
        if l==t or depth==0:return False
        mid=isqrt(l*t)
        return segment(l,mid,depth-1) and segment(mid+1,t,depth-1)
    return segment(l,Q,22 if a==b else 2)

def block(k,a,b):
    R=ratio(k,a,b)
    if R<1:
        Q=C(b-1,k)//(C(2*k-1,k)*(1-R))
        if local(k,a,b,Q):return None
    if a==b:
        Q=single(k,a)
        if local(k,a,b,Q):return None
        return a,Q
    mid=(a+b)//2
    return block(k,a,mid) or block(k,mid+1,b)

if __name__=='__main__':
    from ranges643b import verify
    verify()
