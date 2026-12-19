"""Exact certificates for 10 <= k <= 31 (large n) and 5 <= k <= 8. Written by GPT-6.3 Astra (OpenAI).

The inequalities are those of referees/reviewed_text_extension.md. Run with Python 3.9 or newer:
    python3 -B scripts/astra/verify643c.py
Expected output: scripts/expected/astra_extension.txt
"""
from fractions import Fraction as R
from math import comb as C, factorial, isqrt, prod
from verify643b import single, local, possible
from ranges643b import first_high
def check(test,*args):
    if not test: raise ArithmeticError(args)

def start(k):
    return 1+(isqrt(k*k*C(2*k,k)//2) if k>8 else [0,0,0,0,23,38,81,160,278][k])

def design(k,n):
    b=k-2
    orders=[p for p in [8,9,11,13,16,17,19,23,25,27,29,31] if p>=b]
    # all supported field orders
    if (b*orders[0]**2)*1000<=n*16:return
    seq=[True]; gap=0; last=0
    for i in range(1,100000):
        ok=any(i>=p*p and seq[i-p*p] for p in orders)
        seq.append(ok)
        if ok:last=i;gap+=1
        else:gap=0
        x=(i+1)*b-1
        if x>=n:
            check(last*b*1000>=984*x,k,x,last)
        if gap>=orders[0]**2:return
    raise ArithmeticError(k)

def locate(k,n):
    p=k-1
    loss=R(p*p,n-1)+R(p,n-p)
    f=lambda a:1-R(1)*sum((1-a)**i for i in range(k))/k-(1-a)**p
    def upper(z,a,extra):
        check(0<a<1 and f(a)>=loss+z,k,z,a,float(f(a)-loss))
        return a+(1-a)*extra/(f(1)-loss-z)
    # Chord certificates on [d,.845]. The slope is fixed on each segment.
    d=R(141,1000)
    for l,r in [(d,R(1,5)),(R(1,5),R(1,2)),(R(1,2),R(4,5)),(R(4,5),R(845,1000))]:
        m=R(p-1,n-1)
        u=m/(f(1)-loss-r-m)
        check(u>0,k)
        for z in (l,r):
            a=z-(1-z)*u
            check(upper(z,a,m)<=z,k)
            check(f(a)>loss+z,k)
    def triple(z):
        for i in range(1,501):
            a=R(i,1000)
            if f(a)>=z+loss:return upper(z,a,R(k-4,n-3))
        raise ArithmeticError(k)
    return triple(d+R(4,100)),triple(2*d+R(4,100))

def records(k,n,t,tri):
    b=k-2;p=b+1;r=R(t,b)
    q=lambda i:r*R(n,n-b)*R(C(b,i)*factorial(i),(n-b)**(i-1))
    eta=R(n,n-b*b)
    # Cover number two
    a=1+(2*p+b)*q(2)
    mass=b*b*(2*q(2)+n*q(3))
    y=max(1+b**3*q(3),2*(2*b*q(2)+b**3*q(3)))+eta*b*q(2)*mass
    vals=[tri,a,y]
    # Cover number three
    e=3*p**4*q(3)
    # if popular triples are nontrivial, <= 9p on list, max degree <= 3p
    # two popular triples must both contain the record point
    vals.append(e+max(1,eta*27*p*q(2)*(3*p*q(2))/2))
    # Cover number at least four
    vals.append(p**5*q(3))
    return max(vals),vals

def matching(k,n,verbose=False):
    b=k-2
    t=b
    design(k,n)
    P,Q=locate(k,n)
    factors=[R(n-1,n-1-(b-1)**2*i) for i in range(t)]
    a=sum(factors)/t
    check(factors[-1]*Q<1,k)
    tri=3*(1-prod(1-Q*x for x in factors))
    Y,vals=records(k,n,t,tri)
    Y0=records(k,n,t,3)[0]
    h=4 if k<=13 else (b+1)//2
    z=P*a
    tail=(k+R(1,10000))*sum((j-h)*C(t,j)*z**j*(1-z)**(t-j) for j in range(h+1,t+1))/P
    check(R(n-1,C(n-1,k-1))<R(1,10000),k)
    bad=R(50,n)*(t-h+3) # pay full tri even on exceptional point pairs
    initial=k*R(984,1000)*R((n-k+2)*(n-k+1),n*(n-1))
    x=R(2*n,n-1)
    chains=R(t*(b-1)*(t-1)**2,n-1)
    margin=initial-x-chains-Y-h-tail-bad
    if verbose:print(k,'P Q Y0 Ylist, tail margin',float(P),float(Q),float(Y0),*[round(float(v),5) for v in vals+[tail,margin]])
    check(margin>0,k,'matching',float(margin))
    return margin

def local_check(k,n):
    p=k-1;v=n-1;c=n-2*k
    check(first_high(k,c)>=5,k)
    a=R(1,2)*(1-R(k*(k-2),v-k+1))
    cap=R(62,100)
    g=lambda y:1-(1-y/p)**p-(1-a)*y
    for y in (cap,cap+R(p,v)):
        check(g(y)>R(155,1000),k,y,float(g(y)))
    s=cap/g(cap)
    u=cap/p
    loss=s/p/k*(1/(1-u)+R(p*v,v-p+1))+s/p*u**(p-1)
    z=R(1,C(c+4,4))
    D=0
    for i in range(k-1,2,-1):
        D=R(2*C(k-1,i-1),C(c+i-1,c))+(k-i)*D
    X=v*(D+z)
    H=(k*(1-loss)-1)/p-p*X
    check(H>0 and H**2>R(8*v,(c+1)**2),k,'local')

def few(k,n,h):
    v=n-1;p=k-1;c=n-2*k;b=k-2
    w=lambda i:C(c+i-1,i-1)
    if k==5:
        check(h==3)
        D=R(2,w(h)-(v-h)//(k-h)+1)
    else:
        D=R(2*(p//(k-h)),w(h))
    for i in range(h-1,2,-1):
        j=max(0,i+h-k)
        packing=C(p,j)//C(i-1,j)
        D=R(2*packing,w(i))+(k-i)*D
    X=v*(D+(R(1,w(h)) if h>3 else 0))
    y=p*X;z=2*b*X/p
    return y+R(2*v,p*p)*R(2*p,c+1)**2/(4*(y-z))

def small(k):
    n=start(k)
    end=next(i for i in range(n,isqrt(k*k*C(2*k,k)//2)+2) if 2*single(k,i)>C(i-1,k-1))
    check(end==(0,0,0,0,24,56,129,290,642)[k],k)
    Q=single(k,n)
    check(Q==(0,0,0,0,1480,4471,733653,276445347,125022282141)[k],k)
    check(not local(k,n,n,Q),k)
    worst=R(0)
    for i in range(n,end):
        check(not possible(k,i,1,single(k,i),k-1),k,i)
        h0=first_high(k,i-2*k)
        check(h0>=3,k,i)
        for h in range(h0,k-1):
            worst=max(worst,few(k,i,h))
    check(worst<1,k)
    return end,worst

def verify():
    for k in range(4,9):
        end,worst=small(k)
        print(k,'first unclosed',end,'upper thousandths',-((-1000*worst)//1))
    for k in range(8,32):
        b=k-2
        check((k+1)*sum(C(b,i)*R(62,100)**(b-i-1)*R(38,100)**i for i in range(5))>R(214,1000))
    for k,n,h in [(7,290,2),(8,642,2),(9,1404,3)]:
        b=k-2
        entry=R((k-1)**5*n*b*(b-1)*(b-2),(n-b)**3)
        check(entry+2+R(b*(b-1)**3,n-1)+h>k,k)
    margins=[]
    for k in range(9,32):
        n=start(k)
        check(single(k,n)*2>C(n-1,k-1),k)
        if k>=10:
            local_check(k,n)
            margins.append(matching(k,n))
    check(min(margins)>R(39,1000))
    print('10..31 all n, minimum matching margin > 0.039')

if __name__=='__main__':verify()
