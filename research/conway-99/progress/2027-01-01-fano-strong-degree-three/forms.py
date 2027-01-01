from itertools import combinations,product,permutations
from collections import Counter
from math import gcd
from functools import reduce
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import sys
def load(p):
 sp=spec_from_file_location('boards',p);b=module_from_spec(sp);sp.loader.exec_module(b);return b
def mm(A,B):return [[sum(x*y for x,y in zip(r,s))for s in zip(*B)]for r in A]
def psd(Q):
 Z=[r.copy()for r in Q]
 while Z:
  if any(r[i]<0 for i,r in enumerate(Z)):return False
  if any(not r[i] and any(r)for i,r in enumerate(Z)):return False
  if not Z[0][0]:Z=[r[1:]for r in Z[1:]];continue
  z=Z[0][0];T=[[z*Z[i][j]-Z[i][0]*Z[j][0] for j in range(1,len(Z))]for i in range(1,len(Z))]
  d=reduce(gcd,(abs(a)for r in T for a in r),0);Z=[[v//d if d else 0 for v in r]for r in T]
 return True
def allforms(book):
 E=range(7);H=range(7,14);I=range(4);P=list(combinations(I,2));V=range(14);A=lambda i,j:book.bb(i+1,j+1)
 master=[{0,1,9,13},{0,2,7,11},{1,2,8,12},{3,4,10,12},{5,6,8,10}];out=[]
 for case,ids in [('p',(3,0,1,2)),('m',(0,1,3,4))]:
  X=[master[i]for i in ids]
  def blind(x):
   z=[{a,b}for a,b in product(E,H)if not({a,b}&x)and all(not A(i,j)for i in(a,b)for j in x|{a,b})];assert len(z)==1;return z[0]
  W=[blind(x)for x in X]
  cl=[[0 if t<7 and t in x else 1 if t in x else 2 if t in w else 3 for t in V]for x,w in zip(X,W)]
  prob=[];sign={}
  for i,j in permutations(I,2):
   z=set(t>=7 for t in X[i]&(W[j]|X[j]));assert len(z)==1;sign[i,j]=int(z.pop())
  for i,j in P:
   opts=[]
   for v in (-2,-1,1,2):
    sp=book.pop(v,sign[i,j]);pid=Counter(zip(cl[i],cl[j]))
    if all(a<=sp[t][u]for(t,u),a in pid.items()):opts.append(v)
   prob.append(opts)
  group=set();V0=list(range(1,8))
  for a,b,c in permutations(V0,3):
   g=[(a if t&1 else 0)^(b if t&2 else 0)^(c if t&4 else 0)for t in V0]
   if len(set(g))<7:continue
   h=[next(t for t in V0 if all(((t&gi).bit_count()-(j&i).bit_count())%2==0 for i,gi in enumerate(g,1))) for j in V0]
   for shift in (0,7):
    u=[(v+shift)%14 for v in [z-1 for z in g]+[z+6 for z in h]];Y=[{u[t]for t in x}for x in X]
    if all(y in X for y in Y):group.add(tuple(X.index(y)for y in Y))
  gp=[tuple(P.index(tuple(sorted((g[i],g[j]))))for i,j in P)for g in group]
  reps=sorted({min(tuple(z[k]for k in h)for h in gp) for z in product(*prob)})
  # In the plus block the Fano field on the old 14 is its unique Gram kernel, killed by the inverse on its orthogonal complement.
  I0=[[(19+105*(i==j)if(i<7)==(j<7)else 9+35*A(i,j))for j in V]for i in V]
  I1=[[(10649 if i==j else -1111 if(i<7)==(j<7)else 2189-2940*A(i,j))for j in V]for i in V]
  Hf=[[int(v==0)-int(v==1)for v in r]for r in cl];Hp=[[-4+9*(v<2)+18*(v==2)for v in r]for r in cl];Hq=[[198*(v<2)-18-66*(v==2)for v in r]for r in cl]
  G=mm(mm(Hf+Hp,I0),list(zip(*(Hf+Hp))));B=mm(mm(Hq,I1),list(zip(*Hq)));returned=[]
  for z in reps:
   m=[[14*(i==j)for j in I] for i in I];k=[[70*(i==j)for j in I]for i in I];r=[[0]*4 for _ in I]
   for (i,j),v in zip(P,z):
    m[i][j]=m[j][i]=v;k[i][j]=k[j][i]=7 if abs(v)==1 else -2
    if abs(v)==1:r[i][j]=1-2*sign[i,j];r[j][i]=1-2*sign[j,i];assert r[i][j]*r[j][i]==v
   mat0=[[35*(m[i][j]if i<4 and j<4 else 63*k[i-4][j-4]if i>=4 and j>=4 else 63*(r[i][j-4]if i<4 else r[j][i-4]))-G[i][j] for j in range(8)]for i in range(8)]
   mat1=[[5880*77*(693*abs(m[i][j])-1372-11*k[i][j])-B[i][j]for j in I]for i in I]
   if psd(mat0)and psd(mat1):returned.append(z)
  enc=lambda z:''.join({-2:'d',-1:'b',1:'a',2:'c'}[v]for v in z)
  print(case,len(group),len(reps),len(returned),sorted(Counter(sum(abs(t)==2 for t in z)for z in returned).items()),flush=True)
  out.extend((case,enc(z))for z in returned)
 return out
if __name__=='__main__':
 for c,z in allforms(load(Path(sys.argv[1])/'boards.py')):print(c,z)
