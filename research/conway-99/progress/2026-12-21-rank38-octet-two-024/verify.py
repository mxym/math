from itertools import combinations,permutations
from collections import Counter
words=[w for w in range(32)if w.bit_count()%2==0]
def can(w):return w^63 if w&32 else w
def move(w,i):return can(w^((3<<i)if((w>>i)^(w>>(i+1)))&1 else 0))
gens=[[words.index(move(w,i))for w in words]for i in range(5)]+[[words.index(can(w^3))for w in words]]
def rank(M):
 A=[[x%7 for x in row]for row in M];k=0
 for j in range(len(A[0])):
  q=next((i for i in range(k,len(A))if A[i][j]),None)
  if q is None:continue
  A[q],A[k]=A[k],A[q];v=pow(A[k][j],-1,7)
  for i in range(k+1,len(A)):
   t=A[i][j]*v;A[i]=[(x-t*y)%7 for x,y in zip(A[i],A[k])]
  k+=1
 return k
def reps():
 pool={sum(1<<i for i in ids)for ids in combinations(range(16),8)};out={}
 while pool:
  start=min(pool);pool.remove(start);todo=[start];n=0
  while todo:
   m=todo.pop();n+=1;ids=[i for i in range(16)if m>>i&1]
   for g in gens:
    v=sum(1<<g[i]for i in ids)
    if v in pool:pool.remove(v);todo.append(v)
  c=tuple(w for i,w in enumerate(words)if start>>i&1)
  if rank([[12 if u==v else 6-2*(u^v).bit_count()for v in c]for u in c])>6:continue
  if any(abs(sum(1-2*(((w>>a)^(w>>b))&1) for w in c))>7 for a,b in combinations(range(6),2)):continue
  out[c]=n
 return out
C=[(0,3,5,6,9,10,12,17),(0,3,5,6,9,10,17,18),(0,3,5,6,12,15,17,18)]
assert reps()==dict(zip(C,[1920,480,360]))
D1=[(('Xa',-1,10),-4),(('A',(8,10)),-4),(('A',(8,11)),4),(('XY',8,10),4),(('XY',8,11),-4),(('XY',10,10),8),(('Xa',0,0),-1),(('Xa',0,2),-1),(('Xa',0,8),3),(('Xa',0,10),3),(('Xa',1,0),-1),(('Xa',1,2),-1),(('Xa',1,4),-1),(('Xa',1,8),3),(('Xa',1,10),3),(('Xa',3,0),-1),(('Xa',3,2),-1),(('Xa',3,6),-1),(('Xa',3,8),3),(('Xa',3,10),3),(('Xa',7,0),1),(('Xa',7,2),1),(('Xa',7,8),-3),(('Xa',7,10),-3),(('gp',10),-4)]
D2=[(('XY',0,0),4),(('XY',0,2),-4),(('XY',0,4),-2),(('Xa',-1,10),-8),(('A',(4,7)),8),(('A',(4,10)),-4),(('A',(4,11)),12),(('A',(0,3)),-8),(('XY',0,3),4),(('XY',4,7),-8),(('XY',4,10),6),(('XY',4,11),-10),(('XY',10,10),12),(('Xa',0,0),-7),(('Xa',0,4),9),(('Xa',0,10),13),(('Xa',2,0),4),(('Xa',2,4),-8),(('Xa',2,6),4),(('gp',0),-2),(('gp',10),-6)]
def act(r,I,P,sw):
 n,*u=r
 if n in ('A','B'):return ({'A':'B','B':'A'}[n] if sw else n,tuple(sorted(P[x]for x in u[0])))
 if n in ('Xa','Yb'):return ({'Xa':'Yb','Yb':'Xa'}[n]if sw else n,I[u[0]]if u[0]>=0 else -1,P[u[1]])
 if n in ('gp','gq'):return ({'gp':'gq','gq':'gp'}[n]if sw else n,P[u[0]])
 assert n=='XY';return ('XY',P[u[sw]],P[u[1-sw]])
def rhs(r):
 if r[0]=='XY':return 1 if r[1]==r[2] else 2
 if r[0]in('Xa','Yb')and r[1]==-1:return 2
 return 1
def cert(c,seeds):
 weights={}
 for p in permutations(range(6)):
  transformed=[sum((w>>a&1)<<p[a]for a in range(6))for w in c]
  for f in range(64):
   z=[can(w^f)for w in transformed]
   if set(z)!=set(c):continue
   I=[c.index(w)for w in z];P=[2*p[x//2]+((x&1)^(f>>p[x//2]&1))for x in range(12)]
   for r,v in seeds:
    for sw in range(2):
     k=act(r,I,P,sw);assert weights.setdefault(k,v)==v
 assert sum(rhs(k)*v for k,v in weights.items())==16
 def q(keys):return sum(weights.get(k,0)for k in keys)
 ab=[p for p in combinations(range(12),2)if p[1]!=(p[0]^1)]
 sig=lambda w,x:1-2*((w>>(x//2)^x)&1)
 maxcol=-10**6;n=0
 for j in range(-1,8):
  for a in ab:
   for b in ab:
    if any(x^1 in b for x in a):continue
    if j>=0 and len({sig(c[j],x)for x in a}|{-sig(c[j],y)for y in b})>1:continue
    dem=[-(sum(sig(w,x)for x in a)-sum(sig(w,y)for y in b))//2 for w in c]
    if j>=0:dem[j]=0
    if sum(map(abs,dem))>(8 if j<0 else 6):continue
    rows=[('A',a),('B',b)]+[('Xa',j,x)for x in a]+[('Yb',j,y)for y in b]+[('XY',x,y)for x in a for y in b]
    maxcol=max(maxcol,q(rows));n+=1
 for x in range(12):
  for y in range(12):
   if y!=(x^1):maxcol=max(maxcol,q([('gp',x),('gq',y),('XY',x,y)]));n+=1
 assert maxcol<=0;print('Blocked',c,'columns',n,'max score',maxcol,'required',16)
for c,d in zip(C,(D1,D2)):cert(c,d)
T=[(0,1,4,5),(2,3,6,7)]
for inds in T:
 assert all(sum(s*(1-2*(C[-1][i]>>a&1))for i,s in zip(inds,(1,-1,-1,1)))==0 for a in range(6))
print('Only the disjoint two-tetrahedron octet remains.')

