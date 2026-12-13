# Type I: single eight-cell templates in the nonconstant positive chart

Keep the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. Assume **Type I**. The cells have physical sizes 16,8,8,8 or 12,12,8,8. For each size-eight cell we bound the necessary templates in K **up to translation for a fixed moment matrix in the actual coordinates**. There is no assertion that these can be combined or extended.

Write L(t)=c+t(T), U=T⊥, Sⱼ={t:L=j}, z=J⁻¹T and p for the positive indicator. Put e=1 if |pL|=16 and e=0 if |pL|=20. Each cell has one of the two pairs

    (rank M, wt(q)) = (4,24) or (2,32),

where M is its binary second moment on K and q=v/4 mod 2 denotes its marked ξ parity, called gᵢ in the partition theorem. The second option occurs only once when e=0 and never when e=1. A four-list is impossible: with zero sum it is a plane or consists of two doubles. In the first case even signing on the plane is affine so the parity has weight sixteen; in the second the moment vanishes. This removes the third size profile from the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md).

For an eight-list Y write D for its affine direction in K, d=dim D, H={t:|v(t)|=8} and h=|H|. Write m for the number of unordered coincident pairs weighted by the products of their ξ signs and ℓ(T) for the corresponding signed count of pairs of sum T. By the chart at most three coincidences occur in total. Parseval, the spectrum 0,±4,±8, and summation of v² over S₁ give

    wt(q)+4h = 32+8m,
    16(wt(q)−8)+64|H∩S₁| = 32(8+2m−2(−1)^c ℓ(T)).                    (1)

The second equality uses exactly eight ones of q on S₀, and counts all indices including repeats. In either rank, im M⊆D by translating into D, and 2(d+1)−8≤rank M by the augmented Gram bound using zero sum.

## 1. Restrictions on a simultaneous peak set

If H is nonempty the eight summands all agree at a peak, so the signing is affine on the projected list and H is an affine coset of D⊥. In particular h is a power of two. Also H⊆{p=1}, and H∩S₁ must lie in the Dᵢ part of the partition theorem (not the affine direction D).

For clarity, identify U/⟨z⟩ with the four-space im P by the restricted polar P of p. The latter four-space has its nondegenerate inverse pairing. The normal plane E of the Aᵢ part is nondegenerate, and the normal plane of Dᵢ is its orthogonal complement E⊥. A vector in ker M∩U belongs to the radical of the restricted M; its image under P therefore lies in E⊥. But for a direction in the Dᵢ flat the image lies in E. Thus **any line of H in S₁ must have direction z**. The derivative of p along z is constant on each half, equal to e on S₁ and 1−e on S₀. Indeed the S₁ restriction has rank four with radical ⟨z⟩ and flips along z precisely when balanced; the derivative differs by one on the opposite half since Jz=T.

Consequently H cannot contain an affine plane.

* A plane in S₁ would need two independent directions along z.
* A plane meeting both halves would have parallel lines, one in each. The first forces the direction z; one line then has p flipping.
* A plane in S₀ has directions in ker M∩U. If it contains the direction z then Mz=eT forces e=0, so p flips on that line. Otherwise its direction maps isomorphically onto E⊥, where the pairing is nondegenerate. Thus p cannot be constant on the plane.

In particular h≤2. This argument uses the same z for every list, not a separate choice of signs in each cell.

## 2. Rank four, weight 24

Here T belongs to A=im M, since restricting M to U lowers the rank from four to two. Indeed if T were outside the image, restricting the argument to U would keep the image (ker M would not lie in U), and projecting modulo T would not lower the rank either. In this case ker M⊂U and H, if nonempty, lies in a single half. Equation (1) becomes

    h=2+2m,           (−1)^c ℓ(T)=m−|H∩S₁|.                        (2)

**Injective.** We have h=2, d=5 and the signing is affine. The augmented dependency space has dimension two, contains ones, and has no word of weight two. The two complementary nonconstant dependencies have weight four and give two affine planes of complementary directions P₁,P₂ in A. Indeed their direction sum has dimension four and their relative offset is outside it, by dimension five. Their alternating basis products add to M, by taking the moments of the planes.

Write r for the unique nonzero element of D⊥. The line H lies in S₁ exactly when r=z: the forward implication follows from §1; in reverse, r=z gives e=0 and a line of direction z in S₀ is impossible. Because T∈A, the only possible T pairs lie within a plane. If T belongs to its direction there are two pairs with the same ξ product by affine signing. Otherwise there are none. Thus (2) gives

    T∈P₁∪P₂    if and only if    r=z.                              (3)

There can be at most one such eight-cell in the entire profile, by the ordinary magnitude eight at z and the ordinary energy bound. For e=1 it is impossible since Mz=T≠0.

