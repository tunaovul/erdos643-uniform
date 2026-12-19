from cert643d import *
def weak4(n,a,J,D,u,ex,tail=False):
 v=n-1;t=F('2.45'); lam=F(2,v);top=F(2) if tail else F(2*(n-3),v)
 c=sq(1-4*lam/D);h=max(0,D-u+lam)**2/(4*D)-lam
 check(0<u<top and u+h>0 and a>=J)
 def loss(x):
  H=x+h;A=max(a,t*x)
  W=A*A/(A-J/2)
  R=(H+sq(H**2+4*c*c*a*a)+F(1,10**6))/(2*c)-a+J/2
  return max(R,H/c+max(W*c-H,0)**2/(4*W*c*c))
 L=loss(u)+min(ex/(top-u),1)*(loss(top)-loss(u))
 Y=max(1,min(3,6/t**2),1+6*lam/t/a,2/t**2+16*lam/t/a,16*lam/t/a+(8*lam/a)**2,(27*lam/a)**2)
 return 4*c*(1-F(2,n))*(1-F(2,v))-L-Y*J-(1 if tail else F(n*C(n-2,2),v*C(n,2)))/J
def wdata4(n,tail=False,B=F('1.4'),steps=500,z=0):
 v=n-1;N=n-3;S=C(v,3);R=C(N,2)
 for i in range(steps if tail else N,-1,-1):
  x=F(i,steps if tail else N)
  if tail:
   y=1-x+F(1,steps)
   cost=y+y**2+(1+4*B)*y**3
   D=x*F(6*v,(v-2)*(v-1))*(y+F(1,v))
   T=x*F(18*v,(v-2)**2)
  else:
   u=N-i
   D=F(i*(u+1),S)
   T=F(2*i*R*C(N-2,2),S*S)
   if z:
    H=max(0,C(N,3)-(1-z)*S)
    T=min(T,F(2*i,S*S)*(R**2-max(0,F(9*H*H,N)-2*R**2)/N))
   cost=(F(u*C(i,2),3)+C(u,2)*i+3*C(u,3)+4*coarse4(u)-4*(v//4))/S
  U=7*D;V=D;T+=D**2
  g=U+T/(4*(U-V)) if T<4*(U-V)**2 else sq(T)+F(1,10**6)+V
  yield x,cost+g
def low4(n,z,L,dat,tail=False):
 v=n-1;top=F(2) if tail else F(2*(n-3),v)
 u=top*max(x-L*max(0,3*(1-z)-cost) for x,cost in dat)
 ex=top*L*F(32,n)*(1+F(v,4*C(v,3)))
 return u,ex
def high4(n,l,r,dat,depth=0):
 v=n-1;S=C(v,3)
 E=F(32,v)*(1-l+F(v,4*S))
 m=F(0);M=F(10)
 for x,h in dat:
  y=max(0,3*(1-r)-h)-E
  if y<=0 and x>=l:M=0;break
  if y>0:m=max(m,(x-l)/y)
  elif y<0:M=min(M,(x-l)/y)
  if m>=M:break
  if x<l-M*E:break
 if m<M:return
 if depth>=10:raise ArithmeticError("w",n,float(l),float(r))
 high4(n,l,(l+r)/2,dat,depth+1)
 high4(n,(l+r)/2,r,dat,depth+1)

def near4(n,t,hi):
 v=n-1;S=C(v,3);w=C(v-5,2)
 g=(F(3*w,2*C(v-1,2))*t-t**3)/2
 check(g>1-hi)
 s=t/g;D=v*(v*s/S+F(1,w));U=7*D;V=2*D;T=F(72*v,(v-6)**2)+D**2
 check(v*s*w>=2*S)
 # g for nonempty heavy (h=3)
 G=U+T/(4*(U-V)) if T<4*(U-V)**2 else sq(T)+F(1,10**6)+V
 check(G+s*(1/(1-t)+F('5.6')*t**2)<3,'h=3',n)
 # h=2, small and large m
 check(F(3,v-6)+F(12,v-6)*(1+F(24*v,v-6))<3,n,'small')
 T=F(72*v,(v-6)**2)
 G=F(7,4)+T/(4*F(3,4))
 check(T<=4*F(3,4)**2 and G<3,n,'big')

def finite4(n,z=F('.69'),verbose=False):
 v=n-1;top=F(2*(n-3),v)
 data=list(wdata4(n))
 mass=1+F(v,4*C(v,3))
 margins=[]
 for l,r,L in [(0,36,35),(36,44,45),(44,50,50),(50,55,50),(55,60,50),(60,65,55),(65,68,55),(68,z*100,56)]:
  if r<=l:continue
  l=F(l,100);r=F(r,100);L=F(L,100)
  d=list(wdata4(n,z=l)) if l else data
  # a triple through x, or any other centre i
  u=top*max(w-L*max(0,3*(1-r)-cost) for w,cost in d)
  other=min(r,mass+F(3,v)-l)
  u=max(u,top*max(w-L*max(0,3*(1-other)-cost-F(24,v)) for w,cost in data))
  ex=top*L*F(32,n)*(mass-l)
  ex+=F(2,n)*(top-u)
  if l==0:u,ex=low4(n,r,L,data)
  check(0<u<top)
  m=weak4(n,F('3.1'),F('.92'),F('1.6'),u,ex)
  if verbose:print(n,float(l),float(r),float(u),float(ex),float(m))
  check(m>0,n,'low',float(l),float(u),float(m))
  margins.append(m)
 pts=[z]+[F(i,1000) for i in (710,750,810,850,860,870,875,878,880)]
 for l,r in zip(pts,pts[1:]):
  high4(n,l,r,list(wdata4(n,z=l)))
 return min(margins)
