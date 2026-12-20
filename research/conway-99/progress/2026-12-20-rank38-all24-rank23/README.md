# Every connected 24-site component has contact rank at least 23 over F7

Zhang, Yongxian. In a hypothetical SRG(99,14,1,2), fix any triangle and consider any connected 24-site component W of its 36 near sites. Let C be its 24-by-60 binary incidence to the far sites. **rank_F7 C ≥ 23. Its kernel on the near side is either zero or a single centered harmonic line: ker Cᵀ ⊆ ker(3I−W).** This imposes no connectedness or modular assumption on the other 12 sites and is not a nonexistence proof for all roots or all rank-38 graphs.

## Why a two-step chain is the only alternative

Here W also denotes the component adjacency; write L=3I−W, D the matrix of same-color membership (ones on its three 8-by-8 diagonal blocks), and F the 60-site far adjacency. The SRG two-path equations give
```
CCᵀ = 12I+2J−W−W²−D,    CᵀW + F Cᵀ = 2J−Cᵀ.
```
Every row of C has ten entries. Consequently ker Cᵀ is centered and W-invariant. The first matrix acts as 40 on constants and 4 on the two-dimensional space of color-constant differences, both nonzero in F7; the three fiber constants span a nondegenerate space as each fiber has size 8. Hence every kernel vector of Cᵀ is zero-sum in each fiber, where the first displayed matrix equals −L² modulo 7. Write K=ker Cᵀ. Then L²K=0. By the preceding universal four-contact theorem, dim(K∩ker L)≤1. If dim K≥2, it must be a single chain: k,h∈K with Lk=h≠0, Lh=0. It suffices to exclude these chains. Equivalently, the two previously stated universal restrictions give dim K≤2, and here equality is eliminated.

The preceding four-contact theorem and its data are in the [companion atlas](https://github.com/mxym/math/commit/ce41577) and [unified reproduction package](https://github.com/mxym/math/commit/3204e9d).

## Exhaustive chain normal form

Use the same complete 86-chart enumeration of connected cubic 24-site wings obeying the old-neighbor capacities as in the companion universal atlas. All cases preserve the three color labels in the isomorphism quotient; permutations of π in one fixed native matching pair are identified only by its simultaneous stabilizer, and representatives from different matching-pair orbits are disjoint. Thus the class counts below are unweighted and are not the corresponding labeled chart counts.

Set H=ker L∩1^⊥ and choose its canonical RREF basis b₁,…,b_d; d≤4 was checked in the atlas and again while scanning. Since L is symmetric and 24≠0 mod7, a nonzero centered h is liftable via Lk=h, Σk=0 precisely if h is orthogonal to H. In particular there is no liftable ray if the restricted dot form on H is nondegenerate. Normalize h=Σc_j b_j by its first nonzero coefficient being 1. Simultaneous Gaussian elimination of [L;1ᵀ] with the b_j on the right both checks solvability and produces a particular centered lift k₀(h). All lifts are k₀+H. If the first nonzero c_j is at j*, take only Σa_j b_j with a_{j*}=0: this picks exactly one lift of each possible hidden plane because the other choices differ by h inside that plane. The program verifies Lk₀=h at every site for every retained h. A two-step Jordan plane has precisely one harmonic projective ray and so cannot be missed by these normalizations.

Each of the 60 far sites has four distinct contacts in W, by the fixed first two intersection moments as in the companion proof. A putative doubly invisible chain forces h·1_w=k·1_w=0 for every contact four-set w. Restrict to these, the old common-neighbor capacities and the three (at most two) color quotas. Every distinct local pair i,j must be used Q_ij times, where Q=CCᵀ; contact words cannot repeat or share three sites. Check coverage for each pair, then repeatedly force every possible row through a pair when all are needed, or prohibit all remaining rows when the quota is filled. Prevent triple collisions with forced rows. The counts are:
```
dim H | ordered classes | with lifts | chain planes | pass initial pair cover | after propagation
1     | 123585          | 16550      | 16550        | 25                      | 1
2     | 5200            | 1041       | 9786         | 0                       | 0
3     | 123             | 42         | 6174         | 0                       | 0
4     | 11              | 1          | 2744         | 0                       | 0
```
The lone remaining rooted case (native pair orbit 64) has q,r,π=05063dd,022fca3,0af4447. Site numbering and 8-permutation encoding are the same as in the atlas: the first native mate is i xor 1, the first two cross-fiber maps are identities, and π goes from the last fiber to the first. There are exactly 375 contact words orthogonal to its one possible chain. Each contains an even number of the six pairs from site 1 to 6,7,13,15,19,23; their prescribed multiplicities are 1,1,1,2,2,2. Their sum 9 is odd, a contradiction. This test is checked from the actual words and matrix, independent of any solver status. The separate small verifier gives the two actual chain vectors and regenerates the 375 rows directly from the graph.

## Reproduction and scope

Compile `chains.cpp` with a C++17 compiler (e.g. `g++ -O3 -std=c++17 chains.cpp -o chains`). Run `./chains 0 22`, `./chains 22 44`, `./chains 44 66`, `./chains 66 86`; SUMMARYCHAIN reports dimension, chart count, charts with one or more formal chains, candidate lifted planes, pair-coverage passes, final planes, final charts, and thin final charts. The final three columns are zero; one SIXPAIRS line in the [44,66) range verifies the parity certificate. The earlier propagation-only receipts make the singleton prior to that last cut explicit. Run `python3 six-pair-check.py` for an independent standard-library check of the exceptional chart. The theorem does not itself establish that a connected 24-site component ever occurs, that every component has full contact rank 24, nor that every rank-38 graph has such a triangle.
