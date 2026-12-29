from fractions import Fraction as F
from itertools import combinations,product
from math import comb
# Seven signed pairs, independent of the labels of the rest of the graph.
vs=[]
for ij in combinations(range(7),2):
 for ijsg in product((-1,1),repeat=2):
  w=[0]*7
  for i,s in zip(ij,ijsg):w[i]=s
  vs.append(w)
roles=[(0,0),(0,1),(0,2),(1,0),(1,1),(2,0)]
def rel(u,v):return roles.index((sum(a==b!=0 for a,b in zip(u,v)),sum(a==-b!=0 for a,b in zip(u,v))))
R=[[rel(u,v)for v in vs]for u in vs]
# Normalize to diagonal 1. Scaling by 'den' instead gives the integer rows below.
kern=[(2,[0,-1,-2,1,0,2]),(1,[0,0,1,0,-1,1]),(10,[0,1,-10,-1,0,10]),(10,[-4,3,10,3,10,10]),(1,[1]*6)]
for den,row in kern:
 K=[[row[r] for r in rr]for rr in R]
 c=F(sum(x*x for x in K[0]),den)
 assert c>0 and all(sum(x*y for x,y in zip(ki,kj))==c*v for ki in K for v,kj in zip(ki,K))
# Each price (j,p,l) means l*K_j times g^p; indices start at 0.
def L(s):return [F(x)for x in s.split()]
keys=[(0,0),(0,1),(1,0),(2,0),(3,0),(3,1),(4,1)]
tabs={17:L('14/3 51/2 7 35/6 5/2 255/14 51/7'),18:L('140/33 357/22 49/11 245/66 5/2 255/22 51/11'),19:L('29/5 51/5 14/5 0 2 0 51/5'),20:L('28/5 0 0 0 0 0 51/5')}
allcaps=[];checks=0
for l,w in tabs.items():
 for i,(a,b) in enumerate(roles):
  t=a-b
  for s in range(l+1,30):
   o=25-2*t-s;g=F(316-56*t-16*s,204)
   if 0<=o<=21 and abs(g)<=1:
    val=sum(v*F(kern[j][1][i],kern[j][0])*g**p for (j,p),v in zip(keys,w));assert val<=-1,(l,i,s,val)
    checks+=1
 cap=1+sum(w);allcaps.append(int(cap));print('distance >',l,'rational cap',cap,'integer',int(cap))
assert allcaps==[72,48,32,16]
# Extra rank-free geometric consequences; in the no228/230 domain same
# near labels cannot have distance 18 or larger.
w=L('4 34/3 28/9 10/3 20/9 0 17/3')
for i,(a,b) in enumerate(roles):
 for s in range(20,30):
  t=a-b;g=F(316-56*t-16*s,204)
  if a==2 or abs(g)>1 or not 0<=25-2*t-s<=21:continue
  assert sum(v*F(kern[j][1][i],kern[j][0])*g**p for (j,p),v in zip(keys,w))<=-1
assert 1+sum(w)==F(92,3)
# Independent finite local checks, not a list of hypothetical graphs.
for j in range(3):
 for k in range(3):
  for A in combinations((0,1),j):
   for B in combinations((0,1),k):
    if set(A)&set(B):continue
    if all(0<=2-(x in A)-(x in B)<=1 for x in (0,1)):assert set(A)^set(B)=={0,1}
assert min(sum(comb(i,2)for i in q)for q in product(range(5),repeat=5)if sum(q)==12)==9>comb(4,2)
assert min(sum(comb(i,2)for i in q)for q in product(range(5),repeat=6)if sum(q)==12)==6==comb(4,2)
print('PASS five exact 84x84 PSD kernels;',checks,'unrestricted pair inequalities; five distance caps; hat and shore budgets.')
