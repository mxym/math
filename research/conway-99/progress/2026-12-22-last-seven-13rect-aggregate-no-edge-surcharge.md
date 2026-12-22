# Aggregate single/adjacent angle-13 tariff without an edge surcharge
Scope: the rank38 last seven-palette. With U all genuine charge-one unit123, E the edge-bearing members, d=G014/2, the ENTIRE four-line price arising at 13 in the fixed assignment satisfies
  9P1,13 + 28P2,13 ≤ d(432U−10E) ≤432dU.
There is no contribution from nonadjacent doubles by 181a8ba6. The bound is on actual rectangle edges, each singly or adjacently charged as in 56e34606. The extra direct/cube component remains ≤672 M13. No other angular-type fees have been included or canceled.

Fix one Fano v. For a y that is orthogonal to v, take k=2 for independent original classes, else 8. Reuse the signed-pattern and per-bin capacity argument of 56e34606 (in particular no actual source can be spent twice by one y). T at y charges 9 per single rectangle, 14 for each adjacent receipt. In the previous enumeration, a root in the bright H class has two Fano parents where y MUST be zero. Thus bright positive seats with a nonzero parent are unavailable. For each negative site x of y on the Fano C, Ay=−4y−2 implies d_P(x)=2+d_N(x), where all neighbors in C are explicitly known, and all neighbors outside C are H. At least max(0,2+d_N,C(x)−d_P,C(x)) additional H-positives must see x, none chargeable. When x varies on ONE Fano shore these sites are disjoint; take the larger of the two shore sums as a lower on unavailable H-positive seats. Therefore only pH minus that number of bright parent labels may contribute.

For every y with a positive edge ts, its unique partner y'=d_t+d_s−y is again a true123 with the SAME positive edge (norm23 by station and edge identities). It has +1 at t,s. Elsewhere d_t+d_s≤0 and y is unit, so y' has no positive double; a negative double is impossible: adding its station gives charge two and norm 50+14y'_z≤22. Below 22 violates the norm floor; at equality y'_z=−2 becomes +1, whereas a charge-two norm-22 vector has sum −22 and all coordinates 0 or −1. The involution is fixed-point-free, since ||d_t+d_s||²=36 differs from ||2y||²=92. This pairs the whole edge-bearing population, not only the actual receipts. Original classes are opposite so the same cap k applies wherever both have any receipt. A nonorthogonal y simply makes no contribution.

For adjacent rectangles paid by y (d_t−w=y) and y' (d_s+w=y'), t,s∉C. At any bright common positive t both signed midpoint patterns have value −1 on its two parents; at a bright common NEGATIVE s both have +1 on its two parents (the sign-reversed bright-root constraint). Hence t,s never share a parent in a billed rectangle. If y vanishes on C, w|C=−1_parents(t) (interpreted as 0 for blind t). The 56-pattern dictionary excludes w|C=0, so t must be bright. As there are no positive entries in this restriction, s cannot be bright and therefore is blind. Now y'|C=−1 on the two parents of t and is zero elsewhere. Any adjacent w that is billed at this pair of fields must occur at t for y and at the blind s for y', since y can never charge its blind endpoint here; the positive edge determines the two endpoints without reference to w. In particular at y with zero restriction at most one bright label charges 14, and at this special y' only the blind label charges 14. Reflection partners cannot both have zero restriction to C even if they have no charged adjacent rectangle: their shared positive edge vertices are then outside C, and y+y'=d_t+d_s vanishing on C would make both blind, whereas blind sites are independent.

The finite necessary price table below gives upper bounds on **2T/k**, using the per-vertex and per-edge sums of maximal weights (all from 56e34606), not LP infeasibility. For nonzero restriction and no edge the value is 72; without adjacent receipts the same 72 bound might use e=0 and thus an inappropriate negative-edge count, so in the argument below use instead the unrestricted e=1 bound 92. For zero restriction no edge the value is 108, and with a positive edge but no adjacent receipts the same 108 bound holds: the restriction has en=0,ep=0 and the remaining checks are unchanged if e is reset to zero. With positive edge the unrestricted nonzero cap is 92, zero cap 128, and special partner as above (pZ≥1, pc=0,nc=2,c=−1, only blind high-price) has cap 83.

