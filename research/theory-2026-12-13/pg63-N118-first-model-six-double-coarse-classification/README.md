# Six doubled sites in the first marked model: a coarse list and a physical orientation rule

Author: Zhang, Yongxian.

Assume precisely the setting of mxym/math 354151f and 035e99a: a hypothetical 118-cap in PG(6,3), every four-space of size at most 19, the 46-point section H at infinity in case (0,21201328,55) or one of its verified transports, and R with rows 000001, 000110, 012122, 101002. Write the remaining points as (x,1). Assume the first and second moments of Rx vanish over F₃, and each of the eight 19-cuts of H has its three companion hyperplanes of size 43.

Let D consist of six doubled sites in Y=F₃⁴ and E of the fifteen missing sites. There are no larger fibres by the previous argument: the two independent points a=010120 and b=122000 of H spanning ker R forbid differences parallel to either one; three lifts would be the graph of a permutation of F₃, hence collinear.

## The projected test

For f=1_E−1_D, set g_h(r)=Σ_{h·y=r} f(y)/3. These integers sum to three in every direction by the moment argument of 354151f, since indicators are quadratic modulo three. All entries lie in [−2,5]. If d counts D in a layer, the layer has d+3g omissions and 27−3g exterior points. The 40 directions have types according to how many points of H the normal hR annihilates:

* Eight type 19 directions are fixed at (1,1,1).
* The two type 10 directions have every integral triple with valid counts: between zero and fifteen omissions in each layer and at most 27 omissions plus doubles in that layer.
* The thirty type 16 directions additionally require d+3g ≥ 3 whenever g=0 or −1. These are 27- or 30-point layers, hence at most 24 occupied sites by 92a692d. In particular a zero requires at least three doubles and −1 requires all six. Two zero entries are permitted. A possible −2 entry has 33 points, outside the preceding 27–32 theorem; no analogous omission bound is imposed there.

The forty rows have Σ g²=(27·21+13·9²)/9=180 by point and pair counts, so their row energies (Σ_r g(r)²−3)/2 sum to 30. Discarding a partial choice on energy grounds uses only nonnegativity and a sum of the independent maximum energies of unused rows.

## Two distinct groups

The coarse conditions use only the actual labels of the three types. The group G used at this stage comprises 64 linear maps on Y preserving all types. Its matrices are determined by sending the four standard coordinate covectors, all type 19, to ordered, signed, independent type 19 covectors. The generator in labels.py examines all these choices, checks every width, every resulting permutation and closure. For y↦My the induced pullback of h is Mᵀh. Changing the sign representative of h only permutes the three residues, so the tests are invariant. Common translation in Y also permutes residues. The group of 5,184 affine maps is used for the coarse test only.

Translate a member of D to zero. The possible sorted tuples with zero first number C(80,5)=24,040,016. For each tuple D not yet marked in lexicographic traversal, mark all sorted images M(D−v) for M in G and v in D. This is the entire portion of its orbit containing zero. For nonzero entries y₁<⋯<y₅ the bit index Σ_i C(yᵢ−1,i) is the usual combinatorial numbering of five-subsets (group by largest element and recurse). All marks are counted and the entire bit set must fill. There are 66,848 orbits; group.py independently obtains this count by summing [t⁶]∏(1+t^k) over affine elements, with a factor for each cycle of length k, and dividing by 5,184.

One D per orbit suffices for generating the representative list **only because every E for that D is sought**. The list need not be irredundant for pairs. To pass from this list to physical testing it is sufficient to take all 64 images of each pair, as arbitrary common translations lift to affine translations with H fixed projectively. One may alternatively take the explicit sixteen images in liftmaps.log. Indeed four of the 64 maps form a subgroup U with explicit invertible six-dimensional lifts P such that RP=MR and PH=H projectively. For every M there is a displayed representative A with M=uA, u in U. No other map is used as a physical symmetry. The script starts with a linear section having the first two coordinates zero, tries signed permutations of a,b on ker R, recovers the kernel shear using four independent labels with unique points of H, then checks the six-dimensional matrices on all 729 vectors and all points of H. This argument for lifting concerns only exact occupancies, collinearity and forbidden directions; extra signed conditions would have to be transported separately.

## Generation details

Use exactly the nine-coset identities of 354151f, repeated here for clarity. In the new coordinates

    x=(y₄,y₃),  z=(1012·y,1222·y),

the four rows c·z for c=10,01,11,12 form block zero. Each of the other four blocks has the nine normals j·x+t·z with fixed j=10,01,11,12 in turn and t ranging over F₃². In formulas involving residues, row orientations are retained. Let n_z be the signed mass in coset z; let p_{j,z}(r) be the signed mass in the line j·x=r there. Then

    n_z = Σ_c g_c(c·z) − 3,
    3p_{j,z}(r) = Σ_t g_{j,t}(r+t·z) − 9 + n_z,
    3f(x,z) = Σ_j p_{j,z}(j·x) − n_z.

