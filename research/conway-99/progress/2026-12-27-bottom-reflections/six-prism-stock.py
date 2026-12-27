#!/usr/bin/env python3
"""Exact station parity, endpoint census and six-cycle word enumeration."""
from itertools import product, combinations, permutations
from collections import Counter
def C2(k): return k*(k-1)//2
def canon(a,b):return tuple(sorted((a,b)))
def deg(E,j):return sum(j in a for a in E)
t=Counter()
for cs in product((0,1),repeat=4):
 cross={(a,4+b) for (a,b),x in zip(product((0,1),repeat=2),cs) if x}
 k=len(cross)
 if k>2:continue
 es={(0,1),(2,3),(4,5)}|cross
 d=[deg(es,j)for j in range(6)]
 ext1=84-2*len(es);ext2=30-len(es)-sum(map(C2,d))
 lower=ext1-2*ext2+sum(x%2==0 for x in d)
 norm=8+14*k
 typ='C4' if all(deg(cross,j)==1 for j in (0,1,4,5)) else 'star' if k==2 else 'other'
 t[k,typ,lower,norm]+=1
 if k<2:assert lower>norm
 else:
  assert lower==norm
  if typ=='star':assert max(deg(cross,j)for j in range(6))==2
assert t=={(0,'other',24,8):1,(1,'other',30,22):4,(2,'C4',36,36):2,(2,'star',36,36):4}
print('Three-step parity and all labelled cross shapes:',dict(t))
assert 25+25-2*(21-7*2)==36
assert {k for k in range(3)if -3-7*k>=-14}=={0,1}
def words(adj,root=-1):
 pulses=[3*(root>=0 and root//2==i)-sum(s//2==i for s in adj)for i in range(6)]
 out=[]
 for a in (-1,0,1):
  v=[a]
  for b in pulses:v.append(b-v[-1])
  if v[-1]!=v[0]or max(map(abs,v))>1:continue
  if root>=0 and any(v[t]!=1 for t in (root//2,(1+root//2)%6)):continue
  out.append(tuple(v[:6]))
 return out
R=[set()for p in range(12)]
for p,q in combinations(range(12),2):
 if p//2==q//2 or (p//2%2==q//2%2 and p%2==q%2):R[p].add(q);R[q].add(p)
E=(0,2,4);O=(1,3,5);S=[('root',i) for i in range(12)];N=list(R)
for e in E:S.append(('cap',e));N.append({2*e,2*e+1,2*((e+3)%6),2*((e+3)%6)+1})
for e,f in product(E,O):
 for a,b in product(range(2),repeat=2):
  for t in range(1 if (e-f)%6==3 else 2):
   S.append(('single',e,f,a,b,t));N.append({2*e+a,2*f+b})
for t in range(24):S.append(('blind',t));N.append(set())
assert len(N)==99 and Counter(map(len,N))=={3:12,4:3,2:60,0:24}
for i in range(12):assert sum(i in x for x in N)==14
for i,j in combinations(range(12),2):assert sum({i,j}<=x for x in N)==2-int(i in N[j])
for r,n in zip(S,N):
 w=words(n,r[1] if r[0]=='root' else -1);assert w
 if r[0] in ('root','cap'):assert len(w)==1 and w[0].count(1)==2
 elif r[0]=='blind':assert min(x.count(1)for x in w)==0
 elif r[0]=='single':
  if (r[1]-r[2])%6==3:assert len(w)==2 and all(x.count(1)==1 for x in w)
  else:assert len([x for x in w if x.count(1)==0])==1
Ys=[]
for ph in range(8):
 F=[]
 for r,n in zip(S,N):
  w=words(n,r[1] if r[0]=='root' else -1)
  if r[0]=='single' and (r[1]-r[2])%6==3:
   side=bool(r[3]^r[4]^(ph>>(r[1]//2)&1));w=[x for x in w if (x[(r[1]+2)%6]==1)==side]
  elif len(w)>1:w=[x for x in w if x.count(1)==min(y.count(1)for y in w)]
  assert len(w)==1;F.append(w[0])
 assert all(sum(x[i]==1 for x in F)==7 and sum(x[i]==-1 for x in F)==18 for i in range(6))
 for r in range(12):
  assert all(sum(F[u][j]for u,x in enumerate(N) if r in x)==-4*F[r][j]-2 for j in range(6))
 Ys.append(tuple(F))
assert len(set(Ys))==8
print('PASS: twelve pivot vertices, three common caps, sixty singletons, twenty-four blind sites; eight possible field arrays, all six populations and all root equations checked.')
for F,G in combinations(Ys,2):
 sig=[]
 for i in range(6):
  dif=[f[i]-g[i]for f,g in zip(F,G)]
  assert set(dif)<={-1,0,1}
  q=dif.count(1);assert q==dif.count(-1) and q in (2,4,6)
  assert q<4 or q*C2(4)>2*C2(q)
  sig.append(q)
 assert len(set(sig))==1
assert all(2*C2(t)<=5*t for t in range(7))
print('PASS: 28 unequal array pairs in six cyclic positions; at most one true cycle per prism pair, at most six prisms per signature.')