Consider a reflection pair globally. If both restrictions are nonzero, the double load is ≤184k. If one is zero and there are no adjacent receipts, it is ≤(108+92)k. If one is zero and an adjacent charge occurs, the double load is ≤(128+83)k=211k. The both-zero case was impossible. Thus the total load of the two fields is ≤211k/2, ≤844 at k=8, or ≤422 per member when summed (not an individual cap). The unpaired non-edge fields cost ≤54k≤432 each. Summing gives 432(U−E)+422E per v. The strict original independent case uses k=2, not necessary for the displayed gross upper.

```python
from itertools import combinations
from collections import Counter,defaultdict
X=range(7); A=[{j for j in X if (j-i)%7 not in (0,1,3)} for i in X]
patterns=[]
for X0 in combinations(X,4):
 for Y0 in combinations(X,4):
  if sum(len(A[i]&set(Y0)) for i in X0)!=7:continue
  z=tuple(1 if i in X0 else -1 for i in X)+tuple(1 if j in Y0 else -1 for j in X)
  patterns += [z,tuple(-a for a in z)]
D=defaultdict(list)
for i,j in combinations(range(56),2):
 if i//2!=j//2:D[tuple((a+b)//2 for a,b in zip(patterns[i],patterns[j]))].append((i,j))
assert len(patterns)==56 and not (0,)*14 in D
assert Counter(map(len,D.values()))=={1:1260,2:126}
E=defaultdict(lambda:defaultdict(set))
for s,pairs in D.items():
 yn=tuple(-a for a in s)
 for i,j in pairs:
  pair=i//2,j//2
  if i%2==j%2==0:E[yn]['blind'].add(pair)
  for x in X:
   for z in X:
    if s[x]==s[7+z]==-1:
     tmp=list(yn);tmp[x]=tmp[7+z]=0; E[tuple(tmp)][x,z].add(pair)
assert len(E)==3746
M=Counter();S=0
for y,loc in E.items():
 pc,nc=y.count(1),y.count(-1); c=sum(y[:7])
 if c!=sum(y[7:]) or pc>6 or nc>17:continue
 ep=sum(y[x]==y[7+z]==1 for x in X for z in A[x])
 en=sum(y[x]==y[7+z]==-1 for x in X for z in A[x])
 for pB in range(7-pc):
  nB=pB-3-6*c;pH=6-pc-pB;nH=17-nc-nB
  if not 0<=nB<=15-pB or nH<0:continue
  if nB and pH<2 or pB and nH<6:continue
  if 2*nB>3*pH or 6*pB>3*nH or nB>pH*(pH-1):continue
  bl=('blind',) if pB and 'blind'in loc else ()
  L=[k for k in loc if k!='blind']
  for e in range(2):
   if ep>e or en>e+1:continue
   nx=sum(max(0,2+sum(-y[7+z] for z in A[x])) for x in X if y[x]==-1)
   nz=sum(max(0,2+sum(-y[x] for x in X if z in A[x])) for z in X if y[7+z]==-1)
   avail=pH-max(nx,nz)
   if avail<0:continue
   for chosen in combinations(L,min(avail,len(L))):
    used=bl+chosen
    for adj in ([()] if e==ep else combinations(used,min(1 if not any(y) else 2,len(used)))):
     vertex={};edges={}
     for key in used:
      v=14 if key in adj else 9
      for i,j in loc[key]:
       vertex[i]=max(vertex.get(i,0),v);vertex[j]=max(vertex.get(j,0),v)
       edges[i,j]=max(edges.get((i,j),0),v)
     cur=min(sum(vertex.values()),2*sum(edges.values()))
     M[e,not any(y)]=max(M[e,not any(y)],cur)
    if e and pc==0 and nc==2 and c==-1 and pB>=1:
     vertex={};edges={}
     for key in used:
      v=14 if key=='blind' else 9
      for i,j in loc[key]:
       vertex[i]=max(vertex.get(i,0),v);vertex[j]=max(vertex.get(j,0),v)
       edges[i,j]=max(edges.get((i,j),0),v)
     S=max(S,min(sum(vertex.values()),2*sum(edges.values())))
assert M=={(0,False):72,(1,False):92,(0,True):108,(1,True):128} and S==83
print('special',S)
print('PASS',len(D),Counter(map(len,D.values())),len(E),dict(M))
```
Independent complete standard-library replay matched all four doubled maxima 72,92,108,128 and the special partner bound 83. The paired total is accordingly at most 211k/2, giving the averaged 422 edge-bearing contribution when k≤8.
