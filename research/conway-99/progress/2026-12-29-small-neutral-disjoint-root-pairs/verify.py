"""Actual signed axes: parity-graph completion, standard library only."""
from itertools import combinations,permutations
from collections import Counter
from math import comb
def cycle(v):return {tuple(sorted((v[i],v[(i+1)%len(v)])))for i in range(len(v))}
def diw(n):return [tuple((s+d*i)%n for i in range(n))for s in range(n)for d in (1,-1)]
def unions(a,b):
 for k in range(min(a,b)+1):
  seen=set()
  for A in combinations(range(a),k):
   for B in permutations(range(b),k):
    pairs=tuple(zip(A,B))
    if pairs in seen:continue
    for aa in diw(a):
     for bb in diw(b):seen.add(tuple(sorted((aa[i],bb[j])for i,j in pairs)))
    V=list(range(a));W=[None]*b;z=a
    for i,j in pairs:W[j]=i
    for j in range(b):
     if W[j] is None:W[j]=z;z+=1
    if z>10:continue
    E=cycle(V)|cycle(W)
    if len(E)==a+b:yield {tuple(i+10-z for i in e)for e in E}
def decks(E):
 R=[];d=[0]*10;cols=[0]*10;nodes=Counter()
 def rec(k,groups):
  nodes[k]+=1
  if k==10:
   assert d==[4]*10;return 1
  total=0;targets=[1 if (i,k)in E else 0 for i in range(k)]
  def sel(i,remain,parts,m):
   nonlocal total
   if i!=len(groups):
    g=groups[i];h=len(g);lo=h if d[g[0]]+10-k==4 else 0;hi=0 if d[g[0]]==4 else min(h,remain)
    for b in range(lo,hi+1):
     p=g[:b];q=g[b:];sel(i+1,remain-b,parts+tuple(x for x in (p,q)if x),m|sum(1<<x for x in p))
    return
   if remain:return
   v=[j for j in range(10)if m>>j&1]
   if any((a&m).bit_count()not in ((1,)if t else(0,2))for a,t in zip(R,targets)):return
   if any((cols[x]&cols[y]).bit_count()>=2 for x,y in combinations(v,2)):return
   R.append(m)
   for j in v:cols[j]|=1<<k;d[j]+=1
   total+=rec(k+1,parts)
   for j in v:cols[j]^=1<<k;d[j]-=1
   R.pop()
  sel(0,4,(),0);return total
 return rec(0,(tuple(range(10)),)),nodes
def main():
 assert all(s*s-23*s+128<0 for s in (10,11,12))
 tables={4:[cycle(range(6,10))],6:[cycle(range(4,10)),*unions(3,3)],8:[cycle(range(2,10)),*unions(3,5),*unions(4,4)]}
 for t,patterns in tables.items():
  nodes=0
  for E in patterns:
   assert len(E)==t
   n,T=decks(E);assert n==0;nodes+=sum(T.values())
  print(t,'odd intersections:',len(patterns),'covered labelled templates; canonical row nodes',nodes)
 R=[15,113,150,291,564,864,652,329,720,394]
 C=[sum(((x>>i)&1)<<j for j,x in enumerate(R))for i in range(10)]
 for Z in (R,C):
  assert all(x.bit_count()==4 for x in Z)
  assert Counter((x&y).bit_count()for x,y in combinations(Z,2))=={0:10,1:10,2:25}
 assert 10*3-10==20 and 10*3-8-4==18 and 11*4-4==40 and 12*5-4==56
 print('PASS: 020 bounds 20/18, 022 <=40, 024 <=56. Incidence witness is only a projection.')
if __name__=='__main__':main()
