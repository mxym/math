# The rank-eighteen endpoint on 22 labels: only a single nonconcurrent matched octad can remain

Zhang, Yongxian

**Theorem.** At station rank 38 choose any 22 original-native Hoffman 22-sets. If their centered real rank is at most 18, then their binary kernel has dimension four and consists, apart from zero, of a **single** nonconcurrent matched octad and fourteen words of weight twelve. The eight octad positions have distinct generator columns. The other fourteen positions form seven pairs of equal generator columns. This is a necessary condition, not a claim of rank at least nineteen.

## Initial alternatives

The [real-rank ladder](../2026-12-31-native-global-small-span/) gives real rank at least 18, while the [six-word projection bound](../2026-12-31-native-six-excludes-eight/) forbids any six on this selection. Nonzero binary dependency weights are eight or at least twelve, with [at most two octads in total](../2026-12-31-native-at-most-two-bip-octads/). The integer centered columns 9χ−2 reduce to the indicators. Hence the kernel dimension is at least four. Any five-dimensional subcode would have total weight at least 31·12−8=364, greater than 16·22. The dimension is four, and 15·12>8·22 forces an octad. The binary rank equals the real rank, so [every binary relation lifts to an integer relation](../2026-12-31-native-span-25-twenty/) of the centered columns.

For a nonzero generator column a in four binary coordinates the multiplicity is given by
~~~
 8 n_a = − Σ_{s≠0} weight(s) (−1)^(a·s).
~~~
Here s is a message giving a kernel word. This is the character identity used in the [23-label theorem](../2026-12-31-native-disjoint-exhaust-16/).

With just one octad v, total weight is at least 176 and hence exactly 176. All other nonzero weights are twelve. The displayed formula gives n_a=1 for a·v=1 and 2 for all other nonzero a. The bipartite case is impossible: any two same-hand labels have identical singleton incidences outside them by the one-hand rule. In the scaled centered Gram H=18I+4J−9A (A the singleton graph) their coordinate difference is an eigenvector for 18. Every real relation has equal coordinates there, and the integer lifting property would force equal binary generator columns on these two positions in the octad. A concurrent matched word cannot have any exterior label. Thus this one-octad possibility has the stated type.

Suppose instead there are two octads. By [no mixture](../2026-12-31-native-octads-no-mixture/) and [bipartite disjointness](../2026-12-31-native-bip-octads-disjoint/) they are either disjoint or a matched pair. A disjoint matched pair [permits only sixteen labels](../2026-12-31-native-disjoint-exhaust-16/). For a disjoint bipartite pair use the same sixteen-label projection calculation in that proof. The two opposed classes have at most one label each. Residuals in the two aligned classes are in dimension at most two and after unit normalization have within-class products 0 or −1/2, cross products −1/10 or 2/5. If one class contains two, these span the plane, and their two-vector Gram has least eigenvalue at least 1/2. A unit vector in the other class would have squared projection at most 2·2·(2/5)²=16/25 on the whole plane. Hence one aligned class has to be empty if the other has at least two. Each has at most three by the circle argument. The total is at most 16+2+3=21, not 22.

## The two-word column pattern

By the [matched-pair classification](../2026-12-31-matched-octads-joint-population/) we now have fourteen named labels in a fixed joint population, and two weight-eight messages v,w whose sum has weight twelve. Use those two messages as the first two basis vectors. At all other nonzero messages s write δ_s for the excess above twelve. Their total is at most four. For every nonzero a perpendicular to v,w,
~~~
 8 n_a = 20 − Σ_s δ_s (−1)^(a·s)
~~~
is sixteen or twenty-four. Thus the excess has total four and is supported in a single coset of the plane spanned by v,w. This cannot be the plane itself. Put the coset at indices 4,5,6,7 with v=1,w=2. Of the 35 weak compositions of four, character inversion permits just four, each concentrated on one message. Name this weight-sixteen message t and take u completing the basis. There are no zero columns.

View a generator column in the order (v,w,t,u). Its multiplicity at each nonzero a is
~~~
 [12 + 4(−1)^(a·v) + 4(−1)^(a·w) − 4(−1)^(a·t)] / 8.
