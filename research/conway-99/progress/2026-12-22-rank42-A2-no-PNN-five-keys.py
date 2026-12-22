"""
# All-six-PNN-free A2: nine to five
Continue the signed masks notation and the nine-key list of d13df4a. For each one of the six signed private classes assign its six normal rows (vertices, with permutations among identical labels irrelevant) masked by their six permitted far stations. Each of the six far stations is incident twice. A row sees h_i contacts among its own opposite F_i and sees h_j,h_k in the two other same-sign classes; the equality h_i+h_j=1+[neighbor in chamber j has mismatched sign] and its k version force both crossover signs. There are exactly two mismatching rows toward each other chamber. No two distinct rows from the same class can have two common far points: they already share the chamber root and graph pair codegree is at most two. All masks are multisets, so the empty mask and singleton masks may repeat. The selected far stations induce degree at most one as they lie in a single neighborhood; for a pair x,y of such far stations its already consumed common neighbors among the twelve far points plus our new row must be ≤2−[xy]. These tests are exactly choices() (it returns *all* possible group multisets, not one witness).

Crucially a mismatched pair joining C_i^s to C_j^(−s) has common eligible far points only in Q=F_i^(−s)∪F_j^s, of size four. Both ends see two positions of Q, by the preceding equality. On the remaining axis k their signed b_k are identical (n_i and n_j have opposite k coordinate and the signs are opposite). In the orientation for which both are negative, every point of Q is positive. Consequently if the two rows meet any common far point their physical edge is capped by a positive station and the forbidden PNN occurs. Their masks in Q thus partition it into two disjoint pairs. Enforce existence of a perfect matching of the two mismatched rows of each group to those of the other group with complementary pairs; additionally the four corresponding same-sign rows must form a perfect matching whose paired rows share at most one far neighbor (an adjacent graph pair has exactly one common neighbor).

For every far pair x,y the total allowable number of common private neighbors is at most 2−[xy]−|N_F(x)∩N_F(y)|. Count the occurrences over all six class multisets; in each private class at most one row can see this pair, hence simple bit-counting enforces the cap. Moreover no two rows of opposite signed classes in the *same* chamber may share a far pair, since they already both see the root. These necessary-only tests, evaluated by the accompanying dependency-free 80-line integer enumeration, eliminate four of the previous nine keys. The other five (666;6710886,6710937,6723177), (777;8947848), (151515;0) retain at least one allocation obeying just these tests; they need not come from a graph. In 666;6723177 each of the six signed private classes has only one far-mask multiset. This proves a conditional subcase reduction, not exclusion of all A2 or the whole rank.

Independent standard-library replay matched all nine outcomes and verified the simplified far-key restoration against the original pinned case2 source for every input. The one-multiset result for the sixth key is not a realization.

"""
from itertools import combinations,product, permutations
from functools import lru_cache
def pc(n): return n.bit_count()
def nodes(n,m): return [i for i in range(n) if m>>i&1]
def restore(d,cc,code):
 assert d==0
 G={(i,s):[4*i+2*(s<0)+b for b in range(2)] for i in range(3)for s in (1,-1)}
 a=[0]*12
 def setblock(mask,pairs):
  for j,(x,y) in enumerate(pairs):
   if mask>>j&1: a[x]|=1<<y; a[y]|=1<<x
 for i in range(3):setblock(cc[i],product(G[i,1],G[i,-1]))
 setblock(code,[p for s in (1,-1)for i,j in combinations(range(3),2)for p in product(G[i,s],G[j,s])])
 return a,None,G
