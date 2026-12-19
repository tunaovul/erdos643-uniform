"""Large n for k = 7, 8, 9. All decimals are parsed as fractions. Written by GPT-6.3 Astra (OpenAI).

The inequalities are those of the section on restarting in referees/reviewed_text_extension.md.
    python3 -B scripts/astra/ends643c.py
Expected output: scripts/expected/astra_restart.txt
"""
from verify643c import R,C,prod,check,records,first_high

def initial(k,n):
    b=k-2
    order={7:5,8:7,9:7}[k]
    return k*(1-R(b*order**2,n))*R((n-k+2)*(n-k+1),n*(n-1))
def budget(k,n):
    b=k-2
    return R(2*n+b*(b-1)**3,n-1)
def coarse(k,n):
    t=k-2
    return (t+budget(k,n)+records(k,n,t,3)[0])/initial(k,n)
def stage(k,n,mu,B,d,hi,eps,h,J,cut,show=False):
    mu,B,d,hi,eps,cut=map(R,(mu,B,d,hi,eps,cut))
    b=t=k-2;p=k-1
    # msize in [mu,mu+1/10^6] times S
    K=k*(mu+R(1,10**6))
    L=R(p,n-p)+(R(7,2)-B)*R(1,(8 if k==7 else 3))**p
    f=lambda a:mu-sum((1-a)**i for i in range(k))*R(1,k)-B*(1-a)**p
    def inv(z):
        a=0;v=10000
        while a+1<v:
            m=(a+v)//2
            if f(R(m,10000))>=L+z:v=m
            else:a=m
        return R(v,10000)
    j=K*R(p-1,n-1)
    # z point degree
    pts=sorted(set([d,hi]+[R(i,100) for i in range(100) if d<R(i,100)<hi]))
    for l,r in zip(pts,pts[1:]):
        u=j/(f(R(1))-L-r-j)
        check(u>0,k,n,'denominator',r)
        for z in (l,r):
            a=z-(1-z)*u
            check(0<a and f(a)>L+z,k,'degree',float(z),float(a),float(f(a)-L-z))
    def tr(z):
        a=inv(z)
        check(f(a)>=L+z,k,z)
        return a+(1-a)*K*R(k-4,n-3)/(f(R(1))-L-z)
    P=tr(d+eps)
    Q=tr(2*d+eps)
    fac=R(n-1,n-1-(b-1)**2*(t-1))
    check(P*fac<1)
    def g(x):return sum((i-h)*C(t,i)*(x*fac)**i*(1-x*fac)**(t-i) for i in range(h+1,t+1))/x
    bad=2*K/(n*eps)
    Y0=records(k,n,t,3)[0]
    if k<=9:
        s=R(n-1,n-1-(b-1)*(1+(2*t-1)*(b-1)))
        check(Q*s<1)
        tri=3*((1-(1-Q*s)**t)**2+R((t*(b-1)+1)**2,n-1))
        Y=records(k,n,t,tri)[0]
    else:Y=Y0
    # truncate top J proportions
    loss=R(C(J,2)*(b-1),n-1)
    if J:
        check(0<cut<P)
        W=max(g(P)+b*g(cut),R(t-h)/(J*cut-loss))
        check(J*cut>loss)
        excess=W*K/b+loss*g(P)
    else:excess=K*g(P)
    slack=mu*initial(k,n)-budget(k,n)-Y-h-excess-bad*(t-h+max(0,Y0-Y))
    if show:print(k,n,'P,Q,Y,excess,bad,slack',*[round(float(i),5) for i in (P,Q,Y,excess,bad,slack)])
    check(slack>0,k,'stage',float(slack))
    return slack

def near(k,n,show=False):
    p=k-1;v=n-1;b=k-2;c=n-2*k
    alpha=(1-R(k*(k-2),v-k+1))/2
    a=R('.85')
    # threshold 2 on hits
    def hit(y):
        r=1-y/p
        return (2-(1-alpha)*y-2*r**p-y*r**(p-1))/2
    for y in (a,a+R(p,v)):
        check(hit(y)>R('.18'),k,'hit',float(hit(y)))
    s=a/hit(a)
    u=a/p
    loss=s/p/k*(1/(1-u)+R(p*v,v-p+1))+R(7,2)*s/p*u**(p-1)
    check(first_high(k,c)>=4,k)
    z=R(1,C(c+3,3))
    D=0
    for i in range(p,2,-1):
        D=R(2*C(p,i-1),C(c+i-1,c))+(k-i)*D
    X=v*(D+z)
    expect=(k*(1-loss)-1)/p
    if show:print(k,n,'loss remaining X',float(loss),float(expect),float(X))
    check(expect>p*X and (expect-p*X)**2>R(8*v,(c+1)**2),k,'near')

def verify():
    for k,n,B,d,eps,h,J,cut in [
        (7,1000000,'1.16','.229','.006',2,175,'.032'),
        (8,60000,'1.42','.215','.02',2,95,'.05'),
        (9,20000,'1.44','.19','.04',3,100,'.08')]:
        if k==7:
            check(coarse(7,n//64)<R('1.5'))
            stage(7,n//8,'1.16','1.5','.22',1,'.02',2,80,'.07')
        else:check(coarse(k,n//3)<R(B))
        check(R(n,C(n-1,k-1))<R(1,10**6))
        near(k,n)
        margin=stage(k,n,1,B,d,'.82',eps,h,J,cut)
        print(k,n,'margin thousandths',margin*1000//1)
if __name__=='__main__':verify()
