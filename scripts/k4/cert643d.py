from fractions import Fraction as F
from math import comb as C, isqrt
from functools import lru_cache
def check(test,*info):
 if not test:raise ArithmeticError(*info)
def sq(x):
 return F(isqrt(int(x*10**12)),10**6)
def ff(k,n,a):
 # lower bound on excess sum when a large
 p=k-1;v=n-1;N=n-p
 y=1-a
 f=1-sum(y**j for j in range(k))/F(k)-y**p
 h=F(C(N,p),C(v,p))
 return (1-F(p*p,v)-h)+h*(f-F(p,2*N))
def cap(k,n,z):
 l=0;r=10**5
 while l+1<r:
  m=(l+r)//2
  if ff(k,n,F(m,10**5))>=z:r=m
  else:l=m
 return F(r,10**5)
def deg(k,n,d,hi):
 p=k-1
 for i in range(100):
  l=max(d,F(i,100));r=min(hi,F(i+1,100))
  if r<=l:continue
  h=ff(k,n,F(1))-r
  if h<=0:return i
  check(h>0)
  for z in (l,r):
   j=F(p-1,n-1)*(1-z)/h
   # z is excess
   if j>=z or ff(k,n,(z-j)/(1-j))<=z:return i
 return True
def loc(k,n,t,j):
 # |U|/v<= t via lower bound on missing using cap j
 p=k-1;v=n-1;b=k-2
 a=F(C(v-1-k,b),2*C(v-1,b))
 y=sum(min(i,j)*C(p,i)*t**i*(1-t)**(p-i) for i in range(p+1))
 low=(y-(1-a)*p*t)/j
 # thin the set of heavy vertices to expected size tv
 L=1/(1-t-F(b,v))+k*t**b+F(v,C(v,p))
 return low,a*p-L
def match(k,n,e,a,t,D,full=False):
 p=k-1;b=k-2;v=n-1
 T=ff(k,n,F(1))
 if full:
  # uniform e sum
  u=b*cap(k,n,p*e);ex=0
  lam=F(b*(b-1),v)*cap(k,n,p*e)
 else:
  u=min(b,b*(cap(k,n,e)+F(p-3,n-3)/(T-e)))
  ex=F(2*b,n)/(T-e)
  lam=F(b*(b-1),v)
 V=b*b*lam/D;h=max(0,D-u+lam)**2/(4*D)-lam
 if V>=1:return [-1]
 c=sq(1-V)
 def loss(u):
  H=u+h;A=max(a,t*u)
  check(H>0 and t*c>1 and h<=(t*c-1)*a/t)
  return max(H/c,(A*c+H)**2/(4*A*c*c))
 L=loss(u)
 if u<b:L+=ex*(loss(b)-loss(u))/(b-u)
 I=F(k*(n-b)*(n-b-1),n*v)
 Y=max(1,min(3,6/t**2),1+2*p*p*lam/t/a, min(2+2*(b*b*lam/a)**2,4*b*b*lam/t/a+(2*b*b*lam/a)**2),(3*p*p*lam/a)**2)
 check(F(p**4*b*(b-1)*(b-2),v*(n-2))<a)
 rhs=sq(F(2*n,v)*(1+2*Y))+F(1,10**6)
 return I*c-L-rhs,u,lam,c,L,Y

def cross(k,n,e,hi):
 # exclude e_x in [e,hi-p/v] by B
 p=k-1;v=n-1;S=C(v,p);M=S+v//k;L=C(v-1,k-2);T=k*M-n*L
 B=C(v-2,p);rho=F(p,v-k)
 K=C(v,k);P=F(K,C(2*k-1,k))
 def fails(l,r):
  # l,r fractions of star
  x=M-l*S;y=M-r*S
  G=(T-l*S+L)*(n*(r*S-L)-T)/v
  if n*(r*S-L)<T:return True
  diff=l-P/y-(1-rho)*G/(4*B*y)
  if diff>0 and diff**2>rho**3*r:return True
  if r-l<F(1,10**5):return False
  return fails(l,(l+r)/2) and fails((l+r)/2,r)
 return fails(e+F(p,v),hi)
