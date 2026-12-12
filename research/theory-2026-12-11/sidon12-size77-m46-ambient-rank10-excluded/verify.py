from itertools import product,combinations
from math import comb
from collections import deque
assert __debug__
N=1024;ns=(16,16,16,29)
Z=(0,0,0,0)
S=tuple(product((-1,1),repeat=2))
def sides(x):
 a,b,c,d=x
 return [d+e*b+f*c+e*f*a for e,f in S]
def phase(w,n):return (-1)**(comb((n-w)//2,2)&1)
P=[]
for h in (0,1):
 for b,c,d,a in product(*([list(range(-12+2*h,13,4))]*3),[a for a in range(-13,14) if (29-a)//2%2==h and a%2==1]):
  v=(b,c,d,a); ws=sides(v)
  if any(abs(x)+abs(y)>12 for x,y in combinations(v[:3],2)):continue
  if any(x<-15 or x>13 for x in ws):continue
  k=ws.count(-15)
  if k not in (0,2,3) or (h and k):continue
  P.append((h,v))
def unit(i):
 return tuple(int(j==i) for j in range(4))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def exp(*i):
 v=Z
 for t in i:v=add(v,unit(t))
 return v
def power(v,e):
 y=1
 for a,b in zip(v,e):y*=a**b
 return y
def glyph(gamma):
 r=10;Nr=1024
 def Q(x):return sum((x>>i&1)*(x>>(i+1)&1) for i in range(0,r,2))&1
 def J(x):return ((x&0x155)<<1)|((x&0x2aa)>>1)
 def H(x):return ((x&J(gamma)).bit_count()&1)
 def tag(x):return (0 if x==0 else 1 if x==gamma else 2,Q(x),H(x))
 O={y:[x for x in range(Nr) if tag(x)==y] for y in sorted(set(map(tag,range(Nr))))}
 I=[p[0] for p in O.values()];G=list(O.values());X=[J(x) for x in I]
 # The physical inverse-transpose orbits correspond via J.
 FT={x:[sum(1-2*((x&z).bit_count()&1) for z in P0) for P0 in G] for x in X}
 F=[]
 for j,x in enumerate(I):
  for h,w in P:
   if h!=H(x) or phase(sum(w),77)!=1-2*Q(x):continue
   assert all(phase(z,77)==1-2*Q(x) for z in sides(w))
   F.append((j,X[j],w))
 return Nr,X,G,FT,F
def model(gamma,f0,b3,useMax=True):
 Nr,reps,G,FT,PP=glyph(gamma);J=len(reps);nn=N//Nr
 L=len(PP);D=L+16*J;zero=[0]*D;M=[];B=[]
 def idx(x,i,j):return L+16*reps.index(x)+4*i+j
 def ub(v,r):M.append(v);B.append(r)
 def eq(v,r):ub(v,r);ub([-x for x in v],-r)
 def row(x,ts):
  pr=sum(c*power(ns,p) for p,c in ts)
  v=[FT[x][j]*sum(c*power(w,p) for p,c in ts) for j,z,w in PP]+[0]*(16*J)
  return v,pr
 for z in reps:eq([int(i==z) for j,i,w in PP]+[0]*(16*J),nn-int(z==0))
 for x in reps:
  for i,n in enumerate(ns):
   for k in range(1,5):
    u,pr=row(x,[(exp(*([i]*k)),1)])
    if k==1:u[idx(x,i,0)]-=N
    if k==2:u[idx(x,i,1)]-=2*N
    if k==3:u[idx(x,i,0)]-=(3*n-2)*N;u[idx(x,i,2)]-=6*N
    if k==4:u[idx(x,i,1)]-=(12*n-16)*N;u[idx(x,i,3)]-=24*N
    term=n if k==2 else 3*n*n-2*n if k==4 else 0
    eq(u,N*term*int(x==0)-pr)
   u=zero[:];u[idx(x,i,0)]=1;ub(u,1)
   u=zero[:];u[idx(x,i,0)]=n//3;u[idx(x,i,2)]=1;ub(u,n//3)
   u=zero[:];u[idx(x,i,1)]=2*(n-2);u[idx(x,i,3)]=6;ub(u,comb(n,2))
   if x==0:
    u=zero[:];u[idx(x,i,3)]=1;eq(u,0)
  u=zero[:]
  for i in range(4):u[idx(x,i,1)]=1
  ub(u,int(x!=0))
  if x==0:
   for i in (0,3):
    # Since XOR gamma is shared, no assertion whether this position is occupied.
    pass
  for i,n in enumerate(ns):
   I=[j for j in range(4) if j!=i]
   for j in I:
    e=exp(i,j,j)
    u,pr=row(x,[(e,1)])
    ub(u[:],N*ns[j]-pr)
    u[idx(x,i,0)]-=ns[j]*N
    ub([-v for v in u],pr)
   u,pr=row(x,[(exp(*I),1)])
   cap=min(ns[j] for j in I)
   u[idx(x,i,0)]+=N*cap
   ub(u,N*cap-pr)
   if useMax:
    u,pr=row(x,[(exp(i,j,j),1) for j in I]+[(exp(*I),2)])
    u[idx(x,i,2)]+=2*N;u[idx(x,i,0)]-=N*(sum(ns[j] for j in I)-2)
    ub([-v for v in u],pr-2*N)
  for i,j in combinations(range(4),2):
   u,pr=row(x,[(exp(i,i,j,j),1)])
   vol=ns[i]*ns[j]
   ub(u,N*vol-pr)
   ub([-v for v in u],pr-N*(vol if x==0 else max(2*vol-N,0)))
  for j in (1,2,3):
   k,l=[i for i in (1,2,3) if i!=j]
   u,pr=row(x,[(exp(0,0,j,j),1),(exp(k,k,l,l),1),(exp(0,1,2,3),2)])
   vol=ns[0]*ns[j]+ns[k]*ns[l]
   ub(u,N*vol-pr)
   ub([-v for v in u],pr-N*(vol if x==0 else 2*vol-N))
  u,pr=row(x,[(exp(0,1,2,3),1)])
  ub(u,N*(0 if x==0 else 256)-pr)
 # Full actual ambient local inequalities on all four transverse cosets.
 # Transverse physical bank positions A11, B10, C01, D00.
 corners=((1,1),(1,0),(0,1),(0,0));N4=4*N
 def suma(x,i,k):
  t0,t1=corners[i]
  sign=[e**t0*f**t1 for e,f in S]
  base=sum(v**k*e for v,e in zip(sides(ns),sign))
  coeff=[FT[x][j]*sum(v**k*e for v,e in zip(sides(w),sign)) for j,z,w in PP]
  return coeff+[0]*(16*J),base
 for x in reps:
  for i in range(4):
   origin=(x==0 and i==3)
   w2,c2=suma(x,i,2)
   ub(w2[:],N4*(2+77*origin)-c2)
   ub([-v for v in w2],c2-77*N4*origin)
   if origin:eq(w2[:],77*N4-c2)
   if f0==1 and not origin:
    u=[-v for v in w2];u[idx(x,i,0)]+=2*N4;ub(u,c2)
   w3,c3=suma(x,i,3)
   u=w3[:]
   cap=24 if origin else 25
   u[idx(x,i,0)]+=(6*cap-229)*N4
   ub(u,6*cap*N4-c3)
   u=[-v for v in w3];u[idx(x,i,0)]+=(229-6)*N4
   if useMax:ub(u,c3-6*N4)
   w4,c4=suma(x,i,4)
   # Since 6T_S+150 eta_S <= 2926, (quad - 308 eta) <= 11704 + 17633 delta.
   u=[a-154*b for a,b in zip(w4,w2)]
   ub(u[:],N4*((4*2926 if origin else 24*487)+(17633-154*77)*origin)-c4+154*c2)
   if not origin:
    ub([-v for v in u],c4-154*c2-N4*24*293)
    if f0==1:
     u0=[a-4*b-142*c for a,b,c in zip(w4,w3,w2)]
     u0[idx(x,i,0)]+=292*N4
     const0=c4-4*c3-142*c2
     ub(u0[:],24*475*N4-const0)
     ub([-v for v in u0],const0-24*268*N4)
   # Welfare of distinct four-point sums: T_S >=0, exactly zero at actual origin.
   u=[908*b-2*a for a,b in zip(w4,w2)]
   ub(u,2*c4-908*c2+N4*(908*77-2*17633)*origin)
   if origin:eq(u,2*c4-908*c2+N4*(908*77-2*17633))
 if f0 is not None:
  u=zero[:];u[idx(0,3,0)]=1;eq(u,f0)
 def edge(ws,mask):
  return sum(int(ws[i]==-15 and ws[i^mask]==-15) for i in range(4))//2
 alpha=[]
 for t,(i,j,mask) in enumerate(((0,1,2),(0,2,1),(1,2,3))):
  v=[len(G[k])*edge(sides(w),mask) for k,x,w in PP]+[0]*(16*J)
  alpha.append(v)
  ub(v[:],(9 if b3==2 else (10 if f0 else 11)) if t==2 and b3 else (14 if f0 else 15))
  if t==2 and b3:ub([-z for z in v],-(9 if f0 else 11))
  v=[len(G[k])*(phase(w[i]+w[j],32)+phase(w[i]-w[j],32)) for k,x,w in PP]+[0]*(16*J)
  # Phase sum zero for two/all B4R, +256 for third B6/H, −256 for third B6/E.
  targetS=((-256 if b3==1 else 256) if t==2 and b3 else 0)
  eq(v,targetS-2)
 u=[len(G[k])*int(sides(w).count(-15)==3) for k,x,w in PP]+[0]*(16*J)
 ub(u,3 if f0 else 2)
 w=[len(G[k])*sides(v).count(-15) for k,x,v in PP]+[0]*(16*J)
 ub([-x for x in w],-(73 if f0 else 82))
 return M,B,w


def verify_group(ell):
 def Q(x):return sum((x>>i&1)*(x>>(i+1)&1) for i in range(0,10,2))&1
 def J(x):return ((x&0x155)<<1)|((x&0x2aa)>>1)
 def dot(x,y):return (x&y).bit_count()&1
 def beta(x,y):return dot(x,J(y))
 def tag(x):return (0 if x==0 else 1 if x==ell else 2,Q(x),beta(ell,x))
 def trans(x,v):return x^(v if beta(x,v) else 0)
 def dual(x,v):return J(trans(J(x),v))
 V=[v for v in range(1,N) if Q(v)==1 and beta(ell,v)==0]
 assert len(V)==({0:496,1:240,3:256}[ell])
 coord=[1<<i for i in range(10)]
 for v in V:
  assert trans(ell,v)==ell
  assert all(Q(trans(a,v))==Q(a) for a in coord)
  assert all(beta(trans(a,v),trans(b,v))==beta(a,b) for a in coord for b in coord)
  assert all(dot(trans(a,v),dual(b,v))==dot(a,b) for a in coord for b in coord)
 todo=set(range(N));counts=[]
 while todo:
  u=min(todo);points={u};queue=deque([u])
  while queue:
   x=queue.popleft()
   for v in V:
    y=trans(x,v)
    if y not in points:points.add(y);queue.append(y)
  assert points=={x for x in range(N) if tag(x)==tag(u)}
  assert points<=todo
  todo-=points;counts.append(len(points))
 print("ORTHOGONAL_TAGS",ell,len(V),counts)

CERT = [[0,0,0,402,379,64400592,[[0,74355278],[2,1978343546],[4,2026644768],[46,359988],[144,6054688],[325,66062],[327,957],[332,120],[391,31165],[392,367647],[394,31165],[395,367647],[397,103230],[398,367647]]],[0,0,1,403,379,20018216,[[0,5282471],[2,1900031179],[4,1398857596],[12,322],[17,7913472],[25,322],[30,7913472],[38,322],[43,7913472],[46,67282],[47,38635],[50,572],[58,79124660],[89,859],[91,1020],[93,1020],[97,1020],[144,191804],[327,299],[332,28],[391,1758326],[392,222852],[394,1758326],[395,222852],[397,1758326],[399,222852]]],[0,1,0,435,379,39516633,[[0,9158144],[2,1864362874],[4,1336678713],[12,294],[17,7225344],[25,294],[30,7225344],[38,294],[43,7225344],[46,73255],[47,34992],[50,1104],[52,9],[58,68603904],[89,2251],[91,866],[93,866],[95,108],[97,866],[99,108],[101,108],[144,445009],[336,409],[341,27],[423,65409837],[424,2060848],[425,211278],[427,2060848],[428,211278],[430,2060848],[431,211278]]],[0,1,1,436,379,92664420,[[0,3626947],[2,1179841281],[4,845933904],[12,176],[17,4328423],[25,176],[30,4328423],[38,176],[43,4328423],[46,51050],[47,22783],[50,573],[52,19],[53,155661],[58,40263445],[89,1157],[91,564],[93,564],[95,37],[97,564],[99,37],[101,37],[144,109792],[334,3],[336,245],[341,17],[423,35961869],[424,1360758],[425,135432],[427,1360758],[428,135432],[430,1372566],[432,135432]]],[0,1,2,436,379,59028962,[[0,13533087],[2,2770641282],[4,1616185104],[12,272],[17,6684672],[25,272],[30,6684672],[38,272],[43,6684672],[46,66403],[47,32505],[50,1752],[58,66570240],[89,4305],[91,722],[93,722],[95,385],[97,1059],[103,49],[104,998],[105,49],[106,998],[107,4],[108,1338],[144,719263],[336,608],[341,30],[423,79230983],[424,5360868],[425,208811],[427,5360868],[428,208811],[430,5360868],[432,208811]]],[1,0,0,780,723,99734455,[[2,55859375],[6,60000],[10,587520544],[51,24414],[101,1],[150,24414],[342,781250],[618,3052],[648,3052],[704,97656],[767,25000000]]],[1,0,1,781,723,99734455,[[2,55859375],[6,60000],[10,587520544],[51,24414],[101,1],[150,24414],[342,781250],[618,3052],[648,3052],[704,97656],[767,25000000]]],[1,1,0,849,723,99737392,[[2,74479167],[6,144],[10,783333333],[51,32552],[59,33333333],[101,1],[150,32552],[342,1041667],[627,4069],[666,4069],[746,130208]]],[1,1,1,850,723,99737392,[[2,74479167],[6,144],[10,783333333],[51,32552],[59,33333333],[101,1],[150,32552],[342,1041667],[627,4069],[666,4069],[746,130208]]],[1,1,2,850,723,99737392,[[2,74479167],[6,144],[10,783333333],[51,32552],[59,33333333],[101,1],[150,32552],[342,1041667],[627,4069],[666,4069],[746,130208]]],[3,0,0,780,670,99880820,[[2,520833],[10,734375000],[51,28483],[150,32552],[246,1037598],[618,3560],[648,4069],[676,129700],[767,29166667]]],[3,0,1,781,670,99880820,[[2,520833],[10,734375000],[51,28483],[150,32552],[246,1037598],[618,3560],[648,4069],[676,129700],[767,29166667]]],[3,1,0,849,670,99591983,[[2,735297],[4,11843],[8,6039],[10,1036764706],[51,40211],[60,4575163],[101,1],[150,45956],[246,1464844],[627,5026],[666,5744],[706,183105],[838,19],[841,35]]],[3,1,1,850,670,99591983,[[2,735297],[4,11843],[8,6039],[10,1036764706],[51,40211],[60,4575163],[101,1],[150,45956],[246,1464844],[627,5026],[666,5744],[706,183105],[838,19],[841,35]]],[3,1,2,850,670,99591983,[[2,735297],[4,11843],[8,6039],[10,1036764706],[51,40211],[60,4575163],[101,1],[150,45956],[246,1464844],[627,5026],[666,5744],[706,183105],[838,19],[841,35]]]]
def verify():
 shapes={(x,f,t) for x in (0,1,3) for f,t in ((0,0),(0,1),(1,0),(1,1),(1,2))}
 assert {tuple(r[:3]) for r in CERT}==shapes and len(CERT)==len(shapes)==15
 for x in (0,1,3):verify_group(x)
 gaps=[]
 for ell,f0,third,M0,N0,gap,rows in CERT:
  M,B,w=model(ell,f0,third)
  assert len(M)==M0 and len(B)==M0 and len(w)==N0 and gap>0
  z=[0]*N0;v=0;seen=set()
  for i,k in rows:
   assert type(i) is type(k) is int and k>0 and 0<=i<M0 and i not in seen
   seen.add(i);v+=k*B[i]
   for j,c in enumerate(M[i]):z[j]+=k*c
  assert min(z)>=0 and v==-gap
  gaps.append(gap)
  print("M46_R10H_FOURBANK_EXCLUSION",ell,f0,third,len(M),len(w),len(rows),gap)
 print("M46_AMBIENT_RANK10_EXCLUDED_FULL_CERTIFICATE",len(CERT),min(gaps))
if __name__=='__main__':verify()
