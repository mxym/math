from collections import Counter
from itertools import product

def station(x,where):return 3 if where=='p' else -1 if where=='N' else 0
for inside in (0,1):
 for nbors,sz in [('p',1),('N',14),('R',84)]:
  chosen=inside if nbors=='p' else 6-4*inside if nbors=='N' else 33-inside-(6-4*inside)
  assert 0<=chosen<=sz
  if nbors=='p':c=Counter();d=Counter()
  for t,mu in [(-1,chosen),(0,sz-chosen)]:
   c[t-station(0,nbors)]+=mu;d[t+station(0,nbors)]+=mu
 if not inside:assert c[-3]==1 and sum(k*k*v for k,v in c.items())==44 and sum(k*v for k,v in c.items())==-22
 if inside:assert d[2]==1 and sum(k*k*v for k,v in d.items())==54 and sum(k*v for k,v in d.items())==-44
for l in range(4):
 h=18-6*l;pop=[(3,l,1),(36,h,-1),(60,33-h-l,0)];c=Counter()
 for n,k,d in pop:
  assert 0<=k<=n;c[-1-d+1]+=k;c[-1-d]+=n-k
 assert c[-2]==3-l and sum(i*v for i,v in c.items())==-33 and sum(i*i*v for i,v in c.items())==75-14*l
 if l==2:
  # Place the omitted triangle point z. Since z is outside T it has six T-neighbors,
  # two in F and four on L_F, and every remaining neighbor is on L_F outside T.
  assert Counter([-1]*2+[1]*4+[0]*8)==Counter({-1:2,1:4,0:8})
for z_in_T in (0,1):
 # x,y are selected adjacent sites; each has two selected neighbors.
 # Exclusive exterior neighbors selected = two minus twice z_in_T.
 c=Counter();sel_excl=2-2*z_in_T
 for n,k,d in [(2,2,2),(1,z_in_T,-2),(24,sel_excl,-1),(72,33-2-z_in_T-sel_excl,0)]:
  assert 0<=k<=n;c[-1-d+1]+=k;c[-1-d]+=n-k
 assert c[-2]==2 and c[2]==z_in_T and sum(i*v for i,v in c.items())==-44 and sum(i*i*v for i,v in c.items())==54
for t in range(12):
 a=(33-t,165+3*t,33-3*t,t)
 assert sum(a)==231 and sum(i*n for i,n in enumerate(a))==231
 assert a[2]+3*a[3]==33
for j,u in product(range(-1,2),range(-2,2)):
 for b in (2,3):
  # g=−1−D_B−t charges 9−b−3, s·D_B=2b+7u, s·t=6+7j.
  assert 11-(2*b+7*u)-(6+7*j)-2*(6-b)==7*(-1-u-j)
N=412;U=(10*N+3696)//4
assert (U,66*N,33*N-3*U,165*N,33*N-U,66*N-3*U)==(1954,27192,7734,67980,11642,21330)
print('PASS station/edge/triangle inverse signs, charges, counts, and marked angle equations')

