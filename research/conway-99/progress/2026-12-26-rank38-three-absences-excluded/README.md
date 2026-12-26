# Rank 38: no graph can omit all three genuine markers 016, 026 and 337

Zhang, Yongxian

**Theorem.** In any hypothetical strongly regular graph with parameters (99,14,1,2) and the repository's rank 38, at least one of genuine 016, genuine signed-unit 026, and genuine 337 occurs. No condition is put on 018. In particular this excludes the entire remaining J=0 part of this three-absence face, not merely another exact marker palette or an angle interval. It does **not** exclude all of rank 38 or solve the Conway graph problem.

Here g is the number of true positive-charge cost-21 fields (121), J the number of native Hoffman 22-cocliques. The previously established [J≥1 exclusion](https://github.com/mxym/math/commit/0c2ec607f4f6f3519e4903d1b20c4302469b2228) leaves J=0 on the face in question. Genuine-026 absence does not assert that raw 026 is empty; indeed nonunit 026 axes are essential.

## 1. Counting the second moment of the real boxes

Fix one orientation on each unoriented cost-26 output axis Q and let n_Q count its unordered decompositions into actual signed-unit 018 pairs. Distinct summands in an output and choosing the opposite orientation do not count twice. Let E=Σ n_Q and K=Σ n_Q(n_Q−1). The [true inversion](../2026-12-24-nonunit026-splits/README.md) gives exactly 3g one-double and g two-double axes and no other nonunit shape; genuine 026s are absent here. Write s,d for the respective box capacities, initially using the published [s=3](https://github.com/mxym/math/commit/617e6b0d75aacbf9f5d65c852a653621b4912f2c) and [d=16](https://github.com/mxym/math/commit/64ea5c89b4eb59e81d2aba6b5f2a07d6c04e9580).

In the original 221-coordinate ledger E=a[5]. For clarity K is exactly TWICE the sum of tr.count(26) times vs[(tr,index)] over the Cartesian box types of total 72; it is not a new freely chosen variable. In fact each unordered pair of different decompositions Q=a+b=c+d gives the two companion axes a−c and a−d. The three axes are nonzero mutually orthogonal (because a,b,c,d have the same norm 18) with squares adding to 72. Reversing the orientation of Q or swapping points in the two splits just reverses or interchanges the companion axes. The four endpoint lines are recovered by the four choices (Q±(a−c)±(a−d))/2. Thus choosing a cost-26 position in an actual unordered box corresponds to one unordered pair of splittings at that axis. A (20,26,26) contributes two positions; a (22,24,26) one. The other original type (16,26,30) is retained in the algebra and vanishes on this face. No 28-index ambiguity enters these types. The same count is the one in the original base.py rows 26pairs and 26tan.

The following are direct integer moment inequalities (empty axes count):
  
    E ≤ (3s+d)g
    K ≤ (d−1)E
    K ≤ (s−1)E + d(d−s)g
    K ≥ 2l E − [l(l+1)+3 max_{0≤n≤s}(2ln−n(n−1))]g     (l=0,...,d−1).

For the second upper bound n(n−1)−(s−1)n=n(n−s) is nonpositive on the smaller boxes and at most d(d−s) on the larger. For the lower row use (n−l)(n−l−1)≥0 on each integer large box and the displayed finite maximum on each small one. These prices may occur together; they describe the same E,K in every row, not disjoint extra credits.

With s=3,d=16 the exact certificate-p.json on all 221 columns yields

    K ≥ (14174393816870302147221366301843588065536551120 /
         121792458190936803709723652379612887281551039) g > 116g   (g>0).

Independently certificate-g.json gives g>2445 in this same relaxation, so g>0 is not assumed by normalization. Both identities have only nonnegative inequality multipliers and free equality multipliers; the verifier rebuilds the pinned atlas and all the imported rows. The previously published lower g≥2110 would also suffice for positivity.

## 2. A rank-free bound of ten on a real two-double box

This step requires only the absence of genuine 016 and genuine 026, with no restriction on 337 or 018. Fix Q with adjacent opposite doubles p,q. For each split put w=x−y. The [exact signature theorem](https://github.com/mxym/math/commit/64ea5c89b4eb59e81d2aba6b5f2a07d6c04e9580) gives w²=46, w⊥Q, all w zero at 15 named sites, and ±1 on 18 singles. After flipping the last three coordinates in its first block, the three 6-coordinate words are balanced. Distinct unordered splittings have different projective signatures, and any two signatures have inner product σ=±2. Their genuine full differences can have inner product ONLY σ, +6 or −6. Indeed an absolute-two product requires disjoint outside supports and hence equals the signed σ exactly. No heuristic for the seven exterior support points is required below.

Use the 33-site 121 geometry and notation proved in the [original diagram and rank-free projector](https://github.com/mxym/math/commit/93da27eb047d7fe8a52867957f924e9060f14dac): p,q and their common triangle cap; O,A (three far singles each), M,P (six near singles each), U,V (the six zero tips on each side). In the order p,q,cap; O,A,M,P; U,V, fix the U–V matching to the identity and number M,P by their U,V neighborhood mates. The O–U partition on six indices is 001122. The A–V partition has the three physical orbits 001122,001212,010212; frame.py reconstructs them from all 90 assignments, allowing permutations/flips of the first pair partition and renaming the three A blocks. The four remaining single-to-single choices are a permutation of six (M–P), the two 2+2+2 assignments (M–A and P–O), and the missing matching of a K3,3 (O–A). Those are respectively 720,90,90,6 choices. No other core edges are assumed: their absence or presence is fixed by the cited diagram. At each stage a pair of chosen pieces, and finally their full union, may not violate the actual codegree ceiling |N(i)∩N(j)|≤2−A_ij.

charts.cpp computes the stabilizer of both pair partitions acting by the same relabeling on U,V,M,P and the induced permutations on O,A. It chooses lexicographic representatives successively for the four genuine choices, taking stabilizers at each step. Orbit–stabilizer also recovers the full raw counts; an automorphism of the 99-vertex graph is never assumed. The rows in the following table are disjoint shape domains:

| partition | stabilizer | passes every pair of choices (raw) | full-core codegrees pass (raw) | full-core representatives |
|---|---:|---:|---:|---:|
| 001122 | 48 | 4,170,211 | 565,097 | 12,453 |
| 001212 | 8 | 2,285,340 | 339,918 | 42,953 |
| 010212 | 6 | 1,773,264 | 272,326 | 46,114 |

On each of the 101,520 boards the squared projected norm gives an explicit *necessary* graph of compatible signatures. Concretely, P=(27I−9A+J)/63 is the true negative-eigenspace projector. Remove Q and the 15 zero-evaluation vectors from P (exact Schur complement in frame.py). On the old 18 single coordinates the resulting Gram is G/112 where G=L−16A_old; L is an exact integer matrix fixed by the partition. Thus for every splitting the old signature's minimum squared interpolation norm is at most 46. The residual Gram of two possible splittings must also be positive semidefinite. These conditions overestimate, not underestimate, the true compatible families.

scan.cpp uses a conservative rational lower matrix for interpolation. Let z=64. From a bounded integer proposal M approximating z·112G⁺, form
     
    H₀=(112 z(M+Mᵗ)−MᵗGM)/(112z²).

For actual compatible old evaluations, H₀ is below the projected interpolation quadratic by completing a square: take the proposed old-column lift M/z and subtract its squared error. This works in the singular case without assuming every proposed word lies in the image; ignoring an image constraint only retains extra candidates. Replace 8192H₀ by its entrywise floor and subtract 17 from each diagonal: in 18 dimensions this is Loewner-conservative by diagonal dominance of the entrywise error. LAPACK only proposes M or a bounded integer vector witnessing a strictly negative G quadratic. No floating sign, eigenvalue bound or approximate clique is accepted as a contradiction. Candidate evaluation and pair Schur inequalities use integers (enlarged products in 128-bit). With G entries bounded by the generated frame and M entries clipped at 32768, the 18-term products fit the indicated 64/128-bit types.

Up to sign there are initially exactly 10·20·20=4000 balanced-block words. Keep signatures z_i with lower norm a_i≤46. Join signatures i,j only when their raw signed product is σ=±2 and at least one k∈{σ,−6,6} satisfies

    (k−z_iᵗ H z_j)² ≤ (46−a_i)(46−a_j),

where H is rescaled back by 8192. An actual family of eleven makes a clique of eleven. The branch-and-bound is exhaustive: each color class is an independent set and the count of available color classes is an upper bound; when the search cannot disprove the clique, its entire board is emitted. No operating-time or branch budget is used in this proof. Every emitted board is retested by hard.py, which exactly diagonalizes G over the rationals, requires the signature to annihilate the kernel, computes exact interpolation and repeats the pair/clique test in integer arithmetic after clearing denominators. It never assumes an emitted id is impossible.

In the worker cold run only four boards required this final step. In partition 001122 their four-choice zero-based ids are (127,0,0,0),(304,84,47,3),(305,84,47,3); in 010212 the id is (466,37,52,5). In all four cases rank(G)=13; the remaining exact signature numbers are respectively 0,48,48,36, with no clique of eleven. There were no undecided representatives. A different numerical proposal is allowed to return more secondary boards; the verifier requires their exact closure. A separate, larger computation also retained all inconclusive budgets and found no eleven using genuine seven-exterior-site extensions on the same three domains; it is not a premise of the proof or required to reproduce it.

## 3. Contradiction and reproduction

The geometric result improves the large-box capacity to ten. The ordered-pair moment on actual boxes therefore obeys

    K ≤ [3·3·(3−1) + 10·(10−1)] g = 108g.

This contradicts the earlier exact price K>116g for g>0. It is legal to use the earlier sixteen-bound certificate on the very same graph: ten is stronger than sixteen. Hence the entire stated rank-38 three-absence face is empty.

No sample graph, previously generated charts, optimization software or network connection is needed for the geometric replay. Compile on a system with C++20, LAPACK and Python 3. The same standard source.zip and base.py used in the cited original-221 proof are inputs to the two all-column identities; ledger.py checks the archive SHA256, original Git blob SHA and decompressed atlas hashes.

    mkdir -p build
    c++ -O3 -std=c++20 charts.cpp -o build/charts
    c++ -O3 -std=c++20 scan.cpp -llapack -o build/scan
    OPENBLAS_NUM_THREADS=1 python3 -I run.py build
    python3 -I ledger.py source.zip base.py certificate-p.json
    python3 -I ledger.py source.zip base.py certificate-g.json

On systems without a development symlink, link with -l:liblapack.so.3 instead. For parallel replay append one shape name (001122, 001212, 010212) to the run.py build command on each of three jobs; all three must exit successfully. The 38 here is the assumed rank of the hypothetical graph in the original 221 ledger, not the 13 of the four small Gram matrices.

## Independent full cold replay

The independent root replay rebuilt both C++ executables and regenerated all three canonical shape domains in separate runs. All exited zero: 12,453 / 42,953 / 46,114 representatives, exactly 3 / 0 / 1 boards sent to the rational certificate, whose rank-13 kernel allowed 0 / 48 / 48 / 36 words; every exact clique search was negative. Both independent 221-coordinate ledgers also returned PASS, with 145 / 128 nonzero multipliers (83 / 79 positive inequalities). This reproduces the full contradiction K>116g and K≤108g, not a partial sample.
