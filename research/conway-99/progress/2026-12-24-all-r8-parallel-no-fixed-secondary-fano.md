# No fixed-secondary Fano exchange between parallel rooted radius-eight edges

Zhang, Yongxian

This applies to **every** unordered pair of genuine 337s in a common good slot with half squared distance eight, including those not in any triangle or matched-cube frame. Fix its physical neutral 016 direction, orient it as δ=1_S−1_T, and fix the common positive root p. The other two positives are u∈S of b and v∈T of c=b−δ. The orientation is only a way of labelling the two ends. For another edge in this same direction at p, its rooted four-neighbor slot may be completely different. Write its corresponding ends b',c' and secondaries u',v'. The following are necessary:
1. If b−b'=c−c' is a Fano (norm 14), then **both** u≠u' and v≠v'. Furthermore both uv and u'v' are nonedges.
2. In particular the exchange is impossible at fixed (δ,p,u,v); every actual radius-eight edge with *adjacent* secondaries has **zero** radius-seven neighbors in the entire same-(δ,p) family. These are statements on actual physical edges, not an exclusion of all radius-eight edges or of rank 38.

Indeed the Fano difference on S is 1_u−1_u' and on T is 1_v−1_v'. If exactly one changes, the unsigned Fano support has δ-sum ±2, excluded by the [rank-free signed mass bound](https://github.com/mxym/math/commit/1678e956f042a4fe8ccd210bef0ba7e4f192006c). If both change, u,v have the same Fano sign, as do u',v', so neither pair is an edge. We exclude neither-changing below.

## The two physical cost-21 fields

Suppose u,v unchanged. The Fano is disjoint from S∪T and p. By the [same-positive lifting theorem](https://github.com/mxym/math/commit/4b98843e3a16ccb6428fc7a6937bb5b8f9689d1d), if W is its fifteen-point blind set there is a choice of Fano shore F− such that adding 1_(W∪F−) to both b and c gives two true 121s. Both original positive pairs avoid this coclique. The Fano shore F− consists of seven common negative sites of b and c; the opposite shore is zero in b and c. Each 121 has sixteen independent negatives, exactly five positives, with its *unique* positive edge between one old and one added positive. This uses the actual two same-positive Fano exchanges for b,b' and c,c', whose negatives on F− agree as the 016 vanishes there. The [actual E8 inverse](https://github.com/mxym/math/commit/68720c6a) gives p blind to the switch. The set N of 28 common exterior negatives is disjoint from S,T,p. In indicator notation
```
 b=1_p+1_u+1_v−1_T−1_N,    c=1_p+1_u+1_v−1_S−1_N.
```
Define B=W∩(S∪T), and write k=|B∩S|=|B∩T|; equality follows from the signed mass identity since the Fano misses both shores. The [actual 016 C8 matrix](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md) has four ones per row and two distinct rows intersect once or twice, as do columns. Any three S sites cover at least 12−3·2=6 of T, so cannot simultaneously avoid three T sites. Since B is independent, k≤2.

Split N into F−, I=N∩W, and J=N without these two subsets; let K=W outside B∪I. Exactly nineteen negative sites are removed from b by the lift to a 121. These include seven in F−, k in T∩B (v is not blind), and all I. Thus |I|=12−k, |J|=9+k, |K|=3−k. The two 121s imply J is independent and any member's neighbors in S∪T are confined to B∪{u,v}. The adds unique-edge condition gives j=d_K(p)∈{0,1}, d_K(u)=d_K(v)=1−j: the added positives of the b-lift are K and S∩B (none of the latter can meet p or u); of the c-lift they are K and T∩B. Write a=[u∼v], b_u=d_B(u), b_v=d_B(v).

## The exact shadow and small exhaustive cover

For any exterior y let h=d_S(y)=d_T(y)∈{0,1,2}, d=[p∼y]. The actual source equation gives
```
 d_N(y)=d+[u∼y]+[v∼y]−h+6+4b(y).
```
On U=S∪T the values are d_N(s)=2+[s∼v] for s∈S except u, d_N(u)=6+a; exchange S,u and T,v for the other shore. For y∈J its only Fano-negative neighbor is its one contact in F−, and all its remaining N-neighbors are in I. It sees three W vertices. Because d_B(y)+[u∼y]+[v∼y]=2h, we obtain d_I(y)=1+d+h−d_B(y), d_K(y)=2−d−h. At p, d_N=10, there is one F− neighbor and 3−j in I, so d_J(p)=6+j. At u, d_N=6+a, d_I=2+j−b_u, hence d_J(u)=3+a−j+b_u; interchange u,v for v. All N-neighbors of each member of B belong to J. In particular its d_J is 2 plus its adjacency to the opposite secondary. Now
```
 2 Σ_J h = Σ_B d_J + d_J(u)+d_J(v),
 Σ_J h = 2k+3+a−j+b_u+b_v.
```
We have Σ_N h=24 by summing d_N on S; Σ_(F−) h=8−k because each Fano-visible site in S sees one member of F−. Also Σ_(I∪K) h=24−7k: each of the 8−k visible S sites sees three W, the other k see none, and k stations of B∩T supply four of these incidences each. Subtracting yields the key
```
 Σ_K h=11−6k+a−j+b_u+b_v ≤ 2(3−k).
```
Thus k=0 is excluded. At k=1 necessarily a=0,j=1,b_u=b_v=0, and the two K sites both have height two. At k=2 there is just one K. Moreover for each s∈U outside B,u,v, J has no neighbor at s. Hence d_I(s)=d_N(s)−1 and
```
 d_K(s)=2−d_(B∪{u,v})(s).
```
At B the K-degree is zero; at u,v it is 1−j. This fixes every K-column sum **before** any embedding search.

Use the published single 016 incidence matrix (column bit masks 53,77,83,106,154,166,169,212). Each height-two vertex meets a *deficient* pair on either shore: its two S sites have exactly one shared T-neighbor, since the actual graph has exactly two common neighbors for these nonadjacent sites. The other common neighbor is this very height-two site. Thus two different H vertices cannot select the same S-pair or the same T-pair. Enumerate B,u,v,j, then the K shadows with the displayed margins. There are 96 unordered covers for each k. Assign the j neighbors of p among K; add p,K to the 16 sites and test codegrees. For J, each individual member chooses the same number h∈{0,1,2} from each side of B∪{u,v}, a bit d for its adjacency to p, and exactly 2−d−h contacts in K. Its required column margins at the core vertices are as above; at a K site z its margin is d_J(z)=6+[z∼p]+d_{u,v}(z)−h(z), since z is blind, b(z)=0, and it meets no I or F−. Enforce all remaining two-walk quotas and the necessary codegree bound for any two J members. Enumerating multisets of these masks yields **zero** covers on all 192 raw rooted assignments for k=1 and all 96 for k=2. This is a necessary-count contradiction, not an inference from unmarked rank assumptions or a floating-point search. The checker takes less than a few seconds, Python 3.10+.
```python

from itertools import product,combinations
from collections import Counter
C=int.bit_count;rows=[sum(1<<j for j,x in enumerate([53,77,83,106,154,166,169,212]) if x>>i&1)for i in range(8)]
adj=[p<<8 for p in rows]+[53,77,83,106,154,166,169,212];I=range(8);J=range(8,16)
def bits(s):return [j for j in range(16)if s>>j&1]
def sub(ii,k):return [sum(1<<j for j in t)for t in combinations(ii,k)]
pair=lambda s:C(adj[bits(s)[0]]&adj[bits(s)[1]])==1
def ext(s):
 p,t=s&255,s&65280;h=C(p)
 if h!=C(t)or h>2:return False
 return h<2 or pair(p)and pair(t)
def loop():
 ct=Counter();c1=[];c2=[]
 for k in [1,2]:
  for BS,BT in product(sub(I,k),sub(J,k)):
   B=BS|BT
   if any(a&B for i,a in enumerate(adj)if B>>i&1):continue
   for u,v in product((i for i in I if not(B>>i&1)),(j for j in J if not(B>>j&1))):
    X=(1<<u)|(1<<v);a=(adj[u]>>v)&1;d1=C(adj[u]&B);d2=C(adj[v]&B)
    for j in (0,1):
     hsum=11-6*k+a-j+d1+d2
     if not 0<=hsum<=2*(3-k):continue
     ct[k,'shape']+=1
     r=[0 if (B>>i)&1 else 1-j if X>>i&1 else 2-C(adj[i]&(X|B))for i in range(16)]
     if min(r)<0 or max(r)>3-k:continue
     if sum(r)!=2*hsum:raise ValueError(r)
     if k==2:
      s=sum(1<<i for i,z in enumerate(r)if z)
      if not ext(s):continue
      ct[k,'cover']+=1;c2.append((BS,BT,u,v,j,s));continue
     r1=sum(1<<i for i,z in enumerate(r)if z);r2=sum(1<<i for i,z in enumerate(r)if z>1)
     for p,t in product(sub(bits(r1&255),2),sub(bits(r1&65280),2)):
      s=p|t;w=r1^(s&~r2)
      if s>w or r2&~s or not ext(s)or not ext(w):continue
      if C(s&w)>2 or C(s&w&255)==2 or C(s&w&65280)==2:continue
      ct[k,'cover']+=1;c1.append((BS,BT,u,v,j,s,w))
 assert [ct[1,'shape'],ct[2,'shape'],len(c1),len(c2)]==[80,1232,96,96]
 print(ct)
 return c1,c2

def jcore(rec,hh):
 BS,BT,u,v,j,*H=rec;k=C(BS);K=len(H);q=16+K;B=BS|BT;X=(1<<u)|(1<<v);a=(adj[u]>>v)&1
 G=adj[:]+list(H)+[0]
 for i,s in enumerate(H,16):
  for z in bits(s):G[z]|=1<<i
  if i-16==hh:G[i]|=1<<q;G[q]|=1<<i
 if any(C(G[i]&G[l])>2-(G[i]>>l&1)for i,l in combinations(range(q+1),2)):return
 rk=[2+C(adj[i]&X) if B>>i&1 else 3+a-j+C(adj[i]&B)if X>>i&1 else 0 for i in range(16)]
 for i,s in enumerate(H,16):rk.append(6+int(i-16==hh)+C(s&X)-C(s&255))
 rk.append(6+j)
 rr={(i,z):2-(G[i]>>z&1)-C(G[i]&G[z])for i,z in combinations(range(len(G)),2)}
 Cx=[]
 for h in range(3):
  for b,c in product(sub(bits(BS|1<<u),h),sub(bits(BT|1<<v),h)):
   s=b|c
   if not ext(s):continue
   for d in (0,1):
    m=2-d-h
    if not 0<=m<=K:continue
    for Hmask in sub(range(16,q),m):
     z=s|Hmask|(d<<q)
     li=[i for i in range(q+1)if z>>i&1]
     if any(C(z&G[i])>1 or rk[i]==0 for i in li):continue
     if any(rr[ij]<1 for ij in combinations(li,2)):continue
     Cx.append(z)
 return G,rk,rr,Cx


def jfill(rec,hh):
 co=jcore(rec,hh)
 if not co:return
 G,rk,rr,cl=co;n=len(G);k=C(rec[0])
 pts=lambda s:[i for i in range(n)if s>>i&1]
 # largest masks first
 cl.sort(key=lambda z:(-C(z),z)); vv=[pts(s)for s in cl];pp=[list(combinations(l,2))for l in vv]
 ALL=(1<<n)-1; masks=[0]*(len(cl)+1)
 for i in reversed(range(len(cl))):masks[i]=masks[i+1]|cl[i]
 def visit(i,cap,rk,rr,pre):
  if not cap:
   if any(rk):return
   yield tuple(pre);return
  if i==len(cl)or any(v>cap or not masks[i]>>j&1 for j,v in enumerate(rk)if v)or min(rk)<0:return
  mx=min([cap,*[rk[j]for j in vv[i]],*[rr[j]for j in pp[i]]])
  if C(cl[i])>=3:mx=min(mx,1)
  if any(C(cl[i]&s)>2 for s in pre):mx=0
  for ct in range(mx+1):
   if ct==0:yield from visit(i+1,cap,rk,rr,pre);continue
   r=rk[:];h=rr.copy()
   for j in vv[i]:r[j]-=ct
   for ij in pp[i]:h[ij]-=ct
   yield from visit(i+1,cap-ct,r,h,pre+[cl[i]]*ct)
 for J in visit(0,9+k,rk,rr,[]):
  gg=G[:]+list(J)
  for i,s in enumerate(J,n):
   for l in pts(s):gg[l]|=1<<i
  yield gg
def jscan():
 L=loop();ct=Counter();hist=Counter()
 for g,lis in enumerate(L,1):
  for rec in lis:
   for hh in (range(3-g)if rec[4] else [-1]):
    n=sum(1 for G in jfill(rec,hh))
    ct[g,n>0]+=1;hist[g,n]+=1
 assert hist=={(1,0):192,(2,0):96}
 print(ct,hist);print('PASS: no two physical rooted parallel radius-eight edges at the same secondary pair admit a Fano exchange')
if __name__=='__main__':jscan()

```
