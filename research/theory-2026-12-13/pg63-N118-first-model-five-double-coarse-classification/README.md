# Five doubled sites: 72 necessary coarse patterns

Author: Zhang, Yongxian.

## Setting

Use case (0,21201328,55) and the transported presentations of mxym/math 92a692d. The hypothetical 118-cap has every four-space of size at most 19. The 46-point section H is at infinity and the 72 other points are (x,1). The linear projection R has rows 000001,000110,012122,101002. Assume that the first and second moments of the projected exterior multiset vanish over F₃, and that the eight 19-cuts of H each have three companions of width 43. These are the hypotheses of the four-double exclusion, not hypotheses asserted for every 118-cap.

Assume exactly five doubled sites D in V=F₃⁴, and let E be the fourteen missing sites. **Up to a simultaneous translation and simultaneous sign, there are only 72 pairs (D,E) passing the necessary tests specified here.** They have 26 different D sets. The file full.log records all pairs, as lines E followed by the five D indices, a slash, and the fourteen E indices. Each index 0 through 80 is a four-trit word in ordinary base-three order, most significant trit first, padded on the left with zeros. This is not a claim that these pairs lift to caps.

## Histograms

The fibres have at most two points, as in the preceding case. Write f=1_E−1_D, of mass nine. Its first and second moments vanish modulo three. The numbers

    g_h(r) = (1/3) Σ_{h(y)=r} f(y),  r=0,1,2,

are integers by the indicator 1−(h(y)−r)² modulo three. They sum to three for each direction. Each type 19 row is 111. A type 16 entry cannot be negative: it would be −1 since there are only five doubles, giving 30 points on at least 25 projected sites, contrary to the 27–32 point conclusion of 92a692d. A zero entry similarly gives 27 points, so needs at least three doubles. Two zeros would require six doubles. Thus a type 16 row is 111 or, if a layer of that direction holds at least three doubles, it may instead have zero in that unique position and the remaining entries 1,2 in either order. Both orders are kept.

For type 10 use all integer triples of sum three such that 3g_h(r)+d_h(r)≥0, where d counts doubles. Each entry is at least −1 and at most one is negative. For e(g)=(Σ_r g(r)²−3)/2 the six possible sorted triples 111,012,003,(−1,2,2),(−1,1,3),(−1,0,4) have energies 0,1,3,3,4,7 respectively. Without a layer of three doubles the energy is at most three. The two type 10 rows cannot both have energy seven: each would give a layer with at least twelve omissions, hence at least ten omissions in the intersection, which has only nine sites.

As before, summing over the forty projective normals gives

    Σ g_h(r)² = (27 · 19 + 13 · 9²)/9 = 174,   Σ_h e(g_h)=27,

since the squared sum of f is 19 and a pair of different sites is counted together thirteen times. The two type 10 rows contribute at most 11, 10 or 6 in total according as two, one or neither has a layer with at least three doubles. In particular at least sixteen type 16 directions must be unbalanced.

## Actual orientations

Translating D by t adds 5t to its sum. The translation by the sum itself is the unique centring translation. These operations preserve the histogram rules by residue permutations; the moment assumptions also transport since f has mass zero modulo three and vanishing first moment. There are binom(81,5)/81=316,316 centred sets D. Enumerate their first four indices in increasing order and compute the unique last point that gives zero sum, requiring that index to exceed the fourth. Keep D lexicographically no larger than −D. Exactly 780 sets are invariant under sign (zero and two opposite pairs), so this gives 158,548 D representatives. No general linear isomorphism is used. If D is sign-stable both signs of E would be kept by the native search; the direct checks find no such survivor.

The actual chart is the single invertible linear map

    x=(y₃,y₂),   z=(1012·y,1222·y)  in F₃² × F₃²

with coordinates of y numbered from zero. The first two z normals are the actual two type 10 directions. The first block consists of all four z normals c·z, c=10,01,11,12, oriented exactly as written, corresponding to 1012,1222,2201,0120 in V. There are four further blocks j=10,01,11,12 of nine normals j·x+t·z with t in lexicographic order. labels.py derives them literally and recomputes the widths from H. Each nine-normal block contains two type 19 normals; hence it has at most seven variable type 16 rows, each with three options. The auxiliary labels.txt records the unreversed physical orientations. Normalization is used only to check projective coverage, not to change any residue order.

## Exact inversion with the same nine cosets in all blocks

For a fixed D, write D_z for the set of x such that (x,z) is doubled. Let n_z be the signed sum of f in coset z. Enumerate all options in the first four rows. They give

    n_z = Σ_c g_c(c·z) − 3.

Indeed a point in the same coset is counted four times before division by three and a different coset once. The required number of omissions here is n_z+|D_z|, between zero and 9−|D_z|.

For one of the four remaining blocks j, enumerate the full product of allowed rows. If p_{j,z}(r) is the signed sum in the line j·x=r of coset z, then

    3 p_{j,z}(r) = Σ_t g_{j,t}(r+t·z) − 9 + n_z.

A point in another coset is counted three times before division by three; one in the same coset nine or zero times. In the native code the sum minus nine is tabulated as a signed integer. Its values at z=00,01,10 and r=0, negated modulo three, are necessary keys for matching n. They need not be sufficient, since all cosets and residues are tested again. A further shortcut rejects a block when Σ_t (g_{j,t}(1)−g_{j,t}(0)) is nonzero modulo three: for z=00 the numerators at r=0 and 1 then cannot both be divisible by three.

The true missing count in such a line is p_{j,z}(r) plus the number of doubles on it. Require this to be an integer between zero and three. For each z start with all 512 possible subsets of the nine sites disjoint from D_z, and intersect with the subsets having each required three-line histogram. A nonempty intersection after all four blocks is a singleton, since

    3 f(x,z) = Σ_j p_{j,z}(j·x) − n_z.

Here the point itself counts four times and any other point in the coset counts once. The order of the four block intersections can be changed without identifying any cases. Energy pruning uses only nonnegativity and the fact that each still eligible type 16 direction can contribute at most one. The variable mx in full.cpp counts those directions outside the first block. Every emitted E is reconstructed in original physical coordinates and retested on all forty normals.

## Results and replay

With Python 3.10+ and g++ supporting C++17, from the unpacked directory:

    sha256sum -c SHA256SUMS
    python3 -B verify.py --full
    python3 -B physical.py > check.out && cmp check.out physical.log

The full run compiles the native program in a temporary directory and compares every output line. An aggregate CPU guard on the native enumeration exits with an error rather than accepting any partial run. The small Python run does not repeat the whole multi-block join. It independently generates the 316,316 centred sets from complementary triples and pairs, checks the sign count, and independently verifies every retained pair including all physical moments, direction histograms and full-space inversion. For this latter check the formula is Σ_h g_h(h·y)=39+9f(y), since the site y itself counts forty times and any other one thirteen.

The COMPLETE fields in full.log are centred sets, sign representatives, symmetric centred sets, initial energy survivors, first-block choices passing mass and energy bounds, nine-normal pattern visits, first-block choices with all four individual candidate lists nonempty, full intersection leaves, and retained pairs. The values are

    316316 158548 780 120573 667392 4255612 69720 72 72.

Of the surviving D sets, sixteen have two and ten have four E lists. All 72 pairs are distinct modulo the stated transformations. In each, D contains its own centroid (now zero), has affine rank three and is not sign-stable. There are exactly 24 unbalanced type 16 rows, and in every one its zero entry is a layer of 27 points with exactly three doubles and three omissions. The type 10 rows, up to order of entries, are 003 and 111.
