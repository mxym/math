"""Exact finite marked support packing; no solver is called."""
from itertools import combinations,permutations
from collections import Counter
BITS=('0000010000000010110010101101','0000010010001110100110110101')
def pc(x):return x.bit_count()
def bits(x):
 while x:
  a=x&-x;yield a;x-=a
def ids(x):return (a.bit_length()-1 for a in bits(x))
def base(t):
 G=[[0]*8 for i in range(8)]
 for (i,j),b in zip(((i,j) for i in range(8)for j in range(i)),BITS[t]):G[i][j]=G[j][i]=1-2*int(b)
 V=[];S=[]
 for k in (3,4):
  for a in combinations(range(8),k):
   if not all(G[i][j]==G[i][a[0]]*G[j][a[0]] for i,j in combinations(a[1:],2)):continue
   for sign in(-1,1):
    v=[0]*8;v[a[0]]=sign
    for i in a[1:]:v[i]=sign*G[a[0]][i]
    V.append(v);S.append(sum(1<<i for i in a))
 for a in combinations(range(8),5):assert any(G[i][j]!=G[i][a[0]]*G[j][a[0]] for i,j in combinations(a[1:],2))
 P=sorted({a for a in S if pc(a)==3});ALL=(1<<len(V))-1
 owner={a:sum(1<<i for i,b in enumerate(S)if a&b==a)for a in P}
 ban=[]
 for v,a in zip(V,S):
  mask=0
  for j,(w,b) in enumerate(zip(V,S)):
   ov=a&b
   if pc(ov)>=3 or pc(ov)==2 and any(v[i]==w[i] for i in ids(ov)):mask|=1<<j
  ban.append(mask)
 return G,V,S,P,owner,ban,ALL
def cover(ask,ban,allmask,jobs=False):
 # Branch on the first selected site in the least-supported outstanding requirement.
 req=tuple(sorted(set(ask)));picked=[];nodes=0
 def recurse(active,rest,cur):
  nonlocal nodes
  nodes+=1
  if not active:
   if not jobs:return True
   if not rest:picked.append(cur);return False
   v=rest&-rest;recurse((),rest^v,cur);recurse((),rest&~ban[v.bit_length()-1],cur|v);return False
  best=min((r&rest for r in active),key=pc)
  for v in bits(best):
   if recurse([r for r in active if not v&r],rest&~ban[v.bit_length()-1],cur|v):return True
   rest^=v
  return False
 status=recurse(req,allmask,0)
 return picked if jobs else status
def calc(t,extended=True):
 G,V,S,P,own,ban,ALL=base(t)
 eight=(((0,2),(0,3),(1,4),(1,5),(2,6),(3,7),(4,6),(5,7)),((0,1),(0,3),(1,4),(2,6),(2,7),(3,4),(5,6),(5,7)))[t]
 for u in S:
  n=sum(u>>i&u>>j&1 for i,j in eight);k=pc(u);assert n>= (1 if k==3 else (2 if not t else 4))
 q=sum(1<<i for i,s in enumerate(S)if pc(s)==4)
 def mc(m):
  if not m:return 0
  u=m&-m;return max(mc(m^u),1+mc(m&~ban[u.bit_length()-1]))
 mq=mc(q);assert (len(P),mq)==((32,4),(24,2))[t]
 assert (16+(2*mq if not t else 0))==len(P)-8
 dis=[own[a]|own[b]for a,b in combinations(P,2)if not a&b];assert not cover(dis,ban,ALL)
 pair_tot=[];same=[];diff=[]
 for x,y in combinations(P,2):
  m=x&y
  if pc(m)!=2:continue
  h=next(ids(m));a=next(ids(x^m));b=next(ids(y^m))
  Q=own[x]|own[y];pair_tot.append((m,Q));(same if G[h][a]*G[h][b]*G[a][b]>0 else diff).append(Q)
 if t==0:
  for i,j in combinations(range(8),2):
   v=(1<<i)|(1<<j);assert not cover([q for m,q in pair_tot if m!=v],ban,ALL)
  for a in(same,diff):assert not cover(a,ban,ALL)
  return
 records=cover([q for m,q in pair_tot],ban,ALL,True)
 print("type II cap-one signed records:",len(records),Counter((sum(pc(S[j])==3 for j in ids(v)),sum(pc(S[j])==4 for j in ids(v)))for v in records),flush=True)
 return G,V,records
if __name__=="__main__":
 calc(0);calc(1)
