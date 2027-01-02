"""Zhang, Yongxian. Physical site and double-flag columns, integer arithmetic only."""
from itertools import product
C=lambda v:v*(v-1)//2

def possible(L,U,a,B):
 for m in range(11):    # 4m <= 2*14 + B <= 43
  for c in range(min(C(m),a)+1):
   for n4 in range(B//3+1):
    for n3 in range(B-3*n4+1):
     b=3*n4+n3;n2=C(m)-c-3*n3-6*n4;n1=4*m-2*n2-3*n3-4*n4
     if min(n2,n1)<0:continue
     used=n1+n2+n3+n4
     if any(t and used<3*k+1 for k,t in enumerate((0,n1,n2,n3,n4))):continue
     for e,g in product((-1,1),range(U+1)):
      d=used+g
      if d>14 or not m and d!=7:continue
      q=9-d;H=(5967+L*L)*25-145152;K=165-L*L
      if 2*(e*((63-18*q)*25-504*m)+L*25)**2>H*((56-9*m)*25+9*m*m)or 2*(11*e*q-L)**2>42*K:continue
      yield (m,e,c,b,g,d,n4)

def columns(S,L,U,a,B,N4,step):
 rows=[]
 for m,e,c,b,g,d,n4 in S:
  if n4>N4 or b-3*n4>B-3*N4:continue
  q=9-d;rows.append((1,m,m*m,e,e*m,q*q,e*q,m*q,q,int(m==0),c,b,e*b,g,e*g,n4,e*n4,int(m>=step)if step else 0))
 t=(99,288,900,L,0,(105+L*L)//2,9*L,0,15,1,2*a,2*B,0,2*U,0,2*N4,0,int(bool(step)))
 # x9 upper and x17 lower bounds; add the associated cone rays.
 for i,sg in ((9,1),(17,-1)):
  if i!=17 or step:rows.append(tuple(sg*int(j==i)for j in range(len(t))))
 return rows,t

def flags(L,U,a,B,x,y):
 def aux(v):
  m,e,c,b,g,d=v;q=9-d;H=(5967+L*L)*25-145152;K=165-L*L
  I=e*((63-18*q)*25-504*m)+25*L;W=11*e*q-L;n2=C(m)-c-3*b
  return I,W,H*((56-9*m)*25+9*m*m)-2*I*I,42*K-2*W*W,(g,4*m-2*n2-3*b,n2,b)
 m,e,c,b,g,d=x;n,f,aa,bb,gg,dp=y;I,W,X,V,M=aux(x);J,F,Y,T,N=aux(y);H=(5967+L*L)*25-145152;K=165-L*L;opp=(e!=f)
 for h in (0,1):
  for l in range(min(m,n,3 if opp else 2)+1):
   if h:
    if not opp and l or opp and (not M[l]or not N[l]):continue
    if l and d+dp<6*l+3:continue
    if c+aa>a or b+bb-(C(l-1)if l else 0)>B or g+gg-int(opp and not l)>U:continue
   else:
    if C(l)>min(c,aa)or c+aa-C(l)>a or b+bb>B or g+gg>U:continue
    if l and(min(d,dp)<4*l or opp and d+dp<8*l+2):continue
   Z=H*((2-18*h-9*e*f*l)*25+9*e*f*m*n)-2*I*J;Q=K*(11*h-2)-2*W*F
   if Z*Z>X*Y or Q*Q>V*T:continue
   yield h,l

def station(v):
 m,e,c,b,g,d=v;q=9-d
 return (1,m,m*m,e,e*m,q*q,e*q,m*q,q,int(m==0),c,b,e*b,g,e*g)

def rooted(k,S,x):
 L,U,a,B=k;T0=(99,288,900,L,0,(105+L*L)//2,9*L,0,15,1,2*a,2*B,0,2*U,0)
 if x is None:
  return [station(y)for y in S]+[tuple(int(i==9)for i in range(15))],T0
 out=[];m,e,c,b,g,d=x;q=9-d
 for y in S:
  st=station(y);n,f,aa,bb,gg,dp=y
  for h,l in flags(*k,x,y):out.append(st+(h,h*e*f,h*e*f*n,h*f*(9-dp),l,l*l,l*n,l*f,l*(9-dp),h*l,h*C(l),h*C(l-1)*bool(l),int(h and f!=e and not l)))
 out.append(tuple(int(i==9)for i in range(28)));return out,tuple(j-v for j,v in zip(T0,station(x)))+(14,14-2*d,-4*m,3*e*q+L,15*m,m*(m+14),50*m-m*m,-e*m,-q*m,4*m,C(m)-c,b,g)