def near(k,n,t,j,hi):
 low,diff=loc(k,n,t,j)
 check(low>1-hi and diff>0,k,n,'near')
 # C few, bound max over lambda by max(Y,Z)+sqrt(8v)/(c+1)
 p=k-1;v=n-1;b=k-2;c=n-2*k
 A=F(1)
 w=lambda h:C(c+h-1,h-1)
 for h in range(2,k-1):
  if 2*h<k:
   A+=F(2*h*C(p,h-1),w(h))
   check((k-A)*w(h)>p)
   continue
  D=F(2*(p//(k-h)),w(h))
  for i in range(h-1,2,-1):
   j=max(0,i+h-k)
   D=F(2*(C(p,j)//C(i-1,j)),w(i))+(k-i)*D
  Y=p*v*(D+(F(1,w(h)) if h>3 else 0))
  check(Y<1 and (1-Y)**2>F(8*v,(c+1)**2),k,n,h,float(Y))
def ranges():
 for k,n,m,e,hi,t,j,a,d,full in [
  (6,129,164,50,76,42,3,3,3,1),
  (6,165,199,80,76,42,3,3,3,1),
  (6,200,229,100,76,42,3,3,3,1),
  (6,230,309,170,72,46,3,4,4,0),
  (6,310,409,280,70,47,3,4,4,0),
  (6,410,0,340,69,48,3,4,4,0),
  (7,290,509,50,70,54,4,4,5,1),
  (7,510,0,260,68,56,4,5,6,0),
  (8,642,0,220,66,62,5,5,6,0),
  (9,1404,0,200,65,68,6,5,6,0)]:
  e=F(e,1000);hi=F(hi,100);t=F(t,100)
  near(k,n,t,j,hi)
  if m:
   for N in range(n,m+1):check(cross(k,N,e,hi),k,N,'cross')
  else:check(deg(k,n,e,hi) is True,k,n,'deg')
  R=match(k,n,e,F(a),F('2.45'),F(d),full)[0]
  check(R>0,k,n,'match')
  print(k,n,m or 'inf',R*10**6//1)

def exactcap(k,n,z):
 p=k-1;N=n-p;v=n-1
 def fn(w):
  return 1-F(p*p,v)-F(C(N+1,k)-C(N-w,k)+(w+1)*C(N-w,p),(w+1)*C(v,p))
 l=0;r=N
 if fn(r)<=z:return F(1),fn(r)
 while l+1<r:
  m=(l+r)//2
  if fn(m)>z:r=m
  else:l=m
 return (l+(z-fn(l))/(fn(r)-fn(l)))/N,fn(N)
def sharp(k,n,e,a,J,D,full=False,tail=False,t=F('2.45')):
 p=k-1;b=k-2;v=n-1
 T=ff(k,n,F(1))
 if tail:
  c0=cap(k,n,e)
  c1=F(1)
  u0=b;lam=F(b*(b-1),v)
 else:
  c0,T=exactcap(k,n,e)
  c1=exactcap(k,n,p*e)[0]
  u0=F(b*(n-b)*(n-b-1),v*(n-2))
  lam=F(b*(b-1)*(n-b)*(n-b-1),v*(n-2)*(n-3))
 lam=lam*c1 if k>4 else lam
 if full:
  u=u0*c1;ex=0
 else:
  if T<=e:return [-2]
  u=u0*min(c1,c0+(1-c0)*F(p-3,n-3)/(T-e))
  ex=F(2*u0,n)*(1-c0)/(T-e)
 top=u0*c1
 V=b*b*lam/D;h=max(0,D-u+lam)**2/(4*D)-lam
 if V>=1:return [-1]
 c=sq(1-V)
 check(h+u>0 and J<=a)
 def loss(u):
  H=u+h;A=max(a,t*u)
  B=A*A/(A-J/2)
  R=(H+sq(H**2+4*c*c*a*a)+F(1,10**6))/(2*c)-a+J/2
  return max(R,H/c+max(B*c-H,0)**2/(4*B*c*c))
 L=loss(u)
 if u<top:L+=min(ex/(top-u),1)*(loss(top)-loss(u))
 I=F(k*(n-b)*(n-b-1),n*v)
 Y=max(1,min(3,6/t**2),1+2*p*p*lam/t/a, min(2+2*(b*b*lam/a)**2,4*b*b*lam/t/a+(2*b*b*lam/a)**2),(3*p*p*lam/a)**2,(F(p**4*b*(b-1)*(b-2),v*(n-2))/a)**2)
 rhs=Y*J+(1 if tail else F(n*C(n-b,b),v*C(n,b)))/J
 return I*c-L-rhs,u,lam,c,L,Y

def Wdata(k,n,w,z=0):
 v=n-1;p=k-1;b=k-2;N=n-p;S=C(v,p);u=N-w
 cost=sum(F(i*C(u,i)*C(w,p-i),k-i) for i in range(1,k))+k*(C(u,k) if u<2*k else C(u-1,p)+(u-1)//k)
 D=C(u,k-3)+sum(F(C(u,k-3-i)*C(w,i-1),i) for i in range(1,k-2))
 R=C(N,b)
 # bounds for good incidences
 U=w*p*p*D;V=w*b*D
 T=2*w*R*C(N-b,b)
 if z:
  H=max(0,C(N,p)-(1-z)*S)
  T=min(T,2*w*(R**2-(F(p*p*H**2,N)-2*R**2)/N))
 g=U+T/(4*(U-V)) if T<4*(U-V)**2 else isqrt(int(T))+1+V
 return (cost+g-k*(v//k))/S+F(C(b,2)*p*(p-1),v*(v-1))
def Wcheck(k,n,l,r,data,ratios=(4,6,8,10,12,15,20),mu=1):
 # l<=z<=r
 # y=E k hit+ (k-1) missing incidence
 p=k-1;b=k-2;v=n-1
 B=F(p*p*b,v)
 A=F(k*b,v)*(mu-l+F(v,C(v,p)))
 for i in ratios:
  t=F(i,20)
  E=A+t*B*(1-l)
  # prove x<l+L(observed-E) all, nonneg L
  m=F(0);M=F(1000)
  for x,h in data:
   y=p*(1-r)-h
   y=max(0,y*t,y-(1-t)*B)-E
   if y==0:
    if x>=l:M=0;break
   elif y>0:
    if x>=l:m=max(m,(x-l)/y)
   else:M=min(M,(x-l)/y)
   if m>=M:break
  if m<M:return True
 return False
def bridge(k,n,l,r,data,depth=0,mu=1):
 if Wcheck(k,n,l,r,data,mu=mu):return
 if depth>=10 or l==r:raise ArithmeticError('bridge',k,n,float(l),float(r))
 bridge(k,n,l,(l+r)/2,data,depth+1,mu)
 bridge(k,n,(l+r)/2,r,data,depth+1,mu)
def localfinite(k,n):
 # exact threshold for heavy set
 p=k-1;v=n-1;b=k-2;S=C(v,p)
 for u in range(1,v):
  need=F(u*C(v-1-k,b),2)
  up=sum(F(i*C(u,i)*C(v-u,p-i),k-i) for i in range(1,k))+k*(C(u,k) if u<2*k else C(u-1,p)+(u-1)//k)
  if up>=need:break
 m=F(0)
 for i in range(p,0,-1):
  q=min(need/i,C(u,i)*C(v-u,p-i));m+=q;need-=i*q
 return 1-F(m,S)
def finite5(n):
 k=5;v=n-1;S=C(v,4)
 hi=localfinite(5,n)
 c=n-10
 Y=F(8*v, C(c+2,2)-(v-3)//2+1)
 check(Y<1 and (1-Y)**2>F(8*v,(c+1)**2),n,'h=3')
 check(4*(c+1)-(c+1)-16>4,n)
 # if needed use W
 e=F(43,100)
 if n<124:
  lo=0;hi0=430
  while lo+1<hi0:
   j=(lo+hi0)//2
   if cross(k,n,F(j,1000),F(1,2)):hi0=j
   else:lo=j
  e=F(hi0,1000)
 gap=e+F(4,v)
 if cross(k,n,e,hi):gap=hi
 elif gap<F(1,2) and cross(k,n,e,F(1,2)):
  low=500;high=1000
  while low+1<high:
   j=(low+high)//2
   if cross(k,n,e,F(j,1000)):low=j
   else:high=j
  gap=F(low,1000)
 if gap>e+F(4,v):check(cross(k,n,e,gap))
 if gap<hi:
  data=[(F(w,n-4),Wdata(k,n,w,gap)) for w in range(n-3)]
  bridge(k,n,gap,hi,data)
 x=sharp(k,n,e,F(3),F('.9'),F(3))[0]
 check(x>0,n,'match',float(x))
 return x

def Wtail(k,n,B=F(1),steps=500):
 p=k-1;b=k-2;v=n-1
 for m in range(1,steps+1):
  x=F(m,steps); y=1-x+F(1,steps)
  h=sum(y**i for i in range(1,p+1))+k*B*y**p
  # v*C(v,k-3)/S = v*p*b/(v-p+1)/(v-p+2)
  d=x*F(v*p*b,(v-p+1)*(v-p+2))*(y**(k-3)+F(k-3,v-k+3))
  T=F(2*v*p*p,(v-p+1)**2)*x
  U=p*p*d; V=b*d
  g=U+T/(4*(U-V)) if T<4*(U-V)**2 else sq(T)+F(1,10**6)+V
  yield x,h+g+F(C(b,2)*p*(p-1),v*(v-1))

@lru_cache(None)
def coarse4(n):
 if n<=23:return C(n,4) if n<8 else C(n-1,3)+(n-1)//4
 a=F("3.6");J=F(".9");t=F("2.45");k=4;b=2;p=3;v=n-1
 u=F(2);D=u;lam=F(2,v)
 c=sq(1-b*b*lam/D)
 H=u+lam**2/8-lam
 A=t*u;B=A*A/(A-J/2)
 R=(H+sq(H**2+4*c*c*A*A)+F(1,10**6))/(2*c)-A+J/2
 L=max(R,H/c+max(B*c-H,0)**2/(4*B*c*c))
 Y=max(1,min(3,6/t**2),1+2*p*p*lam/t/a, min(2+2*(b*b*lam/a)**2,4*b*b*lam/t/a+(2*b*b*lam/a)**2),(3*p*p*lam/a)**2)
 return int(C(v,p)*(L+Y*J+1/J)/(4*c*(1-F(2,n))*(1-F(2,n-1))))
