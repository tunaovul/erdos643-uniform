"""Drives the range checks of verify643b.py, see there. Written by GPT-6.3 Astra (OpenAI)."""
from verify643b import *

def req(x,*a):
    if not x:raise ArithmeticError(a)

@cache
def first_high(k,c):
    loss=F(1)
    for h in range(2,(k+1)//2):
        loss+=F(2*h*C(k-1,h-1),C(c+h-1,c))
        if (k-loss)*C(c+h-1,c)<=k-1:return h
    return (k+1)//2

def fast(k,a,b):
    # n in [a,b], m>=w_2, v<=b-1
    R=ratio(k,a,b)
    if R>=1:return False
    B=C(b-1,k)
    f=C(2*k-1,k)
    Q=B//(f*(1-R))
    c=a-2*k
    h=first_high(k,c)
    q=max(C(c+h-1,c),c+1)+(a-1)//k
    # intersection bound from point degrees
    h0=ceil(F(q*k*k-(b-1)*k,(b-1)*(q-1)))
    h=max(h,h0)
    q=max(q,C(c+h-1,c)+(a-1)//k)
    if q>Q:return True
    # For j<=floor((k-1)/2), C(v,j)/C(k,j)<=q/2?
    j=(k-1)//2
    r=F((b-k)*C(a-1,k-1),k*C(a-1-k,k-1))
    if 2*C(b-1,j)<=q*C(k,j):
        # normalization by D. D/w_h increases with n
        # find largest h with w_h/D <= R_union
        d=C(b-k-1,k-1)
        lo,hi=1,k
        while hi-lo>1:
            mid=(lo+hi)//2
            if C(b-2*k+mid-1,b-2*k)*f*(1-R)<=d*r:lo=mid
            else:hi=mid
        if C(2*k-2-lo,k-1-lo)>2*(k+1)*r:return True
    return False

def middle(k,a,b):
    if fast(k,a,b):return 1
    if b-a<=max(1,a//k):
        err=block(k,a,b)
        req(err is None,k,a,b,err)
        return 1
    m=(a+b)//2
    return middle(k,a,m)+middle(k,m+1,b)

def local_large(k,v,eps,global_case=False):
    p=k-1
    c=v+1-2*k
    req(first_high(k,c)>=5,k)
    z=F(1,C(c+4,4))
    A=F(2*p,c+1)
    D=0
    for h in range(k-1,2,-1):
        D=F(2*C(k-1,h-1),C(c+h-1,c))+(k-h)*D
        if h==4:D4=D
    loss=2*v*(D+z+(k-2)**2*(z+D4))
    if k<=12:
        X=v*(D+z)
        Y=v*(k-2)**2*(D4+z)
        rem=1-max(X,Y)
        req(rem>0 and rem*(rem-X-Y)>4*v*A*A/p,k,v)
        for n in range(v+1,isqrt(k*k*C(2*k,k)//2)+1):
            Q=(n-1)//k+eps*C(n-1,k-1)//1
            req(not possible(k,n,1,Q,k-1),k,n)
        return
    alpha=F(499 if global_case else 460,1000)
    Y=eps/(alpha**2-eps)
    req(F(1,2)*(1-F(k*(k-2),v-k+1))>=alpha,k)
    if global_case:
        req(Y<alpha and F(12,100)*(alpha-F(6,100))>eps,k)
        Y=min(Y,F(12,100))
    mult=F(23,10) if global_case else F(5,2)
    req(alpha-Y/2>=1/mult,k)
    t=mult*eps/p
    req(mult/(1-t-F(k-2,v))+F(7,2)*k*mult*t**(k-2)<3,k)
    rem=1-F(3,p*p)-loss
    req(rem>0 and rem**2>2*v*A*A/p*(2+t*v),k,v,float(rem),float(2*v*A*A/p*(2+t*v)))

def eps(k):
    if k==9:return F(2,100)
    if k==10:return F(7,1000)
    if k==11:return F(4,1000)
    if k==12:return F(2,1000)
    return F(1,1000)

def bridge(k,a,b):
    R=ratio(k,a,b)
    P=F(b-k,k*C(2*k-1,k))
    if R+2*P*F(C(a-1,k-1),C(a-k-1,k-1))<=1 and 2*P<=eps(k):return
    H=R*F(C(a-k-1,k-1),C(a-1,k-1))
    if H<=eps(k):return
    if H<1:
        t=min(eps(k)*(1-eps(k)),H*(1-H))
        if t>P and (t-P)**2*(1-H)>t*t*F(k-1,a-1-k):return
    if a==b:
        allow=eps(k)*C(a-1,k-1)//1
        if single(k,a,allow)>(a-1)//k+allow:return a
        return
    m=(a+b)//2
    return bridge(k,a,m) or bridge(k,m+1,b)

def verify(lo=4,hi=300):
    counts=0
    for k in range(lo,hi):
        if k>=9:
            v={9:530,10:680,11:820,12:1000}.get(k,k**3)
            local_large(k,v,eps(k))
            z=isqrt(k*k*C(2*k,k)//2) if k<32 else (4*k**7+4)//5
            if k>=32:local_large(k,z-1,F(33,20*k),True)
            end=bridge(k,v+1,z)
            req(not end,k,end)
        else:
            v=(0,0,0,0,23,38,81,160,278)[k]
            end=None
        if k>=42:counts+=middle(k,3*k+1,v)
        else:
            cnt=block(k,3*k+1 if k>=6 else 2*k+1,v)
            req(cnt is None,k,cnt)
        if k<=12:print(k,v if k<9 else z,flush=True)
    print('verified',lo,'through',hi-1,'middle blocks',counts)

if __name__=='__main__':
    import sys
    verify(*map(int,sys.argv[1:]))