For a fixed M the possible splittings are the ten unordered decompositions of A as nondegenerate orthogonal planes in the inverse form of M: the decomposition of the tensor into the two basis products is equivalent to a block diagonal alternating matrix in the combined basis. Choose a nonzero first vector (15 choices) and its symplectic partner (8 choices), divide by the six ordered bases of one plane and by two to forget the order. Four of the ten splittings have T in a plane, since there are eight partners of T and two in each such plane. For each splitting there are three possible nonzero relative offsets modulo A, each giving one list up to translation: changing the offset by A can be absorbed into the two plane base points since the directions sum to A. Thus for e=1, (3) leaves **6·3=18** possibilities. For e=0 the three offsets correspond bijectively to the three nonzero annihilators r in A⊥, including z; hence the bound is **6·2+4·1=16** before testing the actual parity and p.

**Repeated.** There cannot be two disjoint coincidences: removing them leaves four entries of zero sum and rank at most two. After removing one equal pair, the six remaining distinct points have zero sum and span a translate of A (at most four dimensions by the zero sum and at least four by rank). They have all fifteen nonzero differences in A exactly once, because a proper four-term dependency would leave a coincidence. A triple in Y corresponds to adding the removed pair at one of these six points. A single double contributes m=±1, a triple contributes m=3 or −1. By h≤2 and (2), **m=−1 and H is empty**. The removed equal pair can therefore be chosen with opposite signs. In particular (−1)^c ℓ(T)=−1.

For fixed M this gives at most **64** lists up to translation: one six-point model S with its double added at any a∈K. To see uniqueness of S up to translation, the matrix of any such six points has rank four, and the only augmented dependency is the full six-set. Any permutation is induced by a unique affine map since any five points form an affine basis. Its linear part preserves M. No nonzero translation preserves the set since that would repeat a difference, so the resulting 720 linear maps are distinct. They comprise the full symplectic group of this four-space: counting ordered symplectic bases gives 15·8·3·2=720. Any second six-set with this M is affinely equivalent by its dependency, and composing with a set automorphism cancels the linear part. In a basis with M=1∧2+4∧8 one model is S=(0,1,2,7,11,15).

## 3. Rank two, weight 32

Now N=im M has dimension two and T∉N because the restriction to U still has rank two. Indeed if T belonged to N that restriction would vanish. By (1), h=2m. In an injective list m=0. In a repeated list there must be two disjoint coincidences; otherwise the remaining six distinct points from deleting one double would have rank four (any five affinely independent as just seen). After deleting two pairs the remaining four are a plane of direction N by rank two. The two double positions are distinct and off the plane by the three-coincidence budget. Hence m is even. Since h≤2, in both cases

    h=m=0,           (−1)^c ℓ(T)=−2.

In particular T∈D. An injective list has d=4: the upper bound follows from rank, and a full three-flat has zero moment. A repeated list also has d=4, since in dimension three the two outside positions would differ by a nonzero plane direction and contribute four pairs in addition to two on the plane, contrary to the [five-pair bound](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md).

For fixed N and T there are seven possibilities for D: it contains the three-space B=N+⟨T⟩, and D/B is a line in K/B.

* In the injective case the list consists of four parallel pairs. In fact its augmented dependency space has dimension three with ones and six weight-four words; with ones in the first row each of the four two-bit column values occurs twice by the three vanishing character sums. Selecting any two such pairs gives a dependency, so they have the same displacement d₀. The moment is d₀∧x for x the sum of the four starts, so d₀∈N and x modulo d₀ is the unique nonzero class of N/⟨d₀⟩. In the three-space D/⟨d₀⟩ the starts form an affine basis. With their nonzero sum prescribed there is just one such basis up to translation: the number of unordered affine bases is 8·7·6·4/24=56, with the seven possible sums equinumerous by linear symmetry. The eight translations act freely since translation invariance of a four-set would give zero sum. Thus there are at most three lists per D, one for each d₀.
* In the repeated case translate the plane to N. One double has positive sign product and one negative. To get nonzero signed count at T outside N, the positive double must lie at a point of T+N. Indeed pairs between the doubles cancel, as do pairs using the negative double against any fixed plane point. Translate by a member of N to put the positive double at T. The other lies at any of the eight positions outside B in D.

Together these are at most **7·(3+8)=77** projected templates. The descriptions keep both occurrences of every double.

## 4. Local checks

Run python3 -BS controls.py and compare controls.log. The script fixes the rank-four matrix 1∧2+4∧8 with T=1 and uses z=2 or 16 in two different single-cell tests (e=1 or e=0). In each test the chosen p,q are quadratic, obey the claimed derivatives, and give the prescribed first and second flat indicators for this cell. The script constructs the ten splittings and the sixteen translates of the six-cap, and checks even marked masks up to overall flip on each model. For these particular controls all 18 nonzero-offset choices allowed by (3) in the e=1 test have a marking; in the e=0 test the additional p test gives six S₀ and three S₁ examples. All 64 repeated placements admit a masking at this single-cell level in both tests. A further e=0 check uses M=4∧8 with the same T=1,z=16 and gives all 77 rank-two templates with actual signs.

These control counts are not orbit counts of full charts. No test claims simultaneous markings at different cells. When using the templates jointly the matrix, T, z, signs and offsets must be transported in the same coordinates, and any omitted physical translations must be restored or proved immaterial to the test.
