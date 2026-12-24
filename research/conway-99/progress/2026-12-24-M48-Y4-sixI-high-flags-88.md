# Six-point 444 intersection: all four top flag totals are impossible, and at most 88 actual flags remain
Zhang, Yongxian

**Scope.** The selected no-Fano rank-42 M48/Y4 inventory with common 444 intersection |I|=6, so |O|=17, |X|=76. Its native field s=1_I−1_O has charge one, norm 23 and As=−4s−2. No host is four-high. Of 48 distinct native Hoffman 22-cocliques write z for the number with zero high 444 flags, and M=48−z for those with two flags. A two-high H has |H∩I|−|H∩O|=3; a zero-high one has this difference −4. Any two distinct hosts meet in one or eight, called low or high **contacts** (not 444 flags). Every host has at least 13 low partners by [the high-contact upper bound 34](https://github.com/mxym/math/commit/4bd99283b1435211be021bfb77169379592b7d69). We prove z≥4, hence exclude 96,94,92,90 total flags in this whole six-point subcase. We do not claim this for the separate 13-point I inventory.

### 1. For z≤3 every two-high host is exactly 3I, 0O, 19X

A two-high C taking at least five I leaves at most one I unused: every two-high partner would share at least two points, impossible with 13 low partners and at most three zero-high ones. Suppose C takes four W=C∩I, one o∈O, and 17 X. Each two-high low partner must take the two points S=I minus W, one W, no O, and nineteen X outside C. If any such partner exists the two points S are nonadjacent. The point o needs d_I(o)=2+d_O(o)≥2 neighbors in I, but no point of W since C is independent. Thus **o neighbors both S points**, paying one of their two common neighbors.

Let b count the (necessarily nonempty) W sites not adjacent to either S, and t the number of incidences S–W. Each S point y has d_X(y)=8−2d_I(y) and d_I(y)=d_W(y). Outside C, y has four neighbors in C, including o; its X-neighbor count outside C is consequently 5−d_W(y). The two y have t−(4−b) common W neighbors (two-set inclusion/exclusion); sharing o leaves at most 1−(t−4+b) common X neighbors outside C. The union of their outside-C X neighborhoods therefore has at least 10−t−(1−t+4−b)=5+b sites. Out of the 59 X sites outside C, at most 54−b can be used by any of the low partners.

Ten such partners are impossible. They all contain S, hence meet pairwise in eight; their positive sum has square 8·10²+14·10=940. Besides S they must distribute ten selections into b sites and 190 into at most 54−b sites. The minimum sum of squares of N integers distributing T is Q(T,N)=Nq²+(T mod N)(2q+1), q=floor(T/N). For b=1,2,3,4 the respective lower squares 2·10²+Q(10,b)+Q(190,54−b) are 994,956,952,956. Thus C has at most nine two-high low partners. For z≤3 this cannot meet its requirement 13. Hence every one of the M two-high hosts has a three-subset P of I and a nineteen-subset of X as claimed.

### 2. One-point partners at a prescribed missing site

Fix a two-high host H with I-triple P. Any two-high partner D with low contact has either the complementary triple P'=I minus P, or meets P in one site q. In the latter case there is a unique site p of I missed by both; their X parts are disjoint. The integer field F=1_H+1_D−1−s has charge four and it is −2 at p, 0 at q, −1 on every other I point; it is 0 on O and 0 or −1 on X. Explicitly its norm is 46 (alternatively, the unique −2 gives defect two). Thus it has no positive site. At p the eigen-equation gives AF(p)=0. All neighbors of p are consequently zero coordinates of F: N_I(p) is contained in {q}, and D contains the whole fixed set N_X(p) minus H. Indeed d_X(p)=8−2d_I(p), and since p is outside H, H contains 4−d_I(p) of those neighbors; the remaining 4−d_I(p)≥3 must belong to D.

For fixed H and p all these D share this same set of at least three X sites and the same two sites of I minus (P∪{p}). Any two meet in eight, but any three would share at least five, contradicting the [rank-independent triple-eight theorem](../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md). Thus there are at most two such D per p. This pays for **all** their possible q simultaneously.

### 3. Complementary triple pairs and the 0,1,2-zero count

Each two-high H has at least L=13−z low partners among these M two-high hosts. At most six of those partners are noncomplementary. Every occupied triple consequently has its complement occupied. Let t be the number of occupied complementary pairs among the ten possible pairs of triples on I. Relative to a fixed triple, of the two triples in each other pair exactly one has intersection one; it determines a single missing p. Thus at most 2 min(3,t−1) low noncomplementary partners are possible per H. Put R=L−2 min(3,t−1).

For complementary classes of sizes m≤n take their two average X indicators A,B. Within either class the three I points are common; all pairs meet in eight, so their X parts meet in five. Therefore ||A||²=5+14/m, ||B||²=5+14/n. Across the two complementary classes all intersections are in X. With e low cross pairs we have A·B=8−7e/(mn), e≥Rn. As the coordinate sum of A+B on 76 sites is 38, 19≤||A+B||²≤26+14/m+14/n−14R/m≤26−14(R−2)/m. In particular every class has size at least 2(R−2), so M≥4t(R−2). Equivalently every complementary pair has the useful individual upper bound e≤floor(mn/2)+m+n.

For t=1, each class has at most 18 hosts. Fix one of its hosts H. The other m−1 hosts select 5-element intersections in its 19-point X part. Any two such 5-sets intersect in at most one because the three hosts already share the three I sites and a triple meets in at most four. No pair of X sites may be used twice, hence (m−1)·10≤171. Thus M≤36, impossible here. For t=2 through 10 the necessary M≥4t(R−2) fails for every z=0,1,2. (For z=0 this also follows by first bounding t≤3 from seven necessary complement partners per host, then t≤2 by charging four noncomplementary partners at three pairs.) For z=3 only t=4 or 5 survive, and every class size is at least four.

### 4. An independent 48-host energy constraint at z=3

Let Y be the sum of the M two-high indicators, Z the sum of z zero-high indicators, U the number of low unordered contacts inside Y, and e the low contacts between the two families. Orthogonal to 1,s the two residual fields are Y−M(1+s)/4 and Z−z(3−s)/14, respectively; use 1²=99, s²=23, 1·s=−11 and individual s-products 3,−4. Their mixed product is 7(zM/2−e), and their squared norms are bounded by
`7M²/4−77M+7e` and `3z²+14z`.
Indeed the first square is exactly 7M²/4+14M−14U, and 2U+e≥13M. For the second, Z²≤8z²+14z and its projection has square 5z². Cauchy thus gives
`49(2e−zM)² ≤ (3z²+14z)(7M²−308M+28e).`
At M=45,z=3 the maximal allowed integer e is 100. Consequently U≥ceil((585−100)/2)=243.

### 5. All possible t=4,5 footprints pay at most 240 low contacts

Select t of the ten complementary pairs of triples. Enumerate up to permutations of the six named sites only (not assumed graph automorphisms). There are three orbits for each t. Assign each of the 2t classes at least four actual hosts, with total 45; the verifier tests *all* residual compositions in each orbit. For a class A let d_A count its distinct missing p from noncomplementary one-intersection partners allowed in the selected triple list. Its complementary class B must pay at least (10−2d_A)m_A low edges by L=10; check this against floor(m_A m_B/2)+m_A+m_B from section 3 (and conversely for B).

To upper bound U, add these bounds only once per complementary pair. Count every remaining possible low edge by its unique missing p. For each p make the simple graph on occupied triples with an edge when the two triples meet in one and miss p. Each physical host has degree at most two in that p-graph by section 2. In a connected component of classes with total mass S the number of actual low edges is at most S, and at most 2(S−m_i) for each class i because each edge uses at least one end outside class i. Sum their minimum once per component and once per p. No disjointness of hosts between different p graphs is assumed; their **edges** are disjoint by their labels.

Using binary masks for the six sites, select the smaller numerical mask of each complementary pair. The complete six symmetry representatives are (7,11,13,14), (7,11,13,19), (7,11,21,25), (7,11,13,14,19), (7,11,13,19,21), (7,11,13,19,22). Five allow no integer composition satisfying even the individual complementary-cap checks. In (7,11,21,25) exactly 4960 compositions survive, and the preceding sum is at most 240 in all of them. This contradicts U≥243. These counts concern allocations of 45 hosts, not graph counts.

It follows that in the complete six-point-I case z≥4 and 96−2z≤**88 high 444 flags**. The thirteen-point case is not included in this theorem. Standard-library reproduction: run the companion with `python -I`; it uses only integers and the 720 relabelings of six positions.


## Exact standard-library verifier

```python
"""Exact integer checks for the d=6, 90-high-flags bound."""
from fractions import Fraction as F
from math import comb
def sq(total,n):
 q,r=divmod(total,n)
 return q*q*n+(2*q+1)*r
old=[2*13**2+sq(13,b)+sq(13*19,57-b) for b in range(1,5)]
assert old==[1610,1546,1538,1544] and min(old)>8*13**2+14*13
new=[2*10**2+sq(10,b)+sq(10*19,54-b) for b in range(1,5)]
assert min(new)>8*10**2+14*10
assert 1+comb(19,2)//comb(5,2)==18
for z in range(3):
 M,L=48-z,13-z
 for t in range(2,11):
  R=L-2*min(3,t-1)
  assert M<4*t*(R-2),(z,t,M,R)
 print('z',z,'hosts',M,'L',L,'no feasible number of complement pairs')
print('I=4, m10: exact squared lower bounds',new,'versus',940)
print('six-point I: at least 3 zero-high and at most 90 high flags')

M,z=45,3
E=[e for e in range(z*M+1) if 49*(2*e-z*M)**2<=(3*z*z+14*z)*(7*M*M-308*M+28*e)]
assert max(E)==100 and (13*M-max(E)+1)//2==243
assert [t for t in range(2,11) if M>=4*t*(10-2*min(3,t-1)-2)]==[4,5]
print('cross-low cap100, same-family low floor243, t=4/5')
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from math import comb
S=[sum(1<<i for i in p) for p in combinations(range(6),3)];ALL=63
par=sorted(min(a,63^a) for a in S if a<(63^a))
@__import__('functools').lru_cache(None)
def comps(x,n):
 if n==1:return [(x,)]
 return [(k,)+v for k in range(x+1) for v in comps(x-k,n-1)]
perm=[{a:min(sum(1<<p[i] for i in range(6) if a>>i&1),63^sum(1<<p[i] for i in range(6) if a>>i&1)) for a in par} for p in permutations(range(6))]
def do(t):
 M=45;seen=set();out=[]
 for aa0 in combinations(par,t):
  if aa0 in seen:continue
  seen.update(tuple(sorted(P[a] for a in aa0)) for P in perm)
  a=tuple(u for v in aa0 for u in (v,63^v))
  edge=[(i,j,63^a[i]^a[j]^(a[i]&a[j])) for i in range(2*t) for j in range(i) if (a[i]&a[j]).bit_count()==1] # 63 xor union
  es=[[ (i,j) for i,j,p in edge if p==1<<k] for k in range(6)]
  ng=[[j if i==k else i for i,j,p in edge if i==k or j==k] for k in range(2*t)]
  ds=[len({p for i,j,p in edge if i==k or j==k}) for k in range(2*t)]
  check=Counter();bs=(-1,); remain=[]
  for dd in comps(M-8*t,2*t):
   n=[4+w for w in dd]
   cm=[n[i]*n[i+1]//2+n[i]+n[i+1] for i in range(0,2*t,2)]
   if any(cm[i//2]+2*ds[i]*n[i]<10*n[i] for i in range(2*t)): continue
   check['basic']+=1
   ub=sum(cm)
   for ed in es:
    nn=set(i for e in ed for i in e)
    # upper per connected comp: 2m counts both ends; isolated star tighter
    unseen=nn.copy()
    while unseen:
     root=unseen.pop();C={root};old=0
     while old!=len(C):
      old=len(C);C|={v for i,j in ed if i in C or j in C for v in (i,j)}
     unseen-=C
     cost=sum(n[i] for i in C)
     for i in C:cost=min(cost,2*sum(n[j] for j in C if j!=i))
     ub+=cost
   bs=max(bs,(ub,tuple(n)))
   if ub>=243: remain.append(tuple(n))
  print(t,aa0,ds,check,'upper',bs,'remain',len(remain),flush=True)
  out.extend((aa0,ns) for ns in remain)
 return out
out=do(4)+do(5);assert not out; print('all z=3 cases strictly excluded')
```
