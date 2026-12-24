# Two native three-station upper prices for the most expensive ordinary 016 mixed keys

Zhang, Yongxian

Let A0 count actual root incidences (b,p,f) at grade D=0 of a genuine 337 b and an ordinary 016 f. Earlier [Hoffman incidence](https://github.com/mxym/math/commit/47920210) identifies them bijectively with real pairs (C,f) with exactly one f-positive p and three f-negatives T in a maximum independent set C of size 22. The root is consequently not an independently marked factor. No rank or absent-type hypothesis is used in the two injections. In the native rank-38 coordinates the resulting simultaneous inequalities are
     
    A0 ≤ 98406·344·atom1288,
    A0 + 2 A3cap ≤ 8316·344·atom3525.

Here A3cap counts the subpopulation of costly sources whose three C-negative sites have a common neighbor; it is **not** the Fano/016 angular count A3. These inequalities bound the same A0. They do not supply two unrelated pools to add.

## First injection

Set g=f−1_C. It is an actual charge-two integer field of norm 16+22−2(−2)=42, sum −22. Its only negative doubles are the three sites T; these are independent. Its positive units are precisely the seven f-positives other than p. If g also equals f′−1_D for a second source, then f−f′=1_C−1_D, so f,f′ have no opposite nonzero overlaps. They share all seven positives of g and all three negative doubles. Their dot product is at least ten, exceeding the physical absolute bound eight for distinct nonantipodal ordinary 016 directions ([norm-16 products](https://github.com/mxym/math/commit/d54706bf)). They cannot be antipodal, so f=f′ and then C=D. Thus distinct sources give distinct actual g; even after marking its three independent negative doubles no denominator or projective sign quotient occurs.

## Second injection and its charge-four shape

Write D_T=(3I−A)1_T, where T is independent. Then ||D_T||²=3·23+6·2=81, g·D_T=3[7(−2)+4]=−30, and D_T has signed sum −33. Therefore
     
    K=−1−D_T−g

has charge four, norm 99−110+(81+42−60)=52 and signed sum −44. Its value at each site in T is −2. At a station outside T, write l for its number of T-neighbors, so K=l−1−g there. The integer defect sum ΣK(K+1)=52−44=8, of which the three negative doubles already use six.

We now show that the remaining two units of defect are used by an actual positive h touching two or three members of T. Use the unrestricted 016 C8 support (the eight row masks in the verifier); write q for the unique far f-negative outside C. The four f-negatives missing p are q and the three sites of T. Of the seven other f-positives, the counts of T-neighbors, sorted, are exactly (1,1,1,2,2,2,3) or (1,1,2,2,2,2,2) (sixteen of the 32 choices of p,q each). For the first case one common f-positive h sees all T, g(h)=1, so K(h)=1. The pair count Σ choose(l,2)=6 on these seven positive stations uses all six full-graph common-neighbor places of the three pairs of T. In the second case it uses five. The remaining common neighbor h of a T-pair cannot hit all three, which would consume three places. It is not f-positive (the remaining f-positive p misses T), cannot be f-negative by independence, and cannot be in C because it sees T⊂C. Thus g(h)=0, l=2 and K(h)=1. In both cases the defect equation proves h is the **sole** positive of K, the only negative doubles are exactly T, and all remaining coordinates are 0 or −1. Conversely a K obtained from a source determines its whole T, then g=−1−D_T−K; the first injection finishes the recovery.

Every such K gives choose(d,2) embedded paths (−2,+1,−2) where d=2 or 3 is the number of T neighbors of h; the endpoints are counted unordered. Counting all raw fields with this specified path can only overcount the eligible K. This second price avoids the all-nonpositive fields with four negative doubles that can enter the first independent-triple total, though it can in turn include unrelated path-marked fields. In the d=3 case it pays *three* path flags, not one. The d=3 and d=2 local template counts give no claim that the realized populations are in a 1:1 ratio.

## Exact atlas normalization

A pair of the 99 host vertices is a nonedge in 4158 ways. Its two vertices have 26 neighbors between them, leaving 71 possible third points nonadjacent to both after omitting the originals. Each independent triple is counted at its three unordered pairs, so there are 4158·71/3=98406 unordered independent triples. The two common neighbors of a nonadjacent pair give 8316 unoriented two-edge paths, with a unique middle. The two endpoint values in each price agree; there is no extra permutation factor.

In the canonical local-window convention of the original rank-38 atlas the marked charge-two cost-42 triple (−2,−2,−2) has folded label T0,W,(−4,52,2,2,2), atom1288. The charge-four cost-52 path (−2,+1,−2) folds to T2,W,(−3,45,1,2,1), atom3525. Their centered norms are respectively 42−44/9 and 52−176/9, both 6 modulo 7, so these are the ordinary nonisotropic W counts with multiplier 344, not native C-bin subtractions. The antipodal fold selects a canonical sign of the label; it does not divide the actual positive-charge source counts by two. Scalar products use (3I−A)²=7(3I−A)+2J. The standard library verifier recalculates all 32 shore templates and both folds, and optionally checks their indices in the published raw-key dictionary. Extract `./shells.json.gz` from [the original replay archive](2026-12-21-rank38-colored-neighborhood-fan/replay.tar.gz). Archive SHA-256: `12e018399f4071a61aaa7509efc87fe4c43d2ba47352a7811413fc03ec34e89f`; decompressed member SHA-256: `04176120ca828ebec65c7677f56f21b4d3e8cb63eebf623959a8151ba60c2ad8`.

## How to read the bound

At Θ=0, even without any 018/026 absence, either one of these native atoms vanishing forces no costly 016 entity whatsoever. More generally use their minimum with the actual shell j50, the Hoffman/angle price, and the new [high-negative-triangle price](https://github.com/mxym/math/commit/3b90294a), on the **same** costly stock. On the pure 016/337 face this gives E≤26 + Σ_(30≤T≤46)j_T ≥ 33300 − min(j50,A0 caps) and its radius-27 analogue with 47606. An unrestricted short comparison or an expensive contributor from a different neutral family cannot be canceled. We do not infer either atom uniformly small or a positive lower bound on Θ for the whole rank.

## Independent arithmetic

```python
"""Run: python3 -I verify.py [shells.json.gz]. The optional file is the original folded raw-key dictionary."""
import gzip,json,sys
from collections import Counter
from fractions import Fraction as F
M=[53,77,83,106,154,166,169,212]
dist=Counter()
for p in range(8):
 for q in range(8):
  if M[p]>>q&1:continue
  T=255^M[p]^(1<<q)
  dist[tuple(sorted((a&T).bit_count() for j,a in enumerate(M) if j!=p))]+=1
assert dist=={(1,1,1,2,2,2,3):16,(1,1,2,2,2,2,2):16}
def solve(m,y):
 t=[[F(x)for x in row]+[F(y[i])]for i,row in enumerate(m)]
 for j in range(len(t)):
  i=next(i for i in range(j,len(t))if t[i][j]);t[i],t[j]=t[j],t[i]
  d=t[j][j];t[j]=[x/d for x in t[j]]
  for i in range(len(t)):
   if i!=j:
    u=t[i][j];t[i]=[x-u*y for x,y in zip(t[i],t[j])]
 return [row[-1]for row in t]
def fold(E,a,c,vals):
 m=[[1,1,1,-9]]+[[3 if i==j else -E[i][j] for j in range(3)]+[1] for i in range(3)]
 z=solve(m,[a,*vals]);sh=[-(x.numerator//x.denominator)for x in z]
 n,h=sh[:3],sh[3];A=a+sum(n)
 dt=23*sum(x*x for x in n)+2*sum(n[i]*(7*vals[i]+2*a) for i in range(3))
 dt+=2*sum(n[i]*n[j]*(2-7*E[i][j])for i in range(3)for j in range(i))
 return (A-9*h,c+dt-22*A*h+99*h*h,*(vals[i]+3*n[i]-sum(E[i][j]*n[j]for j in range(3))+h for i in range(3)))
for kind,E,a,c,v,b,idx in [('T0',[[0]*3 for _ in range(3)],2,42,[-2]*3,(-4,52,2,2,2),1288),
 ('T2',[[0,1,0],[1,0,1],[0,1,0]],4,52,[-2,1,-2],(-3,45,1,2,1),3525)]:
 g=min(fold(E,s*a,c,[s*x for x in v])for s in (-1,1));assert g==b
 if len(sys.argv)>1:assert json.load(gzip.open(sys.argv[1]))['raw'][idx]==[kind,'W',list(g)]
assert 4158*71//3==98406 and 4158*2==8316
print('PASS 32 C8 templates; independent triple and marked-path folds; host flag normalizations')
```
