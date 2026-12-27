# The entire selected rank-seven E212 t=4 case is impossible

Zhang, Yongxian

Work on precisely the determinant-49, no-Fano, rank-42 N333=412, (M,S)=(0,1), E=C=212, (u,m,n,r)=(35,1,36,7) case. Let X be the 36 native sites, p the extra exceptional station, C=N(p)∩O, F=f(C) the ordinary negative sites of its signed field s, and t=|C|=4. **The six outstanding positive-p cases are excluded. Therefore the entire selected r=7 subcase has t≥5.** This changes neither the other r=6 case nor the existence status of E212, rank 42, or the graph.

Indeed the negative anchor [has already been excluded](https://github.com/mxym/math/commit/7f9f2e456eb2ebbd201b2a9b30b4941fd068fa61). The neutral anchor is exhausted by the 2026-12-27 neutral disjoint and earlier shared-shore results. A positive p cannot have positive neighbors, so B(p)=0. Equal positive shores [are excluded](https://github.com/mxym/math/commit/6a32a93c047ebf9851439ad8240dd6a7ab1c4d14); one mismatched site gives only 41 sites supporting the signed full star and genuine eigenspaces of dimensions ≥8,≥1, violating the [full-star ladder](https://github.com/mxym/math/commit/e2cb01d88992227b7ffa87258f5d6d17317d78f9). This leaves |C∩F|=b=0,1,2 and δ=e(C)=e(F)=0,1. The six native positive and seventeen negative sites satisfy all the signed and matching constraints used in the predecessor. In particular the positive p is removed from the remote-positive cardinality and native-neighbor counts, and U=N_X(p) has zero positives and 6−b negatives.

For all six cases impose the real incidence, spectrum and shared X, Y=X∪C∪F, whole-graph colored triangle/square census from the neutral disjoint verifier. The physical spectrum is the 607-column positive-anchor table, not the 468-column neutral one. The Y-spectrum and its open/edge floor are respectively those for n=44−b: eight true negative modes, at least one positive mode, and floor 240,236,226 for b=0,1,2. The signed edge cap uses p positive. Five of the new cases have strict integer certificates using just that shared census. For b=0, δ=0 impose two more constraints which hold on the actual graph:

**1. Every vertex link is a perfect matching.** For a center v and union A of any of the actual color classes let d_A(v)=|N(v)∩A|. Its 14 neighbors induce exactly seven isolated edges. Their count having both endpoints in A is at most floor(d_A(v)/2), and at least max(0,d_A(v)−7) since each of the seven edges can absorb at most one A vertex without being counted. This count is exactly the number of triangles centered at v with both other vertices in A. Sum either bound over every possible *center color*; the left side is a known linear combination of the same triangle variables while the right side is a pointwise integer function of observed station degrees. The checker uses unions of up to four non-W classes. These are necessary inequalities on real matchings, not a claim that every fractional local link lifts.

**2. Coarsened motif symmetry, with every native color forgotten.** The [canonical orthogonal extension](https://github.com/mxym/math/commit/dfd01a4649180c373529e26c86bdbeefd6eb6cf0) is diag(Q,f) in the partition X,O, with Q orthogonal, Q1_X=1_X, QL=LQ, L=A[X,X]. For each ordinary site o set x_o=1_(N(o)∩X); then Qx_o=x_{f(o)}. Coarse triangle and square counts are preserved under f **only after merging all native classes to one class**, retaining ordinary classes C−F,I,F−C,W; f exchanges the two private classes and preserves I,W. Here squares retain their unordered diagonal-label pairs.

To prove this rigorously, fix ordered, distinct ordinary labels and their locations around the pattern. An ordinary-only motif is respected by f directly; a native-only motif is unchanged. A triangle with one ordinary label has x_oᵀ L x_o/2 choices of its native edge. A triangle with two ordinary labels has their ordinary adjacency times x_oᵀ x_h choices. For squares with exactly one ordinary label, the number is
`(x_oᵀ L²x_o − x_oᵀL1_X)/2`:
the subtraction removes the identical-endpoint walks. With two consecutive ordinary labels use their adjacency times x_oᵀLx_h (for the oriented native positions); with two opposite ordinary labels use binom(x_oᵀx_h,2) for the unordered common native pair. With three distinct ordinary labels use the two specified ordinary adjacencies times the dot product of the two native footprints next to the native position. Every counted simple 4-cycle has no chord, since an edge with two common neighbors would violate λ=1. There are no other cases. All expressions are invariant by the orthogonal extension, and orientation/division conventions match on both sides under relabeling. Summing over ordinary names and keeping their cyclic positions proves exactly the coarse symmetry constraints coded here. This is not an assertion that f has a native permutation extension or that native sign colors are preserved.

|b|δ|columns|strict residual|
|--:|--:|--:|--:|
|0|0|6041|148454|
|0|1|5944|7324|
|1|0|5021|13307|
|1|1|4959|193912|
|2|0|3799|53689|
|2|1|3738|13314|

Verification uses exact integer inequalities and the same loose 4000 total-motif correction as the predecessor; the actual total is only 2310. No optimizer is used. Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py SIX_MODE_SOURCE FULLSTAR_LADDER FIVE_CASE_03f7af18 NEUTRAL_DISJOINT_DIR`, where arguments are the directories of their published verifiers. The older t≤3 exhaustion is recorded at [8475bf27](https://github.com/mxym/math/commit/8475bf2766d7e16b81c0017c17416d9ee576cbf0).
