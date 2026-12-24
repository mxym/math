# Expensive 016 keys reflect in a real distance-14 matching of 337 fields

Zhang, Yongxian

This is a whole-graph bound on one expensive cost layer, not a nonexistence theorem. All vectors and dot products below are integer vectors on the 99 vertices of a hypothetical SRG(99,14,1,2). Write B for the number of true 337 fields of charge +3 (two positive, 35 negative sites), C for both a 22-vertex Hoffman coclique and its 0/1 indicator, and d_p=(3I−A)e_p. Ordinary 016 lines have two independent eight-vertex shores. A costly source is an actual ordinary 016 / true 337 incidence at a good rooted slot of grade D=7+b·f=0; its mixed key costs 50, all other 016-derived keys cost at most 46. A0 counts sources, so it also bounds distinct cost-50 keys.

## From one costly endpoint to an entire 337 field

[The Hoffman bijection](https://github.com/mxym/math/commit/47920210acd858ddca00c73ddaf598b49ff4737d) identifies a source with (C,f), where C contains one f-positive p and three f-negatives, and b=d_p−f−C. The other b-positive q is the unique f-negative outside C and the neighbors of p; p,q are nonneighbors. Off p and q, the seven other f-positives are b-negative, the four f-negatives neighboring p (the good zero quartet) and the three f-negatives in C are b-zero. The fourteen neighbors of p split as four zero and ten negative under b. Each C vertex except p is far from p. Thus C meets the 337 in (1 positive,18 negative,3 zero). Conversely such a pair (b,C), with unique common positive p, determines f=d_p−b−C: d_p·b=13, d_p·C=3, b·C=−17, so its norm is 23+37+22−26−6−34=16. It is an integral neutral of that norm and hence an actual 016. Its value at p is +1; the three zero sites of C give f-negatives; all other C sites are f-zero. The bijection recovers a costly source. Distinct sources for a fixed b and p cannot occur by uniqueness of the ordinary 016 occupying a given good slot (p,Q); Q is fixed by b.

The two graph common neighbors of p and q are nonzero for neither sign of f (they see both signs and each shore is independent), and therefore both b-negative. Let J be the b-negative sites neighboring neither positive: |J|=35−10−10+2=17. Of the 25 b-negatives far from p, eighteen are in C and seven are f-positive. The four neighbors of q in C must all be b-negative (the three b-zero members of C are in the same f-negative shore as q). Four of the seven f-positives neighbor q. Thus J admits an independent cover of size three with independent 14-vertex complement. Every vertex in J has exactly two neighbors in the whole b-negative shore, by Ab=−4b−6. In particular the induced graph on J has at most six edges, is bipartite, and all its edges meet an independent three-set. Let B* count genuine b satisfying both the negative common-neighbor condition and this necessary J test, without restricting charge field totals artificially.

A finite addendum to the test: for each of the seven f-positives x not equal to p, mark the pair (number h of neighbors among the 18 far b-negatives in C, indicator that x neighbors q). The other three sites T in C are precisely the three far f-negatives other than q; hence h=4−|N(x)∩T|. The two possible seven-pair multisets are 10,20,20,21,31,31,31 and 20,20,20,21,21,31,31. This does not assume an actual completion; the 32 labeled 016 cases are covered by the checker below.

## Two expensive endpoints force an involution

Write f=d_p−b−C and t=d_q−b−D for the two oriented ordinary 016s. Then f,t have opposite signs at p,q. Elsewhere, on any b-negative site they are nonnegative: near either root its Hoffman indicator vanishes and the formula yields zero; far from it, it gives zero or one. Likewise on b-zero sites they are nonpositive. Thus f·t≥−2. Neither coclique contains the other root, and they are distinct. Since d_p·d_q=2, d_p·b=d_q·b=13, b·f=b·t=−7 and d_p·t=d_q·f=−7, one has C·D=13+f·t≥11.

If the half-distance of two distinct Hoffman cocliques is r, their independent difference shores have r vertices each and admit at most 99−19r+r² blind vertices, whereas their 22−r common points are all blind. Thus (r−7)(r−11)≥0; r≥7 by the neutral cost floor. Here their intersection is 11 or 15 exactly. At intersection 15 they are matched Fano endpoints, p and q in opposite exclusive shores. But by the matched-angle classification of 47920210, a contributing root in an exclusive Fano shore requires angle three, not four (at angle four each paying root is in the common blind part). At angle three, with the paying root positive in the Fano orientation, its two common Fano/016 negatives are both neighbors of p by [the C8 contact calculation](https://github.com/mxym/math/commit/8a4ccd4db8aa93fca54869b1408c8c782a0958cd). The other b-positive q, a nonneighboring f-negative outside the paying coclique, is consequently outside both exclusive shores. Contradiction. Therefore |C∩D|=11, f·t=−2, and no additional site is shared by f and t.

The eleven points of I=C∩D are remote b-negatives: a b-zero there would carry (−1,−1) in (f,t). The small independent three-covers supplied by the two roots are disjoint, since their members are respectively f- and t-positive. All edges of the remote 17 now run between these two three-sets, and every point of I is isolated in the remote graph.

Let w=f+t, a genuine signed-unit neutral of norm 28 with zero at p,q; at each root it has four neighbors of each sign. Indeed f has four negative neighbors at p and t has four positive neighbors at p, none shared; interchange the signs at q. Put b′=b+w=d_p+t−C=d_q+f−D. In C the only negative of t is p: its three other possible b-zero sites are f-negatives disjoint from t. We have C·t=−7+7+2=2, so C also contains three t-positives. The Hoffman bijection applied to (C,−t) shows b′ is a true 337 with an expensive p-end; (D,−f) does the same at q. At p and q its values are +1, so its positive pair is unchanged. Reflecting again returns b. Since w≠0, the double-paying b form a fixed-point-free matching; every pair has half-distance 14. At either root b's and b′'s good quartets are disjoint (the original signed neighbor sets supporting f,t at that root). Such an edge is an actual short pair, but never an unanchored **common-slot** comparison edge at either root. Do not deduct it from unrelated distance histograms.

## Three genuine stock caps on the *same* matching

Let K count its unordered edges. There are 2K double-paying b and A0 ≤ B*+2K, as well as A0≤2B*. Each edge uses one unoriented w line with at least two height-four zero sites. For a fixed orientation w there is at most one unordered decomposition w=f+t into 016s: on two distinct decompositions no cross-summand is common or antipodal, and every cross-product is at most 6, by the unrestricted [no product seven and long-sum uniqueness](https://github.com/mxym/math/commit/d54706bf). The sum of all four cross-products could then not be ||w||²=28. For the given f,t, the two opposite-overlap sites recover the unordered p,q; fixing f positive at p gives C−D=d_p−d_q−f+t. The eleven blind exterior points of this norm-22 independent difference are all of I (at r=11 the blind bound is 11). Thus C,D and then b are recovered uniquely. Replacing w by −w recovers the partner. Each edge is likewise a balanced real pair of 016 lines with |product|=2, exactly two common sites with opposite signs in f,t, one on each shore; those two are nonadjacent. An unordered pair of such lines fixes the line of w (there is a unique choice up to global sign giving product −2). Write T2_bal for the number of these physical unordered pairs and L028_2hi for the number of physical unoriented 028 lines having at least two height-four zero vertices.

Let H11 denote unordered pairs of actual Hoffman sets meeting in 11. Order any fixed C,D canonically, choose p∈C\D (eleven options). Exactly four sites of D\C neighbor p by Hoffman regularity and independence, leaving seven possibilities for q. For fixed C,D,p,q, the support of w is forced modulo 2 by w ≡ d_p+d_q+C+D since w=d_p+d_q−2b−C−D. Two signed unit neutral 028 lines on the same support must be identical up to sign: otherwise their half-sum and half-difference would be nonzero, integral, disjoint neutral fields of combined cost 28, both cost at least 14. This would give two disjoint Fano lines, [which is impossible](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-norm14-all-intersect-orthogonal-ten.md). This proves
     
    K ≤ min(T2_bal, L028_2hi, 77 H11).

This uses actual geometric H11 exchanges, not a raw residue total or a count of 337 pairs admitting two common slots. The reflected 337 pair itself admits *neither* common slot. H11 is already a reserved part of the independent 022 stock: its two oriented difference fields identify their two original cocliques by the equality of the blind bound. An independent r=11 difference has no height-three or higher zero: the blind bound comes from 1_{h>0} ≥ h−choose(h,2) on the exterior and equality at both ends forces h≤2. In particular these orientations cannot be any of the height-three-or-higher 022 differences paying twice for a grade-four Fano pair: in the e=0, x=1 case of 47920210 the 2-by-2 overlap has exactly three edges, so some common site misses one of the two opposite sites and its height in the difference is three (its two original degree-four supports have exactly one common opposite neighbor there). The other case has e=1. Thus 2A4^1≤U022[e≤1]−2H11 for the actual normalized counts. In particular impose [ℓ27+V6(5)+2H11≤N022[0]](https://github.com/mxym/math/commit/5c9fd2e4) on this **same** H11, not an independent copy, with H11≥ceil(K/77).

## Rank-38 extraction and use

Let T−,T0 count, respectively, negative and zero common-neighbor incidences of the two positives over all actual b. A positive middle is impossible, so T−+T0=2B. At rank 38 these are 8316·344 times atom2812 and atom2813 of the native atlas, in that order. There are 99·84 ordered nonadjacent root pairs, each has two common middles, and endpoint reversal fixes the configuration, not the labeling, giving exactly 8316 physical unoriented paths. The nonisotropic chart multiplier is 344; the folded middle-color vectors for (+,−,+)/(+,0,+) have labels ('T2','W',(-6,70,2,0,2)) and ('T2','W',(-6,70,2,1,2)) as spelled out in the verifier below. Thus B*≤floor(T−/2)=B−ceil(T0/2). The more restrictive remote-cover count need not be itself a native coordinate.

In the no-018/no-026 face the two real short-or-mixed demands are E≤26+M≥33300 and E≤27+M≥47606 ([radius 26](https://github.com/mxym/math/commit/ed1cde4)). With P any of the simultaneous upper bounds on A0 here or in its original stock ledger, both give E≤k+Σ_(30≤T≤46, even)j_T ≥ demand_k − min(j50,P). E≤k here denotes the unanchored common-slot basis contribution, not every physical short pair. Nothing estimates the whole E or the whole cheap-key stock away. The physical stock constraints are genuine conditional improvements; neither atom2813 nor K is asserted positive on every surviving graph. No full face or rank is excluded by this argument.
## Native Hoffman sets and the full residue-2 budget

Fix the rank-38 station chart. H=G222 is the number of all Hoffman cocliques, H0=C222 the number of *original-native* Hoffman sets (zero class of the station lattice, as in [the chart definition](https://github.com/mxym/math/commit/15ce10aa)). F=G014 counts signed Fanos, so F/2 is the number of matched Hoffman edges, and L=G016/2 is the number of physical 016 lines. F0=C014 counts original-native signed Fanos and is the zero form in this chart. There is no assertion that all the Hoffman sets are original-native, or that H0≤3 on this unrestricted chart (that small bound was on a specific smaller face).

For a native C the centered indicator 1_C−(2/9)1 pairs to zero modulo 7 with every integral neutral field: the neutral sums vanish and the station generators d_x have scalar products 7f(x) with f (centering constants do not contribute). Thus 1_C·f≡0 mod 7 and such a C never gives the scalar −2 of a costly source. The oriented shell convention for the folded atlas has exactly C222=(9/2) nonneg('C', (−2,22,1)), while C014=0. See the exact 138-column checks below. The normalized C-station count is not itself the physical negative incidence count.

For an unoriented 016 line f let Q2(f) count actual Hoffman sets with (C·f)^2≡4 mod 7. On a matched Hoffman edge induced by a Fano v, the two scalar products with f are (7s±a)/2, where a=v·f, |a|≤6. Hence both endpoints contribute or neither, and they contribute exactly when |a|=3 or 4. At most one orientation of f pays on any C. The matched source identity and the two possibilities at angle 4 in 47920210 therefore give
     
    A0 + A3 + 2 A4^0 ≤ Σ_(physical f lines) Q2(f) ≤ L(H−H0).

Here A4^0 denotes angle-four pairs with zero shared 016 support in the common Fano blind set; A4^1 denotes the other case. The left gap counts actual nonpaying residue-2 coincidences also on unmatched C. More explicitly, |C·f| is at most 8, and a nonnative residue of square 4 gives absolute value 2 or 5. In unsigned shore order only (0,2),(1,3),(0,5) are possible: a single site in one shore has four nonneighbors in the other, and two distinct same-shore sites have at most two common nonneighbors in the other eight-vertex shore (each has four neighbors, with at most two in common). Thus only (1,3) pays. This yields an exact expression for the full gap before imposing any angular restrictions.

For a useful simultaneous bound put l=F/2, n=H−H0, and u the number of matched Fano edges with one native endpoint. None has two: otherwise their difference would be a native Fano, contrary to C014=0. Hence
     
    max(0,H0−(H−F)) ≤ u ≤ min(H0,l).

Precisely n−2l+u unmatched Hoffman sets are nonnative; only the l−u matched edges with two nonnative endpoints can pay, since in either relevant angular class both endpoints have nonzero scalar residue. Let

    S = min(U024[e=1]/2, 32L, G228^ind) + U022[e≤1] − 2H11.

The first term is the proven [single-receipt angle-three cap](https://github.com/mxym/math/commit/37a38cde1726196626b34d5601d31458ed2f69fe); its units are physical pairs, with U divided by two because it counts orientations. The second term is the angle-four two-end cap above. Then
     
    A0 ≤ min( L(n−2l+u)+S, L(n−u) ).

In particular A0≤L(n−l)+floor(S/2) by averaging the two bounds (use integral S, taking the floor in the first min if necessary). This last inequality is an additional simultaneous row, not always the strongest of the preceding ones. One may also bound the individual unmatched contribution by L·min(H−F,H−H0−F/2). The benefit of removing original-native unmatched cocliques can be zero when H0≤F/2, and the new 337 color cut can have zero benefit when T0=0; neither claim of a strictly positive unconditional numerical margin is made.

## Exact checker

```python
"""Usage: python verify.py atlas.json.gz [shells.json.gz]
The first file is the published 138-coordinate rank-38 native station atlas (uncompressed SHA-256 a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459)."""
import gzip,json,sys,hashlib
from collections import Counter
from fractions import Fraction as F

M=(53,77,83,106,154,166,169,212)
def profile(p,q):
    T=(255^M[p])^(1<<q)
    return tuple(sorted(10*(4-(a&T).bit_count())+((a>>q)&1) for i,a in enumerate(M) if i!=p))
assert Counter(profile(p,q) for p in range(8) for q in range(8) if not ((M[p]>>q)&1))=={
 (10,20,20,21,31,31,31):16,(20,20,20,21,21,31,31):16}
v=gzip.open(sys.argv[1],'rb').read()
assert hashlib.sha256(v).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
A=json.loads(v); N=A['native']; R=dict(A['ie'])
def q(v):return F(v) if v else F(0)
for i in range(138):
    assert q(N['G337'][i])==4158*344*(q(R['atom2812'][i])+q(R['atom2813'][i]))
    assert q(N['C222'][i])==(i==122)
    assert q(N['C222'][i])==F(9,2)*q(R["nonneg('C', (-2, 22, 1))"][i])
    assert q(N['C014'][i])==0
if len(sys.argv)>2:
    raw=json.load(gzip.open(sys.argv[2]))['raw']
    assert raw[2812]==['T2','W',[-6,70,2,0,2]]
    assert raw[2813]==['T2','W',[-6,70,2,1,2]]
print("PASS: both 016 C8 profiles (32 cases); all 138 path and original-native columns")
```
