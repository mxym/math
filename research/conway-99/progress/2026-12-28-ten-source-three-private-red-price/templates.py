from itertools import combinations,permutations,product
from collections import Counter
E=list(combinations(range(8),2));P={p:i for i,p in enumerate(E)}
TR={sum(1<<P[j]for j in combinations(c,2)):sum(1<<i for i in c)for c in combinations(range(8),3)};inc=[[k for k in TR if k>>i&1]for i in range(28)]
def perms():
 for sig in permutations(range(2)):
  for o in product(range(2),repeat=2):
   for p in permutations(range(4,8)):
    yield tuple(x for i,b in zip(sig,o)for x in(2*i+b,2*i+1-b))+p
ps=list(perms());es=[tuple(P[tuple(sorted((p[i],p[j])))]for i,j in E)for p in ps]
def image(a,p):return sum(1<<p[i]for i in range(8)if a>>i&1)
def gen():
 rm=(P[0,1],P[2,3]);free=set(range(28))-set(rm);L=[];seen=set();c=Counter()
 for ex in combinations(sorted(free),2):
  if ex in seen:continue
  os={tuple(sorted(p[i]for i in ex))for p in es};seen|=os
  st=[i for i,p in enumerate(es)if tuple(sorted(p[i]for i in ex))==ex]
  allfree=free-set(ex);odds={i for i in range(8)if sum(i in E[j]for j in allfree)%2}
  S=set()
  for pairs in combinations(sorted(allfree),3):
   if pairs in S:continue
   if {i for i in range(8)if sum(i in E[j]for j in pairs)%2}!=odds:continue
   orbit={tuple(sorted(es[p][i]for i in pairs))for p in st};S|=orbit
   rem=allfree-set(pairs)
   deg=sorted(sum(i in E[j]for j in pairs)+sum(i in E[j]for j in rem)//2 for i in range(8))
   if deg!=[2,3,3,3,4,4,4,4]:continue
   st2=[ps[p] for p in st if tuple(sorted(es[p][i]for i in pairs))==pairs]
   seq=[];seen2=set();head=[sum(1<<v for v in E[j])for j in pairs]
   def visit(m):
    if not m:
     row=tuple(sorted(seq));c['raw']+=len(os)*len(orbit)
     if row in seen2:return
     for p in st2:seen2.add(tuple(sorted(image(v,p)for v in seq)))
     L.append(tuple(sorted(head+seq)));return
    z=(m&-m).bit_length()-1
    for u in inc[z]:
     if m&u==u:seq.append(TR[u]);visit(m^u);seq.pop()
   visit(sum(1<<i for i in rem))
 return L,c
if __name__=='__main__':
 ds,c=gen();print('#',len(ds),c)
 for f in ds:print(len(f),*f)
