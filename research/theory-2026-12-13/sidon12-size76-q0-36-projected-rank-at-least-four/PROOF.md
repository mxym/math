# Excluding the last case: no pair of the large cell sums to T

## 1. Case and notation

See [the combined implication](IMPLICATION.md) for the complete hypothesis chain and final rank statement. The current calculation assumes a 76-point Sidon set in binary twelve-space with affine hyperplane width at most 45, nonzero point sum g, ambient polar rank ten with q zero on its radical, a 36+40 split and projected rank **two on the 36-side**. Fix a positive line of frequencies on this side. We retain the notation of the [one-pair argument](https://github.com/mxym/math/blob/e7526f6e08bf694ebd73797b1cabb28a987e7e4f/research/theory-2026-12-13/sidon12-size76-q0-36-no-single-large-pair/PROOF.md) and restate the tests here.

The projected 36-set in a binary ten-space X splits, modulo the joint kernel E of the line, into four cells of sizes 18,6,6,6 with label bits 0,1,2,3. Their common sum T is outside W, the two-dimensional image of the 36-set's binary second-moment matrix. W is contained in E. The 36-set projects injectively by W. It contains exactly nine X-planes (four distinct points of sum zero). Each nonzero direction in X is used by at most two unordered pairs. On any nonprincipal frequency of E its four extended spectra on the 36-set have magnitudes 4 or 12 if it kills W, and 0 or 8 otherwise; these are the two-bit Walsh transform of the four cell spectra in a common splitting.

Suppose the 18-cell P has **no T-pair**, an unordered pair whose sum is T. Identify E with D⊕⟨T⟩, D a seven-space, T represented by 128. Then P gives an ordinary 18-set in D of binary sum zero. No small cell can contain two T-pairs: after deleting two, the remaining two points would sum to T, giving three T-pairs in the same direction. At most two of the three small cells can contain a T-pair, since the same direction is used. Write k for their number. The three branches k=0,1,2 are exhaustive.

## 2. Fixed coarse input, lift bits and real W

On D the projected P has nonprincipal Walsh magnitudes 2,6,10, by the even evaluation weights and the cell magnitude bound twelve. This is precisely the coarse input in [the earlier ordinary catalogue](https://github.com/mxym/math/blob/3f51015040e3ce3f781c48bff88d872edd0f7be2/research/theory-2026-12-13/sidon12-size76-q0-36-nonzero-common-y-sum/PROOF.md), §2 **only**, before using any assumption on W. We reuse its 2,737 representatives, 169,016 explicit affine maps and independent checker. The latter builds all splits in order and checks the actual maps, not orbit fingerprints. The bound implies affine spanning. The old subsequent filters assuming T∈W are not used. The SHA-256 identities of the reused inputs are

    reps.dat  19006ecc1feff5029a8ed60ddd2d51c438bee7942c095458c69dd589d4ebbb3b
    maps.bin  f6bdbf5ed1d947d24fc18da7bca96cf04589f4829dcb978c28eda71d0da447a3

An affine change on D lifts to E with the T-coordinate left unchanged. Greedy elimination of the 18 augmented vectors (1,x) in ascending x order selects eight independent ones. Add an affine function of x to the lift coordinate to set those eight bits to zero, which is possible by independence. This common affine change fixes the direction T and linearly transports W; all possible real W are tested after it. Label bits are unchanged. The remaining ten lift bits have odd weight for P to sum to T. This leaves 512 masks per representative **before** frequency restrictions.

A T-even nonprincipal frequency z of magnitude ten on P must kill the projected W in D, since otherwise all four extended magnitudes are at most eight. That projected space has dimension two because T∉W. Discard a representative if the common annihilator of these frequencies has fewer than three nonzero elements. For each remaining lift of P require every odd magnitude at most twelve. Count its internal planes by summing the binomial coefficient of every unordered direction multiplicity choose two and dividing by three, one contribution per pairing. Require at most nine internal planes and all multiplicities at most two.

For every nonzero w in the even common annihilator try **both** w and w+T. Disallow directions of P, and require every actual odd frequency of P of magnitude twelve to vanish on the chosen vector. Take all pairs u,v for which u,v,u+v are permitted and the low seven bits of this ordered triple increase strictly. This enumerates all marked W without selecting a preferred section of the T-quotient. The same eight-bit coordinates are used in all subsequent dot products, Gram tests and pair tests.

The entries in `frames.log` are

    2737   2537   1298944   1253278   261691   64329   16650   513090

for representatives, those through even common annihilation, masks, those through odd magnitude, through internal planes, through direction multiplicity, lifts having some W, and finally lifted marked frames. The 513,090 rows in `frames.dat` give zero-based representative index, mask, internal plane count, u,v and the eighteen actual points. The independent `check_frames.py` verifies them all **in order** by explicitly spanning augmented sets and regenerating the possible marks.

## 3. Common spectral tests

This stage differs from the case T in W. Test the actual marked W at **each** frequency. For a T-odd frequency θ=z+128 the cell evaluations have odd weight since each cell sums to T. Their four spectral values v₀,v₁,v₂,v₃ are therefore divisible by four. The three small magnitudes are zero or four. Let b_i=v_i/4 modulo two; for the large cell this is one at magnitudes four **and twelve**. Because the sum of the four cell spectra is an extension value,

    b₁ + b₂ + b₃ = b₀ + 1_{θ annihilates W}                     (mod 2).

The signs from possible cell translations do not matter here. When |v₀|=12 all three small values vanish by the two-bit Parseval bound ∑v_i²≤144. When |v₀|=8 and θ does not annihilate W the bound is ∑v_i²≤64, again forcing all three small values to vanish. At |v₀|=8 **on** the annihilator we do not apply this avoidance test.

For a projected small direction space U (dimension four or three) in D the T-even frequencies in its annihilator give small magnitude six. For such a nonprincipal frequency:

* outside the W annihilator the large magnitude must be two, since two cells of magnitude at least six already exceed the square budget 64;
* on the W annihilator the large magnitude can be two or six, but not ten. A ten and a six, with the other two magnitudes at least two by even evaluation weight, already use 144. Equality would force all four extension magnitudes to be twelve, whose signed averages are multiples of six, not ten.

These are exactly the `valid` tests for U, exempting zero. All these restrictions are necessary but not claimed sufficient.

### 3a. No small T-pair: recovering the fifteen directions in the same coordinates

On the odd slice the support of a cell without a T-pair is a 48-site pullback of a six-cap. Indeed after translating the cell to include zero its other projected points can be written as a basis of U followed by the sum of that basis. Write the four corresponding evaluation bits as x_j. The fifth bit is 1+∑x_j because the upper six-point sum is T. Thus b_i is one exactly for weights 0,1,4 among the x_j, an affine six-cap in the four-dimensional frequency quotient. In the ambient odd coordinates the four bits are the dot products of z with that chosen basis, plus fixed lift bits.

Enumerate all 11,811 four-spaces of D by reduced row echelon bases and all 448 six-subsets of the four-bit quotient summing to zero. This covers the required caps in any chosen basis. Each U has sixteen coefficient vectors j and a frequency map `lab[z]` of dot products with its basis. The odd avoidance test filters the 448 supports using the images of the forbidden sites under this map. For each cap indicator b on the quotient the square of the small signed spectrum gives

    16b(y)=6+2∑_{j≠0} (−1)^(δ_j + j·y).

Here δ_j is the T bit in the unique direction above the nonzero vector with coefficient j; every nonzero projected direction occurs once. Fourier inversion gives the unnormalized transform of b at j≠0 as 2(−1)^δ_j. Thus each support supplies all fifteen true directions. Two records cannot have identical 48-site support with different U because the period space of such a support is precisely the annihilator of U (a six-cap cannot consist of three pairs of a common direction).

Any direction in W is forbidden. A direction already used by two pairs of P is also forbidden. Each direction shared with a P-pair gives a plane of type 2+2; keep the single small block only if these planes plus P's own planes fit the bound nine.

For these cells the fifteen directions determine the six points up to translation in E. Label each direction by its edge of a complete six-vertex graph. Two edges meet if and only if the sum of their labels belongs to the list: this is immediate in one direction, while any exception in the other would give a nonempty even dependency among at most six affinely independent points. Given two adjacent edges, the edges adjacent to both are the three remaining star edges and the third edge of the triangle. Discard that triangle edge, namely the sum of the initial two. The five star directions together with zero are precisely the translated cell. The routine `star` implements this in the four-bit coefficient space plus T. The five retained directions sum to T; every pair among them sums to another listed edge. The resulting star is transported by the same ordered basis used in `lab`. The final `recover` simply returns these six physical points.

### 3b. A small T-pair: physical plane and its offset

If one of the small cells contains a T-pair, its four other points have **actual sum zero in E**, since they are obtained by removing the pair of sum T. They form an affine plane with linear direction space L of dimension two in E. It cannot contain T in its direction space, or there would be extra T-pairs. Up to translation of this cell its form is

    L ∪ {y,y+T},     y ∉ L+⟨T⟩.

Indeed a doubled site in the projection onto D cannot coincide with any point of the projected plane, since it already contains both lifts. Thus the projected affine dimension is three and the actual affine dimension is four.

Enumerate all 10,668 physical planes L by ordering their nonzero points a<b<a+b as integers in E, excluding T. The T-odd support is the 32-site set of odd functionals killing L: the T-pair cancels, leaving the plane sum. The T-even spectrum has magnitude six precisely on the annihilator of the projected span of a,b,y. We use the same odd avoidance and even `valid` tests as above, with the true lifted L and true W.

For each L there are 31 nonzero cosets of L+⟨T⟩ in E; take the least integer representative of each. Adding T to y exchanges the two points. Adding any vector of L to y is exactly translating the entire small cell by that vector, as L is invariant. The directions of this cell are each of the three nonzero L-vectors twice, T once, and the eight points y+L+⟨T⟩ once each. Its only internal plane is L. Require no direction in W, at most two uses of each direction jointly with P, and at most nine internal and 2+2 planes jointly with P. We do not assume the odd support determines y, or that individual cell shifts are automorphisms. All coset representatives remain available, and every relative translation is included in §5.

### 3c. Translation-independent pair capacities

For distinct cells S_i,S_j a cross-cell sum has label i+j. Thus the number of ways to obtain the same E-coordinate d in this pair of cells is |S_i ∩ (d+S_j)|. The maximum over d cannot exceed two. Independently translating the two cell representatives merely changes d by a fixed amount. We test this maximum with P for every individual small record (`capcheck`), and between the three small records after matching. This test does not purport to count all pairs from other label pairs with the same sum.

After the spectral tests there are 28,080,713 cap records (48-site support). Of these 4,433,829 pass individual direction and plane tests, and 4,392,645 also pass the cross-cell test with P. For the plane branch 10,484,641 choices of frame and L pass odd avoidance and the tests on the three doubled directions. With the offsets restored, 158,297 pass all individual tests before the cross-cell test with P, and all 158,297 pass it.

## 4. Complete matching by number of plane cells

A linear change of the two labels permits any permutation of labels 1,2,3. Sort the supports as unsigned 128-bit integers with site z at bit z. Two cap records with identical support give identical lists of fifteen true directions, hence fifteen 2+2 planes, impossible. The XOR equation in §3 supplies the third mask from a pair.

* k=0: take every decreasing pair of cap masks and look up a cap mask strictly below the second.
* k=1: take every decreasing pair of cap masks and look up **all** plane placements with the required 32-site support.
* k=2: use one cap and two plane cells. Store every actual (L,y) record, stably sorted by support. Loop over pairs of support groups including equality. Look up the forced 48-site cap mask. For distinct groups take their full Cartesian product; within a group take every unordered pair of distinct records. Only an exact repeated record is omitted: it would repeat the doubled directions of L, using a direction four times. This rule does not identify two cells just because their supports agree. The label ordering in this branch puts the cap first and the two plane supports in nonincreasing order.

In fact the support determines the lifted L but need not determine the offset. The odd characters killing L form the nonempty affine half of L⊥ evaluating to one on T; these characters span L⊥ by taking differences. Two records of equal support thus have the same L, and any two such records are already incompatible by direction capacity. The lookup nevertheless includes distinct records of equal support.

The 36,598 rows of `triples.txt` give frame index and three ordered physical six-sets A,B,C in E. These are matches of necessary conditions, **not** realizations. For each match compute

    f = ∑ internal planes + ∑_{i<j} ∑_d m_i(d) m_j(d),

where m_i(d) is the multiplicity of direction d within cell i. A zero-sum four-set in X has one label, two labels each twice, or four different labels. The first two kinds are counted exactly by f, the latter fixed-pair kind with one unique partition into equal-label pairs. In the code each new cell is charged against the old counts **before** incrementing them. This is essential for a plane cell, which has three repeated directions and contributes just one internal plane. Two such cells contribute at least three fixed planes between them: two internal and a 2+2 plane from their T-pairs. This lower bound does not replace the exact count. Require f≤9 and total internal multiplicity of each direction at most two. Then test the cross-cell maxima between small cells.

    k    lookup pairs    matches    fixed tests    cross tests    Gram fits    shifts    mixed fits
    0       3130570       34340        749            747            747        1494        0
    1        206568        2228         97             97             97         194        0
    2         10669          30          0              0              0           0        0

Lookup pairs are counted after the target-weight test and before searching the required list, respecting the ordering in k=0 and requiring a nonempty opposite-type list in k=1,2. In k=2 these are pairs of **groups**, not pairs of placements. All 30 k=2 matches exceed the fixed budget, four also exceeding direction capacity. The 844 survivors have budgets 9−f of 0,1,2,3 with counts 536,262,40,6 respectively.

## 5. Restoring the physical shifts

Use coordinates (x,i) of E and a two-bit label i, stored as x+256i. Write the four normalized cells as P,A,B,C with labels 0,1,2,3 respectively. If arbitrary shifts s_i of the cells are required, put r=s_0+s_1+s_2+s_3 (binary vector sum). These configurations are equivalent to keeping P,A,B fixed and shifting C by r: subtract the affine function of the two label bits interpolating s_0,s_1,s_2 at labels 0,1,2. This affine transformation has linear part fixing E and thus W pointwise; it preserves the pair and plane tests and the spectral requirements by relabeling frequencies. Translation of the whole set preserves its matrix because size and sum are even and zero respectively. Here r denotes a **shift**, not the number of T-pairs in P, which throughout this last case is zero.

For each cell ∑x=T and its size is even. Consequently the label-label and cross-label blocks of the full matrix ∑(x,i)(x,i)ᵗ vanish, using also that all four labels sum to zero. Within E let M₀ be the sum of xxᵗ before the shifts and let u,v be the actual marked basis of W. The required rank-two alternating matrix with this image is exactly u∧v = uvᵗ+vuᵗ: extend u,v to a basis and use that the only invertible alternating matrix in dimension two over the binary field has both off-diagonal entries one. Hence

    M₀ + u∧v = T∧r.

The row corresponding to bit 128 of the left side forces the low seven bits t of r, with the last bit of that row zero. Check the full left side equals T∧t; then the **only** possible r are t and t+T. All 844 pass, giving 1,688 actual shifts. For each shift count all quadruples (p,a,b,c) in P×A×B×C with p+a+b+c=r. Each corresponds to one and only one mixed plane at that shift. Its count must equal 9−f. None does. Thus no unknown choice of translation can satisfy the nine-plane condition, and the present case is excluded. The final capacity and spectral tests below this step in the code are not needed.

Each row of `shifts.txt` gives the frame index, zero-based row in `triples.txt`, r, the true u,v, budget 9−f, actual mixed count and all 36 translated points including labels. Both shifts for every one of the 844 physical triples appear. `mixed.txt` is empty, as expected. `check_frames.py` checks the odd identity on each matching triple, the fixed budget and all pairwise capacities. It independently tries **all 256 shifts** per surviving triple by directly forming the full ten-dimensional matrix from the labeled points. Each resulting record with its mixed count is compared to `shifts.txt`. In the bit-parallel odd identity, the evaluation weight w is odd and v/4 modulo two equals floor(n/4)+floor(w/2) modulo two because n is 2 modulo four.

## 6. Controls and reproducibility

The 16 records in `prior.txt` are exactly the one-pair certificate's `mixed.txt`; each fails a cross-cell maximum involving P. For a positive control, frame 169,620 with W generated by 161,86 and triple 16,535 has maxima 2,2,2,1,1,1 in lexicographic label-pair order. Its matrix-compatible shifts 2 and 130 have 12 and 4 mixed planes, both above its budget zero.

`check_controls.py` reconstructs the complete sets of placements and matches on all 30 marked frames having a k=2 match and on two controls. It lists permitted three-dimensional kernels by independent generator triples. On each four-dimensional annihilator it takes all projected six-caps through zero modulo translation (least translate), then all odd lifts fixing the zero lift. This bypasses direction inversion. For the plane branch it takes projected planes with all four linear lifts, enumerates actual offsets and matches all pairs of individual records, **without** grouping. The comparison uses all fifteen true directions with multiplicity for each of the three cells. The script also verifies that all 10,668 physical L give distinct odd supports and explicitly tests 7,905 same-support pairs (all pairs of 31 offsets for the first 17 planes). No tie of accepted placements arose on the 32 control frames; the same-support tests are additional controls, not claims of tied matches. The control computations do not replace the full matching run.

In a writable directory with GCC supporting C++17 and unsigned 128-bit integers, Python ≥3.10 and assertions enabled, run `sh replay.sh`. This checks the manifest, reproduces the marked lifts and all subsequent native data using the supplied coarse table, checks every coarse affine certificate and executes both independent verifiers. All regenerated tables and logs are compared byte for byte. The original exit codes in order (frames, match, check_maps, check_frames, check_controls) are all zero.