~~~
In the order fixed in the matched-pair theorem, the core pairs are (0,1),(2,5),(3,6),(4,7),(8,11),(9,12),(10,13). Their coordinate sums have equal XOR on generator columns by the [seven-pair identity](../2026-12-31-native-span-25-twenty/): the images of two pair sums under H differ by eighteen times their difference. The two shared positions have columns (1,1,1,0),(1,1,1,1), so the common XOR is (0,0,0,1). Therefore t takes five entire pairs (the shared pair and two per private sextet) and u takes one member of each pair. The eight exterior columns have (t,u) equal to (0,1),(1,0),(1,1) with multiplicities 2,3,3. Numbering the three groups consecutively from zero, the exterior parts of t,u have masks T=252 and U=227.

## Enumerating the exterior singleton graph

Write the singleton adjacency in blocks as [N X; Xᵀ E], where N is the fixed fourteen-label block. Each column of X is one of the twelve exterior signatures. A binary dependency is annihilated by the whole singleton adjacency modulo two, since the diagonal and the size-eight intersections are even. If δ is the core transversal of u, this gives
~~~
 XT = 1,        XU = Nδ,        ET = 1,        EU = Xᵀδ        (mod 2).
~~~
Indeed each core or exterior row has exactly one singleton contact with each of the five full pairs taken by t. The checker considers all 128 transversals and verifies that Xᵀδ depends only on Nδ for the given X. The exact assignment of the five full pairs is not fixed. Sort signatures within the three groups, permitting repeats. There are 20,784 eligible lists; the 24 valid core renamings and the exchange of the two size-three groups (replace u by u+t) leave 486 representatives. No unknown graph symmetry is assumed.

Choose all 15 bits of E on vertices other than 0 and 2. At each other vertex the two parities determine the bits to 0 and 2 uniquely. The bit 0–2 is then determined from row zero, and both remaining rows are tested. There are 15,925,248 matrices.

## Exact Gram and station tests

Project the eight exterior centered vectors off the real span of the fourteen (dimension twelve). Let S be 11/3 times their residual Gram. The projected-away product for signatures i,j is computed exactly as h_iᵀc_j, with h_i=4·1−9X_i and H_core c_j=h_j. Thus S has diagonal 52, and its off-diagonal is (44−11h_iᵀc_j)/3−33E_ij. The verifier checks integrality. The matrix must be positive semidefinite of rank six. Since t,u have integral lifts to genuine relations, the kernel of S contains integer vectors reducing to T,U. The diagonal is even, so TᵀST and UᵀSU are multiples of eight and TᵀSU is a multiple of four: subtract the integral lifts and use that both differences are even.

These congruences leave 279,936 arrays. Rank at most six modulo 251 leaves 10,340. Integer Schur elimination rejects 8,644 indefinite matrices, sixteen of rank four and 450 of rank five; 1,230 remain. On each full 22-label H compute four independent integral null vectors. Whenever their reductions are dependent, replace a participating vector by half a dependent sum. This remains integral and preserves the rational span; the index in the saturated lattice drops by two. The four independent reductions now give the entire binary kernel. In 1,180 cases its nonzero words below weight twelve are not precisely the two required words.

On each remaining case restore all 68 positive-population marks of the first fourteen labels and try all 256 exterior masks. At each station b the product (9b−2·1)ᵀy must vanish for every integral null vector y. In 44 cases some required core mark has no continuation. In the last six, require the original 68 populations, and for each new label its size 22 and all its intersections with earlier labels. The signed equality combinations in prices.json are nonnegative at every candidate station but have right sides −10,−9,−8,−47,−6,−7. No case remains.

**Replay:** run `python3 -IB replay.py` with a C++17 compiler and Python 3.10+ standard library. In a partial checkout pass the joint-population directory as its sole argument. The script checks the upstream sources by SHA-256, compiles filter.cpp in a temporary directory and performs all post-filter arithmetic with integers and exact rationals. No LP solver or external data are needed.
