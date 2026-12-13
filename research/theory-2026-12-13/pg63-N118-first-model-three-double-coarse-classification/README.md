# Exactly 312 coarse patterns for three doubled fibres in the first marked H46

Author: Zhang, Yongxian.

## Scope and conclusion

Use the first physical case of mxym/math b052263b7f33b83db87bca80964a305f476d2c11. Here the hypothetical 118-cap in PG(6,3) has all four-spaces of size at most 19, and the pencil through every size-19 four-space has widths 46,43,43,43. The section at infinity H is the 46-point model (0,21201328,55) or one of its eight transported presentations. Its two marked points in the kernel below are a=010120, b=122000. In canonical coordinates the 72 exterior vectors have sum a and sum of outer products zero. The three companions of each 18-cut in H with normal nonzero on a have widths at most 43.

Project the exterior vectors by the four rows of R:

    000001  000110  012122  101002

Assume exactly three doubled sites in V=F₃⁴. Up to a **single common translation and a common sign** of all sites, the pair (D,E) of three doubled sites and twelve empty sites is among the 312 pairs in terminal.txt. Exactly 312 pass the explicit coarse filters below. No sufficiency is asserted for a physical lift, let alone a cap. There is no change to the global upper bound.

All coordinates are in trit order as printed. The optional sign and translation are only used on the coarse necessary tests. A future lift check in these coordinates may use the cap constraint and the common width bound, which are invariant under the corresponding global affine change of exterior coordinates with H fixed as a point set. An assumption using an absolute phase or a specified vector sum must be transported separately: in particular negation changes the sign of a nonzero exterior sum. No independent translations or choice of different lifts for the same doubled site in different layers are permitted.

## Coarse tests used

The preceding result gives fibres of size at most two, noncollinearity of D, and the following tests. Write f=1_E−1_D. Its sum is nine and its first and second moments vanish modulo three. For each projective direction h, record the type w(h) equal to the number of actual points of H killed by hR. There are eight of type 19, thirty of type 16 and two of type 10. The triple

    g_h(r) = sum_{h(y)=r} f(y) / 3,    r=0,1,2,

consists of integers summing to three, by the indicator 1−(h(y)−r)² modulo three. If d_r of the doubles are in that layer then 3g_h(r)+d_r counts its missing sites. In particular every entry is at least −1, and a negative entry requires all three doubles in that layer. A type 19 triple must be (1,1,1). A type 16 zero entry requires d_r≥2: for a simple full layer the other 54 positions would have at least sixteen omissions, and for a full layer with one double and one omission the other 54 cannot have only eleven omissions. The latter threshold is the one used specifically for three doubles in the cited result. No extra type 10 criterion is imposed. These rules are invariant under translating and negating all sites: the residues are merely permuted separately for each fixed direction. The enumeration does not need the subsequent seven-direction theorem or an energy bound for pruning.

The helper common.py constructs H from the same Hill chart and deletion mask. verify.py computes all types directly from H and R. Starting from all 3-subsets of the 81 labelled points, exactly 84,240 have nonzero sum, i.e. are noncollinear. For each least remaining triangle the code constructs its full orbit, asserts that all 162 translates/signs are distinct and still unaccounted for, and removes these. Thus there are 520 representatives. No GL₄ equivalence has been used.

## Three inversions in one fixed physical chart

Write a representative as (0,u,v), and append the first two coordinate basis vectors that complete u,v to a basis, as e₁,e₂. The point at (x,z), x,z∈F₃², is

    x₀u + x₁v + z₀e₁ + z₁e₂.

In the central plane z=0 the doubles have indices 00,10,01. For representative 0 the actual four-trit word is (z₀,z₁,x₁,x₀); every other representative has its own computed map. The file chart-labels.txt records all 520 triangles and all 40 oriented physical four-trit normals with types. The first four normals have values t·z for t=01,10,11,12. Each of the next four blocks of nine has values j·x+t·z, where j runs over 12,10,01,11 and t runs lexicographically from 00 to 22. Normalization may be used to identify a type but must not permute a single row within a block; the actual forms used are those on the labels. The code checks that the 40 directions are all different.

1. For each of the 64 masks on the six other sites in the central plane put q=number missing there. Enumerate the four rows of the first block C satisfying the tests above. For each z the signed sum n_z in that coset is

       n_z = Σ_t g_{0,t}(t·z) − 3.

   Indeed the four forms collectively count a point in the same coset four times and every other point once before dividing by three. Require n₀=q−3 and the other eight counts to be in [0,9].

2. Fix a block j. Let p_{j,z}(r) be the signed mass in coset z with j·x=r. Then

       3 p_{j,z}(r) = Σ_{t∈F₃²} g_{j,t}(r+t·z) + n_z − 9.

   The nine normals count a point in another coset three times, and one in this coset nine or zero times. At z=0 this says that the three sums of the nine rows must be 12+3p_{j,0}(r)−q. All triples are ordered, and all row assignments satisfying the individual tests and these target sums are considered. The first two sums suffice as an index because the three sum to 27. On the other eight cosets the computed line sums must be integers between zero and three; in particular before adding n_z the three numerators must be congruent modulo three.

3. In each exterior coset z≠0 the support is an ordinary subset of nine sites. For a fixed block j, precompute which of the 512 subsets give each possible histogram. Intersect those sets of subsets across the four blocks, using the very same eight cosets and counts n_z throughout. At most one subset in a coset can survive, since

       3 f(x,z) = Σ_j p_{j,z}(j·x) − n_z.

   Here a point in the coset counts four times for itself and once for any different point. The order of the four blocks can be sorted by candidate count without any identification. The final rows in terminal.txt give physical site sets, not just histogram signatures.

## Reproduction and controls

In this directory, with Python 3.10+ and g++ supporting C++17:

    sha256sum -c SHA256SUMS
    python3 -B verify.py > replay.txt
    cmp replay.txt terminal.txt
    python3 -B direct.py > cross.txt
    cmp cross.txt direct.txt

The ordinary run regenerates the physical chart labels, checks them against chart-labels.txt and compiles enumerate.cpp in a temporary directory. Each END row gives the representative index, the number of C/central-mask cases, then five node counts at depths 0 through 4 of the subset intersections (only after every block has at least one individually allowed choice), and the number of surviving patterns, followed by the physical D. E rows immediately before an END with the same index are its physical missing lists. The sums are 299,320 C/mask cases and 7,270 / 7,326 / 10,468 / 11,330 / 312 nodes. The distribution of 0,1,2,4 survivors is 336,120,32,32 representatives respectively.

For each of the 312 pairs the Python driver independently checks all moments, all 40 triples and types, the squared-triple sum 162 and the occurrence bounds of at least seven two-double type 16 directions and at least two per edge. These are checks of reconstructed output, not pruning assumptions. The secondary direct.py bypasses the C++ subset-join algorithm for entire representatives 0 and 16, directly inverting the four sums at every site. It regenerates zero for 0 and exactly one positive coarse control for 16:

    D 0000 0001 1011
    E 0002 0121 0202 0210 0221 1000 1010 1012 1111 2001 2020 2101

For every reconstructed pair it then checks all three inversion identities against the point lists, including the central signed coset: 2,808 cosets, 11,232 three-entry histograms and 25,272 site values in all. The positive example is a coarse pattern only.
