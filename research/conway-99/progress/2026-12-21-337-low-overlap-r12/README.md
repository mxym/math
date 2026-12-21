# Low-overlap same-positive 337 exchanges: hand packing and the next triangle-free bin

Zhang, Yongxian

All fields in this note are actual graph-coordinate fields. Assume two genuine 337s b,b′ on P={p,q} are clean: the two common neighbors C of p,q are negative in both, and neither field has a positive with a zero-zero triangle. Global absence of unit026 implies both. The twelve private sites of each root contain eight negatives of each field; the far 71 sites contain 17. Let r be their exchange, m the common internal edge count of the two exclusive negative shores S,R. Let A count private sites missed by both fields and f=25−r−A be their common far negative count. The [first triangle-free certificate](../2026-12-21-theta0-r12-A0/README.md) excludes r12, A0 with both negative shores triangle-free.

## A rank-free hand identity at A0

Suppose A=0, and write T for the f common far negatives, W for the eight common private negatives, J for the sixteen singly negative private sites, and U for the union of the exclusive far sites. The binary companion G=b+b′−d_p−d_q has charge four and no positive entries: it is −2 on T, −1 on P∪W∪U, and zero elsewhere. The row at a double is zero, so T is independent and anticomplete to every simple negative of G. Its simple negative set induces a 4-regular graph.

Let c_W,c_T be the C-to-W and C-to-T edge counts, and e_W the edges of W. For the combined total 2m of within-sign-shore edges, write m_Y (both private), m_M (private–far) and m_F (both far). Within the full private set, a special mate of C has degree one and every other private site degree three. Each c has exactly its two special private mates. Thus, counting old negative adjacency degrees of the sixteen single private sites in the field where each is negative,
```
48=(4f−2c_T)+(24−2c_W−2e_W)+(4−c_W)+2m_Y+m_M.
```
The four terms are contacts to T, to W, to C, and within the source exclusive sign shores. The common negative set C∪W∪T has e_W+c_W+c_T edges, also 37−2r+m by counting the edges on one original negative shore and removing its exclusive vertices. Eliminating e_W+c_T gives
```
c_W = 6 + m_Y − m_F.
```
In particular m_F≥m_Y+2. Also W–U=24−2e_W from the 4-regular simple shore and C–U=12−2c_T−c_W from the two original C degree counts. The degree sum on the original far exclusive negatives over both fields is 4(r−8). Bounding their own-sign near contacts by 2m−m_F yields
```
2m+m_F ≥ 4r−68+2e_W+2c_T+c_W.
```
At r19 this gives m≥2, but m2 forces all four own edges far and e_W=c_T=c_W=0, contradicting c_W=6−4=2. Thus r19/A0 implies m≥3 even without a negative-triangle assumption.

## Packing actual r12/A0 edges

At r12 the sign shores of the neutral norm24 difference are matchings ([short proof](../2026-12-21-theta0-r12-A0/README.md)). Exterior height h to either sign shore has Σ binom(h,2)=60−9m and Σh=120−4m, so Σ(h−1)(h−2)/2=15−5m on the 75 exterior vertices. Both p and q have height four when A=0, consuming six of this budget. Thus m≤1, and the hand identity forces m1, both own edges entirely far, and c_W4. Consequently every input's far negative graph is exactly one edge (and fifteen isolated vertices): the thirteen sites of T are independent and anticomplete to the four exclusive far sites. All four special mates of C are negative. Its private-zero set is edgeless as well: the full near graph (C and private sites) has 36 edges, each private zero has near degree three, and the old negative near edge count exceeds the far negative edge count by eleven from their respective degree totals 56 and 34. Therefore one far edge leaves no edge among the eight private zeros. C is anticomplete to those zeros since all four mates are negative.

For a fixed b, each r12/A0 neighbor omits both endpoints of b's unique far negative edge and at most two further old far negatives. Thus two such neighbors retain at least eleven common far negatives. Their four omissions on each private deck lie in the same six available sites (not b's four zeros and not the two special mates), so their common private negatives number at least six per deck. Adding C2, any two distinct neighbors exchange at most ten. With no016,018,020, any such exchange is seven, and the unconditional Fano matching gives at most two r12/A0 neighbors. With no121 as well, the r12/A0 graph is a matching. In the no026 clean branch each such edge has a negative-triangle endpoint by the [A0 certificate](../2026-12-21-theta0-r12-A0/README.md), so this matching is bounded by the number of non-triangle-free 337 fields. These conditions do not force r12/A0 edges to exist.

## Exact exclusion of r12/A1/m2 when both negative shores are triangle-free

After swapping p,q we may take private omission counts (0,1), with literal profile
```
p,q,C, P00,P01,P10,P11, Q00,Q01,Q10,Q11, F00,F01,F10,F11
1,1,2,   0,  4,  4,  4,   1,  3,  3,  5,  49,  5,  5, 12.
```
Use exactly the two-field local-star generation, codegree equations, edge and triangle reciprocity in the [A0 certificate](../2026-12-21-theta0-r12-A0/README.md). Add one exact row `mpos`: sum the internal degree at all centers of one exclusive sign. Its required value at m2 is four. Run `python3 verify.py` (standard library). The integer certificate gives every one of 107,093 local columns score at most zero, while the exact weighted RHS is +2481. Thus when both fields are triangle-free, at r12 a maximal internal count m2 requires A≥2. This does not exclude r12/A1 with m0 or m1.

