from itertools import combinations,permutations
from collections import Counter
from math import comb
from functools import lru_cache
from fractions import Fraction
T=tuple(sum(1<<i for i in u)for u in combinations(range(8),2));Id={s:i for i,s in enumerate(T)};N=len(T)
A=15;B=240
def side(t):
 return 0 if t<=A else (1 if t>=16 and not(t&A) else 2)
C=tuple(map(side,T));vol=tuple(1 if c==2 else 5 for c in C)
TT=[]
def sig(i,j):
 u,v=T[i],T[j]
 a,b=sorted((C[i],C[j]))
 return a,b,(u&v&A).bit_count(),(u&v&B).bit_count()
K=sorted({sig(i,j)for i in range(N)for j in range(i,N)});Ki={z:i for i,z in enumerate(K)}
rhs=[0]*len(K)
for i in range(N):
 for j in range(i,N):
  rhs[Ki[sig(i,j)]]+=4*vol[i]*vol[j] if i!=j else 4*comb(vol[i],2)
G=tuple(a|b for a in T if a<=A for b in T if b& A==0)
H=tuple(tuple(i for i,t in enumerate(T)if (t&S)==t)for S in G)
HO={z:tuple(ids for S,ids in zip(G,H)if z==0 or (z&S).bit_count()==1)for z in (0,*T)}
@lru_cache(None)
def kcomp(D):
 n=len(D);E=tuple(combinations(range(n),2));o=[]
 def go(j,S,V):
  if j==len(E):
   if not any(S):o.append(tuple(V))
   return
  a,b=E[j]
  for m in range(min(S[a],S[b])+1):
   S[a]-=m;S[b]-=m
   if b!=n-1 or not S[a]:go(j+1,S,V+[m])
   S[a]+=m;S[b]+=m
 go(0,list(D),[])
 return tuple(o)
def masks(P,Q):
 # All cross-neighbor labels have size one. Mod out by the full
 # permutation group of their unused labels in each part.
 n,m=len(P),len(Q);g={}
 E=tuple((i,j)for i in range(n)for j in range(m))
 groups=tuple(tuple(aa[i]*m+bb[j]for i,j in E)for aa in permutations(range(n))for bb in permutations(range(m)))
 todo=set(range(1<<len(E)))
 while todo:
  w=min(todo);I=[i for i in range(len(E))if w>>i&1]
  for p in groups:todo.discard(sum(1<<p[i]for i in I))
  yield I,E
def cols(P,Q,da,db):
 PA=tuple(combinations(P,2));QB=tuple(combinations(Q,2))
 ixA=tuple(Id[(1<<i)|(1<<j)]for i,j in PA);ixB=tuple(Id[(1<<i)|(1<<j)]for i,j in QB)
 for I,E in masks(P,Q):
  if len(I)%2:continue  # W is in ker A mod two.
  a=[da]*len(P);b=[db]*len(Q);u=[0]*N
  for k in I:
   i,j=E[k];a[i]-=1;b[j]-=1;u[Id[(1<<P[i])|(1<<Q[j])]]=1
  if min(a+b,default=0)<0:continue
  for U in kcomp(tuple(a)):
   for W in kcomp(tuple(b)):
    y=u[:]
    for i,j in zip(ixA,U):y[i]=j
    for i,j in zip(ixB,W):y[i]=j
    yield y
