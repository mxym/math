# Six positive sites: the physical 23-station diagram has at most 38 or 36 eligible two-flag hosts at z=5

Zhang, Yongxian

On the specified rank-42 no-Fano M48/Y4 face, let I,O be the positive and negative supports of the unit 123 field s. This note concerns only |I|=6, |O|=17. Write X for the remaining 76 vertices, A for the graph adjacency, and z for the number of zero-flag hosts among the native 48 Hoffman cocliques. Each other host has two flags; a four-flag host is impossible on this six-site face. By the [86-flag theorem](https://github.com/mxym/math/commit/7fa09d4cb7b38746300875aba4bb05270cb2eff2), at z≤5 every two-flag host takes exactly three sites in I, zero sites in O and nineteen sites in X. Each host has at least 13 low contacts (intersection one). At z=5 at least eight of them are among these two-flag hosts. At most two partners can have low contact at each of its three omitted I sites, unless the two I footprints are complementary. This follows from the preceding theorem's physical missing-site argument. Consequently every occupied triple of I has an occupied complementary triple, and every occupied class has size at least two (each member of its complement needs at least 8−6 such partners).

## All necessary 23-site diagrams

For each vertex, the unit-field equation As=−4s−2 gives d_O=6+d_I on I and d_O=d_I−2 on O, where d_I,d_O count neighbors in the indicated sets. If a counts edges on I, then ∑_{o∈O}d_I(o)=36+2a and e(O)=1+a. Across all 99 sites ∑_v binom(d_I(v),2)=30−a, by the graph's pair common-neighbor counts. For each o, binom(d_I(o),2)≥2d_I(o)−3. Therefore 30−a≥21+4a, so a≤1. 

If a=0, O has one edge. Its two ends see I-triples, having intersection at most one because the ends are adjacent. Up to permutation of I the two triples are disjoint or intersect in one. The other 15 vertices in O see two I points each. If a=1 put the sole I edge at {0,1}. Then O has two edges: either a matching, whose four ends see I-triples, or a path on three vertices, whose center sees a four-set and ends see triples. The remaining O vertices see pairs. Distinct special O sites cannot see the same I triple, as distinct graph vertices have at most two common neighbors. The enumerator covers all choices of these triples/quadruple and the indicated edges. The optional pruning that adjacent O pairs have at most one known common neighbor and nonadjacent pairs at most two uses only I and the special O vertices.

Here is the exact remaining parameterization. Let c_ij be the number of common X neighbors of i,j∈I, i≠j. There are no common I neighbors for distinct I-points as a≤1. Thus the multiplicity of {i,j} among the ordinary degree-two O sites is exactly
`2−[ij is the unique I edge]−(#special O sets containing i and j)−c_ij.`
This is nonnegative. Summing over pairs containing i gives the necessary degree conditions
`∑_{j≠i}c_ij = 4−2d_I(i)−∑_{o special, i~o}d_O(o).`
The enumerator visits all bounded nonnegative c with these six degrees, quotienting only by actual I permutations preserving the named special O types and edges. Thus it obtains complete necessary lists of 62 (zero I edges) and 184 (one I edge) diagrams of the physical 23 stations I∪O. They are not claimed to extend to a graph.

## Orthogonal projection and simultaneous capacity

For a hypothetical footprint P of size three with m hosts, let U be their average indicator minus (1+s)/4. Then U is in the real −4 eigenspace: each Hoffman coclique H satisfies A1_H=4(1−1_H) and A(1+s)/4=4−(1+s). On I, U equals e/2 for the ±1 sign vector of P; it vanishes on O. Any distinct hosts in one footprint intersect in eight, so
`||U||²=7/4+14/m.`
Indeed each indicator has square 22, mutual dot eight, and its dot with (1+s)/4 is 25/4, the square of that latter vector. The orthogonal projector onto the −4 eigenspace satisfies 7P₋=3Id−A+J/9, by the parameters (99,14,1,2). Its 23-station Gram after multiplying by 63 is H=27Id−9A_(I∪O)+J. All catalogued H are positive definite, verified by positive fraction-free pivots. Therefore the least ambient squared norm with the required 23 restrictions is (63/4)eᵀH⁻¹e, with e extended by zeros on O. Write D=det H and N=eᵀadj(H)e. Necessarily m(9N−D)≤8D. The denominator 9N−D>0 throughout. Thus the program gives the exact integer upper capacity for each eligible footprint, sets capacities below two to zero, and sums them **in the same physical diagram**, not by taking a separate best diagram for each class. For a=1 an occupied footprint and its complement must both be independent, so it contains exactly one endpoint of the I edge. The cap does not rely on an independently imposed single-class bound.

The largest single capacities are 5 for a=0, 4 for a=1; the largest simultaneous budgets are respectively **38 and 36**. Both are less than the 43 required at z=5. Consequently z≥6 and this entire six-I subcase has **at most 84 high flags**. The statement does not exclude the entire six-I face or the 13-point alternative. The argument on the 23 physical sites can be applied separately from the z=5 application, provided the footprint and class-size hypotheses are respected.

Run the companion six-I-23-station script using ordinary Python with no dependencies. It enumerates all necessary diagrams, computes the positive pivots, determinants and top 6×6 adjugate rows with exact integer division and checks the full histogram of summed budgets.

## Exact standard-library verifier

```python
"""Exact 23 physical station budgets for 3I two-flag hosts on a six-point I."""
from itertools import combinations,permutations
from collections import Counter
I=range(6);pairs=list(combinations(I,2));TR=list(combinations(I,3))
def iogrids(a=0):
 J={tuple([0,1])} if a else set()
 if a==0:gen=(((0,1,2),t) for t in [(3,4,5),(0,3,4)])
 if a:raise Exception()
 for ends in gen:
  deg=[4-sum(p in E for E in ends) for p in I]
  caps=[2-sum(i in E and j in E for E in ends) for i,j in pairs]
  sym=[P for P in permutations(I) if set(tuple(sorted(P[i] for i in E)) for E in ends)==set(ends)]
  sm=[[pairs.index(tuple(sorted((ps[i],ps[j])))) for i,j in pairs] for ps in sym];seen=set()
  def rec(k,vec):
   if k==15:
    if not any(deg):
     ss=tuple(vec)
     if ss in seen:return
     seen.update(tuple(ss[i] for i in row) for row in sm)
     cols=list(ends)+sum(([e]*(n-c) for e,n,c in zip(pairs,caps,vec)),[])
     yield ends,J,cols,[(0,1)],ss
    return
   i,j=pairs[k]
   for x in range(min(deg[i],deg[j],caps[k])+1):
    deg[i]-=x;deg[j]-=x
    if all(deg[t]<=sum(caps[u] for u in range(k+1,15) if t in pairs[u]) for t in I if deg[t]):yield from rec(k+1,vec+[x])
    deg[i]+=x;deg[j]+=x
  yield from rec(0,[])
def onegrids():
 ji={(0,1)}; st=[p for p in permutations(I) if set(p[:2])=={0,1}]
 def canon(cols,jo):
  C=tuple(tuple(sorted(c)) for c in cols)
  if len(cols)==3: return (C[0],)+tuple(sorted(C[1:]))
  return tuple(sorted([tuple(sorted(C[:2])),tuple(sorted(C[2:]))]))
 pats=[((TR[i],TR[j],TR[k],TR[h]),[(0,1),(2,3)]) for i,j in combinations(range(20),2) for k,h in combinations(range(20),2) if len({i,j,k,h})==4 and (i,j)<(k,h)]
 pats+= [((c,TR[i],TR[j]),[(0,1),(0,2)]) for c in combinations(I,4) for i,j in combinations(range(20),2)]
 u=set()
 for big,edges in pats:
  z=canon(big,edges)
  if z in u:continue
  im=[canon([tuple(p[i] for i in col) for col in big],edges) for p in st]
  u.update(im);sym=[p for p,y in zip(st,im) if y==z];sm=[[pairs.index(tuple(sorted((ps[i],ps[j])))) for i,j in pairs] for ps in sym]
  # necessary local common-neighbor bounds for big O pairs, counting only I and big O.
  adj={tuple(sorted(e)) for e in edges}
  if any(len(set(big[i])&set(big[j]))+sum(tuple(sorted((i,k))) in adj and tuple(sorted((j,k))) in adj for k in range(len(big)))>2-((i,j) in adj) for i,j in combinations(range(len(big)),2)):continue
  deg=[4-2*(p<2)-sum(sum(i in e for e in edges) for i,col in enumerate(big) if p in col) for p in I]
  caps=[2-int((i,j)==(0,1))-sum(i in E and j in E for E in big) for i,j in pairs]
  if min(caps+deg)<0:continue
  seen=set()
  def rec(k,vec):
   if k==15:
    if not any(deg):
     ss=tuple(vec)
     if ss in seen:return
     seen.update(tuple(ss[i] for i in row) for row in sm)
     cols=list(big)+sum(([e]*(n-c) for e,n,c in zip(pairs,caps,vec)),[])
     assert len(cols)==17
     yield big,ji,cols,edges,ss
    return
   i,j=pairs[k]
   for x in range(min(deg[i],deg[j],caps[k])+1):
    deg[i]-=x;deg[j]-=x
    if all(deg[t]<=sum(caps[u] for u in range(k+1,15) if t in pairs[u]) for t in I if deg[t]):yield from rec(k+1,vec+[x])
    deg[i]+=x;deg[j]+=x
  yield from rec(0,[])

def invio(cols,ji,jo):
 n=23
 A=[[1+27*(i==j) for j in range(n)]+[int(i==j) for j in range(6)] for i in range(n)]
 for i,j in list(ji)+[(i,j+6) for j,c in enumerate(cols) for i in c]+[(i+6,j+6) for i,j in jo]:
  A[i][j]-=9;A[j][i]-=9
 v=1
 for k in range(n):
  w=A[k][k];assert w>0
  for i in range(n):
   if i==k:continue
   t=A[i][k]
   for j in range(n+6):
    if j!=k:
     num=w*A[i][j]-t*A[k][j]
     assert num%v==0;A[i][j]=num//v
   A[i][k]=0
  v=w
 return v,[r[n:] for r in A[:6]]
def countgrid(v):
 _,ji,cols,jo,cc=v
 D,S=invio(cols,ji,jo)
 assert D>0
 cap=[]
 for P in TR:
  if ji and len(set(P)&{0,1})!=1:
   cap.append(0);continue
  e=[2*(i in P)-1 for i in I]
  N=sum(e[i]*e[j]*S[i][j] for i in I for j in I)
  div=9*N-D
  assert div>0
  r=(8*D)//div
  cap.append(r if r>=2 else 0)
 return cap
def run():
 for gen,expected in ((iogrids,{24:12,26:6,28:9,30:13,32:9,34:5,36:6,38:2}),(onegrids,{8:1,12:1,16:4,18:2,20:7,22:6,24:18,26:38,28:56,30:30,32:18,34:2,36:1})):
  hist=Counter();mx=0
  for v in gen():
   cap=countgrid(v);hist[sum(cap)]+=1;mx=max(mx,max(cap))
  print(gen.__name__,sum(hist.values()),sorted(hist.items()),'largest single cap',mx,flush=True)
  assert hist==expected and max(hist)<43
if __name__=='__main__':run()
```
