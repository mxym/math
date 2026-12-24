from itertools import combinations,product
from collections import Counter
def pairings(A):
 if not A:yield ();return
 x=A[0]
 for k in range(1,len(A)):
  for q in pairings(A[1:k]+A[k+1:]):yield ((x,A[k]),)+q
pts=range(8);ab={i:(i,1) for i in range(7)};ab[7]=(1,0)
def q(pair):
 out=[]
 for i in pts:
  a,b=ab[i];v=1
  for j in pair:
   c,d=ab[j];v*=a*d-b*c
  out.append(v%7)
 return out
norms=set([i*i%7 for i in range(1,7)])
def splitdist(a,b):
 k=sum(x==y for x,y in zip(a,b));return k in(0,2)
cnt=Counter();sol=[]
for m in pairings(tuple(pts)):
 opts=[]
 for p in m:
  line=q(p);vs=[tuple(k*b%7 for b in line)for k in range(1,7)]
  opts.append(list(combinations(vs,2)))
 def go(vs,j):
  if j==4:cnt['completed']+=1;sol.append((m,vs));return
  for w in opts[j]:
   if all(x!=y or x==0 for a in vs for b in w for x,y in zip(a,b)):
    go(vs+w,j+1)
 go((),0)
def coeff(f):return (f[7],(f[1]-f[7]-f[0])%7,f[0])
F=list(product(range(7),repeat=3))
tans={p for p in F if (p[1]**2-4*p[0]*p[2])%7==0 and p!=(0,0,0)}
def m(z):
 return sum(1<<j for j,p in enumerate(F) if tuple((a-b)%7 for a,b in zip(p,z)) in tans)
ms={z:m(z)for z in F}
good=[]
for mm,vs in sol:
 Z=((0,0,0),*map(coeff,vs));h=0
 for z in Z:h^=ms[z]
 cnt['parityres',h.bit_count()]+=1
 if h==0:good.append((mm,Z))
assert cnt['completed']==294 and len(good)==294
G={tuple(sorted(z)) for mm,z in good}
def trans(q,i):
 a,b,c=q
 return [[a,2*a+b,a+b+c],[c,b,a],[2*a,3*b,c],[3*a,3*b,3*c]][i]
def move(X,i):return tuple(sorted(tuple(a%7 for a in trans(z,i)) for z in X))
seen=set();reps=[];sizes=[]
for z in sorted(G):
 if z in seen:continue
 stack=[z];seen.add(z);nn=0
 while stack:
  v=stack.pop();nn+=1
  for i in range(4):
   vv=move(v,i);assert vv in G
   if vv not in seen:seen.add(vv);stack.append(vv)
 reps.append(z);sizes.append(nn)
assert sizes==[168,84,42]

X=(1,0,0,0,0,0)
def d(x,y):return (x[0]*y[0]+x[1]*y[2]+x[2]*y[1]+x[4]*y[4]-2*(x[3]*y[5]+x[5]*y[3]))%7
def norm(z):a,b,c=z;return (b*b-4*a*c)%7
U=[z for z in product(range(7),repeat=6) if z<=tuple(-u%7 for u in z) and d(X,z) in(0,2,5) and d(z,z)==1]
def det(a,b,c):return (1-a*a-b*b-c*c+2*a*b*c)%7
def compatible(a,b,c):return not any(t in (0,2,5)for t in (a,b,c)) or det(a,b,c)!=0
for ncase,zs in enumerate(reps):
 E=[(0,1,0,0,0,0)]+[(0,-norm(z)*4%7,1,*z) for z in zs]
 Y=[tuple((a+b*k)%7 for a,b in zip(X,e)) for e in E for k in range(1,7)]
 assert len(set(Y))==60
 O=[z for z in U if all(d(z,e)for e in E)]
 n=len(O);ms=(1<<n)-1;assert n==[534,495,534][ncase]
 G=[[d(u,v)for u in Y]for v in Y]
 S=[[d(v,z)for z in O]for v in Y]
 edge={(i,j):sum(1<<k for k in range(n) if compatible(G[i][j],S[i][k],S[j][k]))for i,j in combinations(range(60),2)}
 bad=[sum(1<<k for k,w in enumerate(g)if w in (3,4))for g in S]
 okay=[sum(1<<k for k,z in enumerate(O)if compatible(1,d(X,z),S[i][k]))for i in range(60)]
 # Each y has <=one zero partner; G rows with zero + x, core/out masks clear exactly when all slots used.
 count=Counter();maxp=0; p20=0
 def rec(A,P,M):
  global maxp,p20
  if P.bit_count()<20:return
  count['depth',len(A)]+=1
  if len(A)==10:
   count['core']+=1;maxp=max(maxp,P.bit_count())
   pp=[k for k in range(n) if (P>>k)&1]
   # Each y has at least 8 tangent partners globally
   if any(1+sum(G[i][j] in (1,6)for j in A if j!=i)+sum(S[i][k]in (1,6)for k in pp)<8 for i in A):return
   count['tanbound']+=1;print('open',count['tanbound'],len(pp),flush=True) if count['tanbound']<=1 else None
   return
  l=len(A)
  for j in range(l*6,(l+1)*6):
   I=[i for i in A if G[i][j]in(3,4)]
   if len(I)>1 or any(i in M for i in I):continue
   if any(not compatible(G[i][k],G[i][j],G[k][j])for i,k in combinations(A,2)):continue
   p=P&okay[j]
   for i in A:p&=edge[i,j]
   if I:p&=~(bad[I[0]]|bad[j])
   rec(A+[j],p,M|set(I+[j]) if I else M)
 rec([],ms,set());assert not count['core'];print('PASS',sizes[ncase],n,[count['depth',i] for i in range(11)],flush=True)