For the first identity a site in this coset is counted four times and any other once, before dividing by three. For the second, a site in the same coset contributes nine or zero times, and one in any other coset three times. For the third, a site in the coset contributes four times at itself and once at every other site in that coset.

Enumerate each block independently. For a noncentral block write G_z(r)=Σ_t g_{j,t}(r+t·z)−9. Each g is affine modulo three as a function of the residue, because its three entries sum to three. Thus G_z(r) is affine modulo three in z and r. Its slope in r must vanish, and −G_z(0) must match n_z modulo three at z=00,01,10. This suffices for integrality at all nine cosets since n_z is affine modulo three, but not for feasibility.

Let d_{z,r} be the number of doubles on the specified three-site line. Its number of omissions is (u_r+n_z)/3 where u_r=G_z(r)+3d_{z,r}. Intersect the bounds

    −u_r ≤ n_z ≤ 9−3d_{z,r}−u_r

with [−6,9] for all three residues. The code in six.cpp packs nine such intervals in six-bit fields, adding six to each value. To test each comparison, 32 plus one encoded value minus the other always lies in [17,47], so there is no cross-field carry or borrow and the top bit records a weak inequality. For an accepted interval, the three omission counts have base-four code (16u₀+4u₁+u₂+21n_z)/3. The AUDIT build rechecks these comparisons and codes with ordinary arithmetic. The signed-byte accumulators store sums of at most seven nonconstant terms each between −3 and 4, since two rows in each block are fixed.

At coset z the required size k of its omission set is n_z+|D_z|. Rank the nine-site masks of this size in increasing order (at most 126). The initial domain consists of precisely those masks disjoint from D_z. Each noncentral block contributes the masks with the required line counts, which automatically have this same size k. Intersect the four restrictions on the same mask in every coset. Nonempty intersections are singletons by the last identity. Recover E and recheck all rows. The branch traversal orders the blocks by the number of candidate patterns; the permutation of cosets only changes where an empty intersection is first detected.

## Results and replay

The 66,848 D representatives give **16,220 retained pairs on 5,087 distinct D sets**. This is only a list of necessary projected patterns, not an existence or nonexistence claim for a 118-cap. Every retained pair has at least one 27-point type 16 layer with exactly three doubles and three omissions, as verified directly in checked.log. This remains true on applying G and translation since it is a type and occupancy statement. Layers with 33 points are present in the retained list.

Every E line in full.log contains six D indices, a slash and fifteen E indices, using the lexicographic order of four trits (0–80, most significant first). The COMPLETE fields are the normalized D tuples marked, G-and-translation orbits, representatives searched, table inputs after the slope test, initial block-zero choices passing mass and energy tests, noncentral pattern visits, block-zero choices having all four noncentral candidate lists nonempty, final intersection leaves and retained pairs. The original full search used argv 1 150 (stride and CPU time guard in seconds); the replay allows a longer guard. Partial runs are never accepted.

Use Python 3.10+ and g++ supporting C++17 and unsigned 128-bit integers:

    sha256sum -c SHA256SUMS
    python3 -B verify.py > check && cmp check checked.log
    python3 -B verify.py --full

The short check reconstructs the ordinary and physically lifted group actions, independently counts D orbits, and rechecks every retained pair, including moments and the direct inversion Σ_h g_h(h·y)=39+9f(y) (the site itself is counted 40 times, each other site 13 times). The --full command also regenerates the native list and the two controls. With --controls it skips only the native full search. The control is a fixed stride of 307 among D representatives, or 218 D sets. The uncompressed 512-bit sample.cpp uses ordinary entrywise arithmetic, whereas six.cpp with AUDIT uses the optimized method plus direct assertions. They agree on retained pairs in order and on all per-case counts other than visits, which can differ because the compressed method drops empty intervals before searching block zero.

## Stabilizers and orientation multiplicity

For a retained D every affine element stabilizing it must send some v in D to zero. Consequently the entire stabilizer is given by (v,t) with v in D, t the zero-based index of a matrix M in labels.py, and M(D−v)=D. Its order is 384 divided by the number of marked anchored images in its orbit: all 6·64 parametrizations sending some site to zero fall into equal fibres of this order under composition. The same recipe recovers the stabilizer of any unretained D too.

    python3 -B stabilizers.py > st && cmp st stabilizers.log

Each STAB line lists all such v:t, and the script tests the image M(E−v) of every retained E under every listed map against the same per-D list. It finds 6,554 such maps counted across the 5,087 retained D sets; the E-ORBITS counts sum to 13,546. This is extra verification rather than further pruning. In particular the unshortened physical expansion would use 16,220×16=259,520 records, not necessarily distinct.
