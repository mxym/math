# Tangent-residue prices for nonnative boxes at both anchors

Zhang, Yongxian

Assume the rank-38 face G016=G026=G337=0. Write T0,T1 for the global physical boxes with native/nonnative norm-28 sum, E8,E6 for the numbers of actual norm-18 pairs whose absolute product is eight/six (splits of norm-20/norm-24 anchors, respectively). The following inequalities use actual boxes and hold without assuming T0=0:
```
2 T1 <= 48 E8 + 96 T0,      2 T1 <= 104 E8 - 16 T0,
2 T1 <= 30 E6 + 30 T0,      2 T1 <=  48 E6 - 16 T0.
```
In particular **2 T1 ≤ (960/23) E6**, without the native population appearing on the right; and 2 T1≤96E8. On the no-native subface the constants on E6,E8 are 30,48. These are not upper bounds on the entire rank-38 graph count.

**Tangent fibers.** Fix a true oriented anchor of norm Q in {20,24}, write its 018 splits as ±t after subtracting half the anchor, and put (T,M)=(13,1) or (12,2), respectively. Each half-field has norm T. For distinct splits, the products of the actual norm-18 corner vectors include Q/4 ± t·u; absolute values exceed neither 9 (10 needs forbidden 016) nor may they equal 5 (needs 026). This gives the actual off-diagonal angles ±1,±2,±3,±4 for Q=20 and {0,±2,±3} for Q=24 (as allowed sets, not guaranteed occurrences). A physical box at this anchor is equivalent to |t·u|=M, with the two remaining axes recovered as the sum and difference. In particular this tangent condition depends only on their projective residues: the two residue products ±M mod 7 allow no other actual magnitude in these lists. Equal projective residues are tangent (T≡−M); orienting them equally in the quotient gives mutual real −M. This edge's norm-28 difference is native; conversely a native box forces equal projective residues. Thus the graph of splits is a graph on full projective residues, with each vertex replaced by a clique of mass m and each edge replaced by a complete bipartite graph.

Fix one such group of mass m and orient each of its nonnative neighbors to have real inner product −M with the center, which then holds with every center-group member. For center t0 put e=bar(t−t0). This is a nonzero singular vector of the four-dimensional plus space perpendicular to the anchor and t0; different neighbor groups give different e. For vectors e,e' in a common singular generator, t,t' have product T ≡−M modulo 7, hence real product −M when distinct. Including all m central splits, such a generator therefore contains at most 14/M centers and physical neighbors together: their Gram is 14I−M J. The 64 projective singular directions in the hyperbolic quadric split into eight disjoint generator lines in either ruling, so the weighted number of nonnative neighbors at this group is at most 8(14/M−m). Summing at each physical split, in each case each box is counted twice. This proves the respective bounds 104E8−16T0 and 48E6−16T0.

**The unweighted degree at a norm-20 anchor is at most 48.** In the split four-space identify e with a nonzero rank-one 2×2 matrix. We may choose the residual inner product to be the polarization of its determinant. There are 384 such matrices. If two neighbors have residual polar product 1 then their true product would be T+1≡0, impossible. The graph joining matrices of polar product 1 is 49-regular; its least eigenvalue is at least −7. The checker proves (A+7I)(A−I)(A−7I)(A−49I)=0 on a single coordinate column. The determinant-preserving row and column actions are transitive on nonzero rank-one matrices, proving the whole operator identity; connectivity is also checked. The ratio bound gives an independent-set size at most 384·7/(49+7)=48 (apply A to the indicator minus its constant mean). Hence the simple graph on distinct projective residues has maximum degree at most 48. Its weighted edges obey 2T1≤48 sum m²=48(E8+2T0), by 2mn≤m²+n².

**The norm-24 anchor: unweighted degrees 30, and 25 at mass two.** Here c=e·e' modulo seven determines the ordinary product of two distinct chosen lifts t,t' exactly: for c=0,2,4,5,6 it is respectively −2,0,2,3,−3; c=1,3 are impossible. Choose one physical representative from each distinct neighbor group and write d for their number. Summing the Gram of these representatives projected orthogonally off all m center vectors gives the row
```
sum_(i,j) [ (14−2m) (t_i·t_j) − 4m ] >= 0
```
for m=1,2, since the m-center Gram is 14I−2J and every cross product to it is −2. The diagonal has product 12.

For clarity the exact scalar price uses only four finite squares in addition to this one real Gram row. Classify an ordered pair of nonzero singular matrices (e,f) by: if f=t e use t−1 for t=1..6; if they are independent and perpendicular use 6; otherwise use 6+(e·f mod 7). For any integer function z on the 13 classes the row
```
sum_a ( sum_(chosen e) z(class(a,e)) )² >= 0
```
holds. Its per-pair coefficient depends only on class: row/column transitivity and interchange of factors reduce the first entry to a fixed matrix. The checker confirms constant coefficients over *all* second entries for this fixed first entry, including inverse-scalar classes which are combined. This avoids assuming any symmetry of the original graph. Normalize ordered pair frequencies by d, so the diagonal variable is 1 (d=0 is trivial) and their total is d. The four chosen functions are printed directly in the checker. The row+column same-ruling ordered pair frequency is at most 2(7−m), counting a collinear pair twice, since either ruling line has at most 7−m selected members. Combine the latter row, the projected real Gram, four square rows and frequency nonnegativity. The exact upper bounds are 465603/15365 <31 for m=1 and 153031/5929<26 for m=2. For any m≥1 the 30 bound applies by forgetting the other m−1 central members.

**Accumulating true masses.** At a projective group P write k_P for its number of neighbor groups, weighted degree D_P=sum_{Q~P} m_Q. Then 2T1=sum m_P D_P=sum m_P k_P + sum (m_P−1)D_P, by reversing incidences. Since D_P≤8(7−m_P), k_P≤30 (≤25 for m_P=2), one has
```
m_P(k_P−30) + (m_P−1)·8(7−m_P) <= 30 binom(m_P,2)
```
at every 1≤m_P≤7, giving 2T1≤30E6+30T0. Taking the positive linear combination with the other norm-24 bound eliminates T0 and yields 960/23. No chart enumeration, weighted-vertex divisibility, or floating optimization is needed for replay. Run `python -I verify.py`. This is separate from, and compatible with, [the cross-plane nonvisible simplex count](https://github.com/mxym/math/commit/7ce99b4d50cda871d1474557cc2da756827f6a45).