def choices(A,G,i,s):
 inds=[G[i,-s],G[(i+1)%3,s],G[(i+2)%3,s]]
 X=sum(inds,[]); lists=[]
 for m in range(64):
  ys=[X[z] for z in nodes(6,m)];b=sum(1<<z for z in ys)
  h=[pc(m>>(2*j)&3)for j in range(3)]
  if min(h[0]+h[1],h[0]+h[2])<1 or max(h[0]+h[1],h[0]+h[2])>2:continue
  # a site's selected far-neighbors induce a matching (edges have exactly one cap)
  if any(pc(A[y]&b)>1 for y in ys):continue
  if any(pc(A[x]&A[y])+1>2-(A[x]>>y&1)for x,y in combinations(ys,2)):continue
  lists.append((m,b))
 def rec(start,rs,d,used,mismatch):
  if len(rs)==6:
   if d==[2]*6 and mismatch==(2,2):yield tuple(rs)
   return
  cnt=6-len(rs)
  for k in range(start,len(lists)):
   m,b=lists[k];vs=nodes(6,m)
   if any(d[z]>=2 for z in vs)or any(d[z]+cnt-1<2 for z in range(6)if z not in vs):continue
   if any(pc(b&old)>1 for old in rs):continue
   h=[pc(m>>(2*j)&3)for j in range(3)];mm=tuple(x+(h[0]+a==2) for x,a in zip(mismatch,h[1:]))
   if max(mm)>2:continue
   dd=[v+(j in vs)for j,v in enumerate(d)]
   yield from rec(k+(pc(m)>1),rs+[b],dd,used,mm)
 return list(rec(0,[],[0]*6,0,(0,0)))

def run(cc,key):
 A,_,G=restore(0,cc,key);sorts=list(G)
 opts=[choices(A,G,i,s) for i,s in sorts]
 pairs=list(combinations(range(12),2))
 budget=[2-(A[x]>>y&1)-pc(A[x]&A[y]) for x,y in pairs]
 one=sum(1<<t for t,q in enumerate(budget)if q<2)
 def bm(i,s):return sum(1<<x for x in G[i,s])
 def lift(g,opt):
  i,s=sorts[g]; b=sum(1<<t for t,(x,y) in enumerate(pairs)if any((m>>x&m>>y)&1 for m in opt))
  cross=[]
  for j,t in sorts:
   Q=bm(i,-s)|bm(j,s)
   cross.append(tuple(m for m in opt if (pc(m&Q)==2)==(s!=t)) if i!=j else opt)
  return b,cross
 lifts=[[lift(g,opt) for opt in os]for g,os in enumerate(opts)]
 def compatible(g,n,h,r):
  i,s=sorts[g];j,t=sorts[h];b,c=lifts[g][n];d,e=lifts[h][r]
  if b&d&one:return False
  if i==j:return not(b&d)
  X=c[h];Y=e[g];assert len(X)==len(Y)==(2 if s!=t else 4)
  if s!=t:
   Q=bm(i,-s)|bm(j,s)
   return any(all(not(a&z) and (a|z)&Q==Q for a,z in zip(X,P)) for P in permutations(Y))
  return any(all(pc(a&z)<=1 for a,z in zip(X,P)) for P in permutations(Y))
 @lru_cache(None)
 def ok(g,n,h,r):return compatible(g,n,h,r)
 def dfs(dom,once,twice):
  if not dom:return True
  g=min(dom,key=lambda z:len(dom[z]))
  for n in dom[g]:
   b=lifts[g][n][0]
   if b&twice:continue
   D={j:[r for r in dom[j]if ok(g,n,j,r)]for j in dom if j!=g}
   if all(D.values())and dfs(D,once|b,twice|(b&once)):return True
  return False
 res=dfs({g:list(range(len(opt))) for g,opt in enumerate(opts)},0,0)
 print(cc,key,list(map(len,opts)),res)
 return res
assert [run(cc,k)for cc,k in [((6,6,6),6710886),((6,6,6),6723174),((6,6,6),6710937),((6,6,6),6723990),((6,6,6),6710889),((6,6,6),6723177),((6,6,6),6711705),((7,7,7),8947848),((15,15,15),0)]]==[True,False,True,False,False,True,False,True,True]
print('VERIFIED NINE -> FIVE NECESSARY KEYS')