masks_orig=masks
@lru_cache(None)
def cached(*a):return tuple(masks_orig(*a))
masks=cached
ENUM=20;ext=[(0,1,("VA",)),(4,5,("VB",)),(0,4,("W",))]
types=['PA','PAe','PB','PBe','Nbal','NmonoA','NmonoB','NedgeA','NedgeB','VA','VB','W']
size=[2,1,2,1,9,2,2,2,2,30,30,16]
pw={n:i for i,n in enumerate(types)}
zrows=Counter()
# columns store exact local exterior moments and linear adjacency.
for typ,pa,pb,q,p in [('PA',0,0,0,0),('PAe',0,0,0,0),('PB',0,0,0,0),('PBe',0,0,0,0),('Nbal',1,1,0,0),('NmonoA',2,0,0,0),('NmonoB',0,2,0,0),('NedgeA',2,1,0,0),('NedgeB',1,2,0,0)]+[(kind[0],0,0,(1<<u)|(1<<v),p)for u,v,kind in ext for p in range(1 if kind[0]=='W' else 3)]:
 if typ in ('PA','PAe'):
  P=();Q=tuple(range(4,8));da=0;db=3 if typ=='PAe' else 4
 elif typ in ('PB','PBe'):
  P=tuple(range(4));Q=();da=3 if typ=='PBe' else 4;db=0
 else:
  P=tuple(i for i in range(4)if not(q>>i&1));Q=tuple(i for i in range(4,8)if not(q>>i&1))
  da=4-pa-(p if typ=='VB' else 0);db=4-pb-(p if typ=='VA' else 0)
 ncol=0
 for d in cols(P,Q,da,db):
  if any(sum(d[i]for i in inds)>5 for inds in HO[q]):continue
  if typ in ('VA','VB'):
   if any(d[i]>2 for i in range(N)if C[i]==(1 if typ=='VA' else 0)):continue
  F=Counter();F[('counts',typ)]=1;z=[0,0,0];idx=[i for i,x in enumerate(d)if x]
  for i in idx:
   z[C[i]]+=d[i];F[('pair',Ki[sig(i,i)])]+=d[i]*(d[i]-1)
  for i,j in combinations(idx,2):
   F[('pair',Ki[sig(i,j)])]+=2*d[i]*d[j]
  if q:
   r=Id[q];i=C[r]
   for j in idx:F[('pair',Ki[sig(r,j)])]+=d[j]
   for j in range(3):
    if i!=j:F[('edges',min(i,j),max(i,j))]+=(1 if i<j else -1)*z[j]
   F[('core','PA',1)]-=p*(typ=='VB')
   F[('core','PB',0)]-=p*(typ=='VA')
   F[('N',i)]-=p+2
  elif typ[:2] in ('PA','PB'):
   y=typ[:2];F[('core',y,1 if y=='PA' else 0)]+=z[1 if y=='PA' else 0]
  else:
   for i in range(3):F[('N',i)]+=z[i]
  if typ in ('VA','VB'):
   v=z[1 if typ=='VA' else 0]
   F['forest',]+=v*(typ=='VA')-2*sum(d[j]==2 for j in range(N)if C[j]==(1 if typ=='VA' else 0))
  if typ=='VA':F['edgecap',]+=z[1]
  if typ=='W':F['edgecap',]+=z[2]//2
  k=z[2]
  if typ.startswith('Nmono') and k>2:continue
  if typ.startswith('Nedge') and k>6:continue
  if ENUM==8:
   if typ=='W' and k>4:continue
   if typ in ('Nbal','Nedge','Nmono') and k>4:continue
   if typ in ('VA','VB') and k>6:continue
   if (typ=='W' and k==4) or (typ.startswith('N') and k==4) or (typ in ('VA','VB') and k in (0,6)):F['anomaly',]+=1
   if typ=='W' and k==4: F['W4',]+=1
  if typ=='W':F['Wdeg',]+=k
  if typ in ('VA','VB'):F['hist',typ,p]+=1
  zrows[tuple(sorted((k,v)for k,v in F.items()if v))]+=1;ncol+=1

rows={('counts',s):x for s,x in zip(types,size)}
for i in range(len(K)):rows['pair',i]=rhs[i]
for i,j in combinations(range(3),2):rows['edges',i,j]=0
rows.update({('N',i):0 for i in range(3)})
rows['Wdeg',]=2*ENUM
if ENUM==8:rows['anomaly',]=2;rows['W4',]=1
for typ,H0 in [('VA',(10,18,2)),('VB',(10,18,2))]:
 for p,k in enumerate(H0):rows['hist',typ,p]=k
rows['core','PA',1]=rows['core','PB',0]=0;rows['forest',]=0;rows['edgecap',]=180

weights={('counts','PAe'):'3579/24325',('counts','PBe'):'27733/194600',
 ('counts','Nbal'):'-775/7784',
 ('pair',0):'48521/389200',('pair',1):'-10831/291900',
 ('pair',2):'-3449/1167600',('pair',3):'-79/467040',
 ('pair',5):'13669/1167600',('pair',6):'73231/583800',
 ('pair',7):'-87547/2335200',('pair',8):'-1651/1167600',
 ('pair',10):'461/72975',('pair',11):'-6107/467040',
 ('pair',12):'73541/1167600',('pair',13):'173153/2335200',
 ('edges',0,2):'-660881/4670400',('edges',1,2):'-644699/4670400',
 ('N',0):'16381/583800',('N',1):'3779/97300',('N',2):'-5893/77840',
 ('Wdeg',):'-1441/5838',('hist','VA',1):'-19443/389200',
 ('hist','VA',2):'293/291900',('hist','VB',1):'-6857/389200',
 ('hist','VB',2):'4793/72975'}
weights={k:Fraction(v)for k,v in weights.items()}
assert len(rows)==44 and len(weights)==25 and len(zrows)==368
assert set(weights)<=set(rows)
assert all(sum(weights.get(k,0)*v for k,v in col)>=0 for col in zrows)
assert -weights.get(('forest',),0)>=0 and weights.get(('edgecap',),0)>=0
assert sum(weights.get(k,0)*v for k,v in rows.items())==-1
print('PASS: 25 exact rows, 368 physical profile columns, RHS -1')
