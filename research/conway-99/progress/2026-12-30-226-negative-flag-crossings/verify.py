"""Independent exact local accounting. No test of existence of an SRG."""
from itertools import combinations
from collections import Counter
from math import comb

Y=range(12); a,alpha=12,13; near=tuple(range(14))
edges={tuple(sorted((j,j^1))) for j in near}
def parents(t):return tuple(sorted(t))
far={t for t in combinations(near,2) if t not in edges}
assert len(far)==84
q=[parents((alpha,j)) for j in Y]; u=[parents((a,j)) for j in Y]
assert len(set(q+u))==24 and set(q+u)<=far
links=0
for i in Y:
 for pi in Y:
  if parents((i,pi)) not in far:continue
  parents_s={i,pi}
  for j in Y:
   if j==i:continue
   parents_q=set(q[j]); d=[0]*14; d[a]=3; d[alpha]=-1
   b=[(k==a)-(k==i) for k in near]
   c=[(k==a)-(k==j) for k in near]
   S=[v+w-z for v,w,z in zip(b,c,d)]
   W=[v-w-(k in parents_q) for k,(v,w) in enumerate(zip(b,c))]
   f=[v+(k in parents_s) for k,v in enumerate(W)]
   assert S[alpha]==1 and {k for k in near if S[k]==-1}=={a,i,j} and sum(map(abs,S))==4
   assert {k for k in near if W[k]}=={alpha,i} and sum(W)==-2
   assert f[alpha]==-1 and f[pi]==1 and sum(map(abs,f))==2
   assert parents((alpha,i)) not in edges and parents((alpha,pi)) not in edges
   links+=1
print('signed star reconstructions:',links)

hist=Counter()
# arbitrary allowed actual negative link at a, including common z (index zero)
# and its zero mate (index one); both have 8 negatives and at most 2 NN.
neg=[]
for t in combinations(range(2,14),7):
 n=frozenset({0,*t}); e=sum(x in n and y in n for x,y in edges)
 if e<=2:
  assert sum(x not in n and y not in n for x,y in edges)==e-1
  neg.append(n)
for b in neg:
 for c in neg:
  ell=len(b&c)-1; zn=set(near)-b-c
  assert 2<=ell<=7 and len(zn)==ell-1 and 1 in zn
  assert sum(x in zn and y in zn for x,y in edges)<=1
  hist[ell]+=1
print('negative links per input:',len(neg),'joint overlaps:',sorted(hist.items()))

profiles=[]
for ell in hist:
 for m in (0,1):
  p=ell-m
  bound=(comb(p,2) if m else comb(p-1,2)+min(6,2*(p-1)))
  for d in range(bound+1):
   r=25-p-d
   if r<13 or m and r<14:continue
   assert 83-2*r==33+2*p+2*d
   assert 1<=p<=7 and r<=24 and (m or r<=23)
   assert 2*r-5==2*r+23-28
   if m: assert 2*r-14==(2*r-5)+23-2*(7*2+2)
   profiles.append((m,r,p,d))
assert max(p for _,_,p,_ in profiles)==7 and min(p for _,_,p,_ in profiles)==1
print('charge / double / costs:',len(profiles),'profiles')

# Count all possible license populations for p>=2 after only pairwise
# common-neighbor capacity, or exact subset compatibility for p>=4.
def licenses(p,d):
 if p==1:return 10
 if p==2:return 20-4*d
 if p==3:
  return max(2*x+3*y for x in range(7) for y in range(3)
             if x+3*y<=6 and y<=1)
 if p>=4:
  subs=[set(range(p))-{j} for j in range(p)]+[set(range(p))]
  val=0
  for k in range(len(subs)+1):
   for fam in combinations(subs,k):
    if all(len(u&v)<=2 for u,v in combinations(fam,2)):
     val=max(val,sum(map(len,fam)))
  return val
for m,r,p,d in profiles:
 cap=licenses(p,d)
 assert 0<=cap<=20 and cap==({1:10,2:20-4*d,3:12,4:12}.get(p,p))
print('license maxima by p:',[licenses(p,0) for p in range(1,8)])
g=7944;H=1386*12//2-g
assert H==372 and 2*8316==12*1386
assert (8*g-22*H,4*g-22*H)==(55368,23592)
assert (55368+39)//40==1385
print('ordered/isolated lower, distinct charge-three floor:',55368,23592,1385)
