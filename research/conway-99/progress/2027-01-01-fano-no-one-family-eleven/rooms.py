from fractions import Fraction as F
from itertools import combinations,permutations
from functools import lru_cache
from math import lcm
def inverse(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  p=A[i][i];assert p>0
  w=[x/p for x in A[i]];A[i]=w
  for j in range(n):
   if i!=j and A[j][i]:
    h=A[j][i];A[j]=[x-h*y for x,y in zip(A[j],w)]
 H=[r[n:]for r in A];d=lcm(*(x.denominator for r in H for x in r));U=[[int(d*x)for x in r]for r in H]
 assert all(sum(M[i][k]*U[k][j]for k in range(n))==d*(i==j)for i in range(n)for j in range(n))
 return d,U
def make(book):
 _,AR,C=book.phys(book.central()); assert len(AR)==576;ro={tuple(a):rn for rn,a in enumerate(AR)}
 I=range(14);idx=sorted(t-1 for t in book.f0);gs=[];V=range(1,8)
 for a,b,c in permutations(V,3):
  d=[(a if i&1 else 0)^(b if i&2 else 0)^(c if i&4 else 0)for i in V]
  if len(set(d))!=7:continue
  s=[next(x for x in V if all(((x&j).bit_count()-(v&i).bit_count())%2==0 for i,j in enumerate(d,1)))for v in V]
  for rev in (0,7):
   p=[(h-1+rev)%14 for h in d]+[(h+6+rev)%14 for h in s]
   if {p[x]for x in idx}==set(idx):gs.append(p)
 maps=[p[:]+[book.hi[q[i-1]+1]for i in book.xx]for p in gs for q in gs if all(p[x]==q[x]for x in idx)]
 assert all(len(set(v))==24 for v in maps)
 done=set();reps=[]
 for rn,g in enumerate(AR):
  if rn in done:continue
  orbit=set()
  for p in maps:
   v=[0]*24
   for i,k in enumerate(p):v[k]=sum(1<<p[j]for j in range(24)if g[i]>>j&1)
   orbit.add(ro[tuple(v)])
  assert rn in orbit and not orbit&done;done.update(orbit);reps.append((rn,len(orbit)))
 assert len(done)==576 and len(reps)==37
 flags={2:[],4:[]}
 for a,pool in [(2,book.edges),(4,book.sq)]:
  for sel in pool:
   X=set(x-1 for x in sel)
   for i in range(7):
    for j in range(7,14):
     if {i,j}&X or any(book.bb(i+1,u+1)or book.bb(j+1,u+1)for u in X|{i,j}):continue
     flags[a].append((X,{i,j}))
 assert [len(flags[a])for a in (2,4)]==[84,21]
 def row(s,w,sg):return tuple(int((i>=7)^(sg<0))if i in s else 2 if i in w else 3 for i in I)
 def masks(a):return [sum(1<<i for i,v in enumerate(a)if v==j)for j in range(4)]
 rows=[]
 for k in [2,4]:
  for h in [2,-2,4,-4]:
   for s,w in flags[k]:
    if len(s&set(idx))>1:continue
    u=row(s,w,1)
    for t,z in flags[abs(h)]:
     v=row(t,z,h)
     if any(u[i]!=v[i]for i in idx):continue
     rows.append((k,h,masks(u+tuple(v[j-1]for j in book.xx))))
 return AR,C,reps,rows,masks
def write(path,g,C,rows,masks,book):
 n=range(24)
 def legal(B):
  for t,x in enumerate(B):
   while x:
    h=x&-x;i=h.bit_length()-1;x^=h
    if any((g[i]&u).bit_count()>v for u,v in zip(B,book.cap[t])):return False
    if t<2 and any(g[i]&g[j]&~B[1-t]for j in n if x>>j&1):return False
  return True
 M=[[27*(i==j)+1-9*((g[i]>>j)&1)for j in n]for i in n]
 H=[[396*(i==j)-18+99*((g[i]>>j)&1)for j in n]for i in n]
 dp,K=inverse(M);I=[i for i in n if i not in (13,23)]
 dq,Q=inverse([[H[i][j]for j in I]for i in I]);H=[[0]*24 for _ in n]
 for u,i in enumerate(I):
  for v,j in enumerate(I):H[i][j]=Q[u][v]
 rr=[(a,b,r)for a,b,r in rows if legal(r)]
 with path.open('w')as o:
  def emit(xs):print(*xs,file=o)
  emit(g);emit([h for z in [2,-2,4,-4]for row in book.pop(z,0)for h in row])
  for r in C:emit(masks(r))
  emit((dp,dq))
  for r in K+H:emit(r)
  emit([len(rr)])
  for a,b,r in rr:emit([a,b]+r)
 return len(rr)
