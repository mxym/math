# No four-cycle on any physical radius-13 through radius-17 double-switch root graph

Zhang, Yongxian

We use the [physical root graph](https://github.com/mxym/math/commit/ba38e817bc675e1d015dc14d8d4f274ddd177347) of one fixed unoriented true neutral unit switch δ=1_U−1_V, |U|=|V|=r. The candidate root edges count physical pairs without multiplicity, not the number of quartets on a pair of roots. That graph has no triangles. Here we prove it also has **no four-cycle**, simultaneously at r=13,14,15,16,17 and at every allowable internal shore edge count. Thus its girth is at least five (or it has no cycles), and the respective *whole-axis* capacities improve to **18,15,12,10,10 pairs**. At r13 with one internal edge the capacity is only ten. These results allow every marking family and every rank.

## Four-source setup

If a cycle existed, label its four blind vertices 0,1,2,3 in cyclic order. Oriented source b_i has positives P_i={i,i+1} (subscripts modulo 4), is negative on U, zero on V, and has 35−r further negative sites F_i. Its paired source is b_i+δ. In the original 99-graph the four vertices induce only possible chords 02 and 13, described by two bits e. By the previous sign-consistency theorem, at each cycle vertex i the two incident sources have the same sign on their respective omitted *other* neighbors of i around the cycle. Denote this common negative-status bit n_i. Thus all four complete source words s_i=b_i|_{0,1,2,3} are known from the 4-bit word n. For the source with endpoints i,j=i+1, its entries at i-1 and j+1 are -n_i,-n_j. The two opposite chords and four omission bits have 21 rotation/reflection orbits; the verifier generates them canonically from all 64 representations. A root edge in the candidate graph is never a root-to-root adjacency in the original graph.

At each station outside the four roots and U,V enumerate its common height h=0,..,7 and two exact four-bit masks: a_v=adjacent to root v and f_i=member of F_i. Each source requires h<=2+a_i+a_j on its negatives and h<=6+a_i+a_j on zeros, for its own positive pair (i,j), by the negative-neighbor equation. These are filters on a *joint* column, not independent data for the four sources. For the four-root original adjacency matrix O, use these integer marginal sums:
```
sum 1=95−2r;  sum h=10r−4m;  sum h(h−1)=2r(r−7)−14m−s2;
sum a_v=14−deg_O(v);   sum a_v*a_w=2−O_vw (v≠w);   sum a_v*h=2r;
sum f_i=35−r−#{w:s_i(w)=-1};   sum f_i*h=2r−2m;
sum a_v*f_i=6+4s_i(v)+sum_w O_vw*s_i(w).
```
The first height rows follow the blind-root theorem cited above. The two-site row uses the fact that the four-root original graph is a matching, so no common intermediary is one of the four; none lies in a switch shore. For the last row evaluate the eigen-equation for b_i at v, retaining its four-root contribution; no vertex of U touches v. Let m=e(U)=e(V), s2 the combined shore degree-squares. Both internal degrees are at most two: in the source where a shore is negative it has no positive neighbor. Thus s2=4m+2j, with m,j>=0 and j<=2m (j counts degree-two shore vertices). Both variables are left free in the certificate. Nothing requires independent shores.

For each pair of input sources let S=s_i−s_j and N the unknown full squared distance. Exactly
```
 N=||S||²+sum |f_i−f_j| .
```
Besides N>=14, for each subset choose x restricted to that subset of the four roots with signs sign(S). The field (b_i−b_j)−D x, D=3I−A, has charge -sum x and cost N+21||x||²+2(sum x)²−7x^t O x−14 S.x. For a nonempty choice it does not vanish: at every selected site its signed station displacement has magnitude >=3, since two roots with the same nonzero sign of S cannot be adjacent. For disjoint root pairs all positive S signs are in one independent input pair and all negatives in the other. For two incident pairs the only fourth vertex (not a root of either input) can only be adjacent to their *common* root, whose S is zero. Thus the transformed lower norms 14,21,22 at absolute charge 0,1,2 are legitimate; empty x just gives the original distinct-input bound. For incident source pairs the rooted two-source upper bound in ba38e817 is also imposed, with the actual chord bit and two cross signs. These rows apply to squared norms with their factors of two as printed in the verifier.

## Exact separation and the only terminal geometry

There are 5·21=105 radius/orbit tests. The appended pure-Python program uses small signed integer multipliers; maximum absolute coefficient 28. For each of 104 cases it forms a combination of the 41 exact equalities and the subsequent upper-bound inequalities, using nonnegative multipliers only on the latter. Its value on every permitted station type and the two nonnegative m,j parameters is nonnegative; its value on the target totals is strictly negative. These simple linear certificates exclude nonnegative real multiplicities as well as integral ones. They do not rely on a numerical infeasibility assertion.

The last case is r=13, only chord 02 present, all four omitted-root bits negative. In lexicographic source-pair order 01,02,03,12,13,23 the six shifted-station lower bounds for the full squared distances are exactly (26,40,28,28,40,26). In a separate integer certificate, imposing a total at least two above their sum is impossible on all possible station and parameter columns. Each true squared distance is even (the integral difference has coordinate sum zero). Therefore all six bounds hold at equality.

Write v_i=b_i−D1_{P_i}. Their six squared distances, in the same order, are (26,26,14,14,26,26). Indeed a pair exchanging two nonadjacent opposite roots with mutual negative status loses 14 in norm under the shift; a pair exchanging adjacent roots loses zero. For one of the disjoint positive pairs, all four differing root entries are ±2 and their signed station-switch norm is 98 (=84+14 from the one chord), giving 40+98−112=26. Put F=v_0−v_3 and G=v_1−v_2. Both have norm 14, and the four cross norms 26 give F.G=0 by polarization.

The two fields f=d_0−(b_0−b_1) and g=d_0−(b_3−b_2) have charge one and cost 26+23−28=21. They are genuine unit 121s and their positives include 0,2, since the underlying chord is an actual edge and the two differences are +2 at 0, -2 at 2. So both have the very same principal edge 02. But ||f−g||²=||F−G||²=28 (the common signed d_0−d_2 cancels). On one physical edge centered cost-21 directions are either the same or orthogonal by the [rank-independent two-direction theorem](2026-12-21-all-rank-two-direction-cap/README.md). Explicitly the common center c=(d_0+d_2)/2 has cost 9; f.c=g.c=9, and both centered vectors have cost 12. The allowed squared differences are 0,48,24, never 28. This excludes the last case.

## Whole-axis capacity

A simple triangle- and four-cycle-free graph on K vertices has sum deg²<=K(K−1), by counting distinct two-path endpoints (none adjacent to the starting point). Hence the number of edges is at most floor(K sqrt(K−1)/2). For the previously proved blind-site caps K<=12,10,9,8,8 this gives 19,15,12,10,10. The small final search below reduces 19 to 18: if a K<=12 graph had 19 edges, pad to twelve vertices and delete any surplus edges, preserving the two exclusions. Its decreasing degree sequence has sum 38, sum of squares <=132. For each sequence build all rows in order, rejecting an edge at graph distance <=3 and a pair of new neighbors at distance <=2 even before their common root is added. Unprocessed vertices with the same earlier-neighbor mask and remaining degree are interchangeable; representatives use an initial segment of each such class. All 21 degree sequences fail. This last search is unnecessary if one prefers the purely algebraic cap of 19. The r13,m=1 subclass has <=8 blind vertices by the earlier midpoint bound and hence at most ten pairs. In particular D13<=9 N026, for N026 counting both orientations of the actual unit lines (conditional improvement to 5 per oriented unit at m=1). No claim is made that a rank or the whole graph has now been excluded.

## Independent replay

Save the following as verify.py and run python3 -I verify.py. The entire proof of the finite separation is included; no packages, input files, optimizer, or internet connection are needed.

```python
"""Python 3, no packages, no optimizer, original four-source physical expressions."""
from itertools import product, combinations
P=[(i,(i+1)%4) for i in range(4)]; pairs=list(combinations(range(4),2))
def bit(k,j):return (k>>j)&1
def orbit(e,n):
 ds=[]
 for s in (-1,1):
  for c in range(4):
   p=[(c+s*j)%4 for j in range(4)]
   ds.append((sum(bit(e,j)<<(p[j]%2) for j in range(2)),
              sum(bit(n,j)<<p[j] for j in range(4))))
 return min(ds)
cases=sorted({orbit(e,n) for e in range(4) for n in range(16)})
assert len(cases)==21
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def physical(r,e,n):
 O=[[0]*4 for _ in range(4)]
 for v in (0,1):O[v][v+2]=O[v+2][v]=bit(e,v)
 ss=[]
 for i,j in P:
  s=[0]*4;s[i]=s[j]=1;s[(i-1)%4]=-bit(n,i);s[(j+1)%4]=-bit(n,j);ss.append(s)
 b=[95-2*r,10*r,2*r*(r-7)]+[14-sum(row)for row in O]+[2-O[v][w] for v,w in pairs]+[2*r]*4
 b += [35-r-s.count(-1)for s in ss]+[2*r]*4
 for s in ss:
  for v in range(4):
   b.append(6+4*s[v]+sum(O[v][w]*s[w]for w in range(4)))
 assert len(b)==41
 extra=[];cc=[];ll=[]
 for k,(i,j) in enumerate(pairs):
  s=[x-y for x,y in zip(ss[i],ss[j])];C=dot(s,s);cc.append(C);L=14
  for bm in range(1,16):
   v=[((x>0)-(x<0))*bit(bm,h)for h,x in enumerate(s)]
   if not any(v):continue
   K=sum(v); norm=21*dot(v,v)+2*K*K-7*sum(x*dot(row,v)for x,row in zip(v,O))
   lo=(14,21,22)[abs(K)];L=max(L,lo+14*dot(s,v)-norm)
  ll.append(L);extra.append((k,-1,0,0,C-L))
  if (i-j)%2:
   x,y=[v for v in range(4)if (ss[i][v]==1)!=(ss[j][v]==1)]
   ne=sum(ss[i][w]==-1 or ss[j][w]==-1 for w in (x,y));assert ne in (0,2)
   adj=O[x][y];H=2*r*r-62*r+530+(10+30*ne if not adj else -12+34*ne)
   extra.append((k,4,18,2,H-4*C))
 extra.append((-1,0,-2,1,0))
 ex=(r,e,n)==(13,1,15)
 if ex:
  assert ll==[26,40,28,28,40,26] and cc==[8,16,8,8,16,8]
  extra.append((-2,-1,0,0,sum(cc)-sum(ll)-2))
 rhs=b+[a[-1] for a in extra]
 cm=[0]*41;cj=[0]*41;cm[1]=4;cm[2]=18;cj[2]=2;cm[21:25]=[2]*4
 def cols():
  yield cm+[a[2]for a in extra];yield cj+[a[3]for a in extra]
  for h,at,ft in product(range(8),range(16),range(16)):
   a=[bit(at,v)for v in range(4)];f=[bit(ft,v)for v in range(4)]
   if any(h>(2 if f[i] else 6)+a[v]+a[w] for i,(v,w)in enumerate(P)):continue
   vs=[1,h,h*(h-1)]+a+[a[v]*a[w]for v,w in pairs]+[x*h for x in a]+f+[x*h for x in f]+[x*y for y in f for x in a]
   df=[abs(f[i]-f[j])for i,j in pairs]
   yield vs+[w*(df[k]if k>=0 else (sum(df)if k==-2 else 0))for k,w,*_ in extra]
 return rhs,cols()
D=[[2,-2,1,4,4,4,4,2,2,2,4,2,2,-2,-2,-2,-2,0,0,0,-2,0,2,0,2,0,0,0,0,-2,-4,-4,-2,0,0,0,0,-2,0,0,-2,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,0,0,2,0,0,0,0,4,-2,-2,0,0,-6,0,0,0,4,0,2,0,-4,-4,4,4,0,0,0,0,-2,-2,-4,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,0,2,2,0,2,0,2,-2,-2,-2,0,-3,-2,-1,0,2,2,2,0,-2,-2,0,2,-2,-2,-2,0,-2,-2,-4,-2,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0],[6,-4,1,0,0,6,6,0,0,4,0,0,2,0,0,-2,-2,0,-4,-1,-1,0,2,2,2,0,0,0,0,4,0,-2,2,-2,0,-2,-4,-2,0,-2,-4,0,0,0,0,0,0,0,0,1,0,0],[6,-4,1,0,0,6,6,0,0,0,2,0,2,0,0,-2,-2,0,-1,-2,-3,0,2,2,2,0,0,0,0,0,-2,-4,-2,0,0,-2,-2,0,2,0,-2,0,0,0,0,0,1,0,0,1,0,0],[2,-2,1,4,4,4,4,2,2,2,2,2,2,-2,-2,-2,-2,0,0,-2,0,2,0,2,0,-2,-4,-2,-2,0,0,0,0,-2,0,-2,-2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,10,4,10,4,4,8,4,6,2,6,-4,-2,-4,-2,0,0,2,-2,2,0,2,2,-4,-4,-2,0,0,0,0,0,-4,-4,-8,-4,-4,2,-2,-2,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,4,4,4,4,2,2,2,2,2,2,-2,-2,-2,-2,0,0,-2,0,0,0,2,2,0,0,0,0,0,0,0,0,0,-2,-2,-2,-4,-2,-2,-2,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,10,4,10,4,4,8,4,4,2,8,-4,-2,-4,-2,-2,0,2,0,2,0,4,0,-4,-2,0,2,0,0,0,0,-8,-4,-12,-8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,10,4,10,4,6,8,4,4,2,4,-4,-2,-4,-2,2,-2,0,0,2,2,2,0,-8,-4,-4,-2,-2,-2,-4,0,-2,0,-4,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,1,1,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,2,2,2,4,2,4,-2,-2,-2,-2,-2,0,0,-2,2,2,2,2,-2,-2,0,0,-2,-4,-4,-2,-2,-2,-4,-4,-2,0,0,-2,1,0,0,1,0,1,0,0,1,0,0],[6,-4,1,6,6,6,6,2,2,2,2,2,2,-2,-2,-2,-2,-1,-1,-1,-1,2,2,2,2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,-2,0,0,0,0,0,0,0,0,0,0,0,1],[2,-2,1,4,4,10,7,4,7,6,6,6,7,-2,-2,-4,-3,2,-1,0,-1,0,1,1,2,-2,-2,-2,-2,0,-1,-1,0,-1,-2,-3,-3,-3,-1,-4,-3,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,4,4,10,10,2,4,4,4,4,8,-2,-2,-4,-4,0,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,-6,-6,-12,-12,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,4,4,4,4,4,2,2,2,2,2,-2,-2,-2,-2,0,0,-2,0,2,0,2,0,-4,-4,-2,-2,0,0,0,0,0,0,-2,-2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,4,4,4,4,2,2,4,2,2,2,-2,-2,-2,-2,0,-2,0,0,0,2,0,2,0,0,0,0,0,-2,-2,0,0,0,0,0,-4,-2,-2,-4,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,4,2,4,2,2,2,-2,-2,-2,-2,0,-2,-2,0,2,2,2,2,-4,-4,-2,-2,0,-2,-2,0,0,0,-2,-2,-4,-2,-2,-4,1,0,0,1,0,1,0,0,1,0,0],[6,-4,1,6,6,6,6,4,4,4,4,4,4,-2,-2,-2,-2,-2,0,-2,0,2,2,2,0,-4,-4,0,-2,-2,-4,-4,-2,-2,0,-4,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,0,6,6,0,2,2,4,0,2,-2,0,-2,-2,0,0,-2,-4,0,2,2,2,0,0,0,0,-2,-4,-6,-2,-2,0,-2,-2,-2,4,2,-2,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,2,2,4,6,2,8,-2,-2,-2,-2,-4,0,2,-2,2,2,2,2,-2,-2,4,4,0,-4,-6,-2,-4,-4,-6,-6,-2,2,0,-4,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,0,4,2,0,2,0,0,-2,-2,-2,0,0,-4,-2,0,2,2,2,0,-6,-4,-2,0,0,-2,-2,2,0,0,-2,-2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,2,2,6,2,2,6,-2,-2,-2,-2,-4,-2,2,0,2,2,2,2,-2,-2,4,2,2,-2,-4,2,-4,-2,-6,-6,-4,-2,-2,-6,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,0,0,2,0,2,0,0,0,-2,-2,0,0,-2,-3,0,-1,2,2,0,2,-2,-2,0,0,0,-2,0,2,0,0,0,0,-4,-2,0,-2,1,0,0,1,0,0,0,0,0,0,0],[4,-4,2,20,11,20,14,13,19,15,13,10,15,-8,-5,-8,-6,2,1,0,0,4,2,3,3,-11,-9,-6,-6,-4,-6,-7,-1,-3,-3,-8,-8,-9,0,-6,-6,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,10,4,10,10,4,8,8,4,4,8,-4,-2,-4,-4,0,0,2,-2,0,0,4,2,0,0,0,0,0,0,0,0,-8,-4,-12,-8,-4,-2,0,-4,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,1,1,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,0,6,2,0,2,0,2,2,-2,-2,0,-2,-3,0,-1,-2,2,0,2,2,-2,-2,2,0,0,0,0,0,-2,-2,-2,-4,-2,-2,0,-2,0,0,0,1,0,0,0,0,1,0,0],[6,-4,1,6,6,6,6,2,2,2,6,2,6,-2,-2,-2,-2,-2,2,0,-4,2,2,2,2,-2,-4,2,2,-2,-6,-6,-4,-2,-2,-6,-4,-2,4,2,-2,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,2,2,4,2,2,4,-2,-2,-2,-2,-2,-2,0,0,2,2,2,2,-2,-2,0,0,0,-2,-2,0,-2,-2,-4,-4,-4,-2,-2,-4,1,0,0,1,0,1,0,0,1,0,0],[2,-2,1,7,7,7,10,9,9,11,9,11,11,-3,-3,-3,-4,2,0,3,0,3,0,3,0,-9,-9,-4,-6,0,0,0,0,-5,-5,-10,-11,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,10,4,10,10,6,10,10,8,6,10,-4,-2,-4,-4,0,2,2,-2,0,2,2,2,0,0,0,0,-6,-6,-4,-4,-4,-4,-8,-6,-4,2,-2,-4,0,0,0,0,0,0,0,0,0,0,0],[2,-2,1,10,4,10,10,4,12,12,8,8,12,-4,-2,-4,-4,0,0,2,2,0,0,4,2,0,0,0,0,0,0,0,0,-8,-8,-12,-12,-8,2,-4,-4,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,4,4,4,4,4,4,-2,-2,-2,-2,-1,0,-3,0,1,2,2,1,-2,-1,0,-1,-2,-6,-4,-2,-1,0,-3,-2,-3,-1,-1,-3,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,4,2,2,2,2,2,-2,-2,-2,-2,-2,0,-2,-2,2,0,2,2,-4,-4,-2,0,0,0,0,0,0,0,-4,-2,-2,-2,0,-4,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,2,2,2,6,2,6,-2,-2,-2,-2,-4,2,0,-2,2,2,2,2,-2,-2,2,4,-2,-6,-8,-4,-2,-2,-4,-4,-2,2,2,-4,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,4,2,2,4,2,2,-2,-2,-2,-2,0,0,-2,-2,2,2,2,2,-4,-4,-2,-2,-2,-4,-4,-2,0,0,-2,-2,-2,0,0,-2,1,0,0,1,0,1,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,-1,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,0,0,-1,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,-1,0,-1,0,0,0,0,0,0,0,0,0,0,0],[6,-4,1,6,6,6,6,2,2,4,2,2,2,-2,-2,-2,-2,-2,-3,0,-1,2,2,0,2,-2,-2,-2,-2,0,-2,-2,0,0,0,0,0,-4,-2,-2,-4,1,0,0,1,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-1,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,0],[12,-8,2,28,28,20,28,16,12,22,12,16,16,-8,-8,-6,-8,-3,-3,3,3,6,4,4,6,-12,-12,-4,-6,-2,-8,-6,-2,-8,-8,-12,-14,-18,-12,-8,-18,3,0,0,4,0,2,0,0,3,0,0]]
IDS=[0,0,1,2,3,4,5,6,7,8,9,10,0,11,12,13,0,14,15,16,17,18,19,20,21,22,23,24,25,26,27,10,10,28,29,30,31,32,33,10,10,30,34,27,35,36,27,30,37,27,37,27,25,27,38,39,40,37,41,37,27,10,17,42,25,35,27,43,44,36,27,27,37,27,27,45,35,17,41,41,35,27,10,46,42,27,35,10,10,47,41,27,37,27,27,10,42,43,36,48,37,27,27,10,49]
seen=0;S=0
for r in range(13,18):
 for e,n in cases:
  rhs,cs=physical(r,e,n);c=D[IDS[seen]];seen+=1
  assert len(c)==len(rhs) and min(c[41:])>=0 and dot(c,rhs)<0
  for v in cs:
   assert len(v)==len(c) and dot(c,v)>=0;S+=1
assert seen==105 and max(abs(k)for x in D for k in x)<=28
print('PASS: 105 orbit cases;',S,'actual type/parameter column checks; precise exceptional six squared norms 26,40,28,28,40,26.')

from itertools import combinations
from math import isqrt
from collections import Counter
def degseq(n,z,cap,sq):
 if n==0:
  if z==0: yield ()
  return
 for d in range(min(cap,z,isqrt(sq)),-1,-1):
  if d*(n-1)<z-d:break
  if sq-d*d<0 or (n>1 and (z-d)**2>(n-1)*(sq-d*d)):continue
  for tail in degseq(n-1,z-d,d,sq-d*d):yield (d,)+tail
def search(ds):
 n=len(ds);N=[0]*n; left=list(ds); counter=0
 def rec(i):
  nonlocal counter
  counter+=1
  while i<n and left[i]==0:i+=1
  if i>=n:return True
  if sum(left)%2:return False
  avail=[j for j in range(i+1,n)if left[j]>0 and not(N[j]>>i&1)]
  if len(avail)<left[i]:return False
  # pre-existing distance 2 or 3 forbids an edge to i
  dist=N[i]
  for _ in range(2):
   for j in [v for v in range(n)if dist>>v&1]:dist|=N[j]
  avail=[j for j in avail if not(dist>>j&1)]
  if len(avail)<left[i]:return False
  for C in combinations(avail,left[i]):
   # safely quotient indistinguishable future vertices
   if any(any(k<j and k not in C and N[k]==N[j] and left[k]==left[j] for k in avail)for j in C):continue
   # edges to two chosen neighbors create C3/C4 iff the neighbors are adjacent or have a common neighbor
   if any((N[j]>>k&1) or N[j]&N[k] for j,k in combinations(C,2)):continue
   for j in C:N[i]|=1<<j;N[j]|=1<<i;left[j]-=1
   old=left[i]; left[i]=0
   if rec(i+1):return True
   left[i]=old
   for j in C:N[i]^=1<<j;N[j]^=1<<i;left[j]+=1
  return False
 ok=rec(0);return ok,counter
s=list(degseq(12,38,11,132)); checks=[search(x) for x in s]; assert len(s)==21 and not any(h for h,k in checks) and sum(k for h,k in checks)==3739
print('PASS: no 12-vertex C3/C4-free graph with 19 edges (21 degree sequences).')
```
