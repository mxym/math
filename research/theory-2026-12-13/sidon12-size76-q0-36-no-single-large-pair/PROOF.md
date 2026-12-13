# The large cell avoids the common-sum direction

## 1. Precise statement

Use the setting of [the nonzero common sum in Y result](https://github.com/mxym/math/blob/3f51015040e3ce3f781c48bff88d872edd0f7be2/research/theory-2026-12-13/sidon12-size76-q0-36-nonzero-common-y-sum/PROOF.md). The assumptions are 76 Sidon points in binary twelve-space, affine hyperplane width at most 45, nonzero point sum g, polar rank ten with q zero on the radical, the 36+40 split and rank **two on the projected 36-side**. For a positive frequency line, write X for the ten-space of the 36-side, E for the joint kernel of the two line characters (dimension eight), and W≤E for the image of the 36-side matrix (dimension two). The four labels on X/E split the points into P of size 18 and three six-sets. The four cell sums agree at T in E, and T is **outside** W.

We show that **P cannot have exactly one pair summing to T**. Together with the earlier [exclusion of two pairs](https://github.com/mxym/math/blob/a02d4f18dba49bab29027a51fec65f0bd58262db/research/theory-2026-12-13/sidon12-size76-q0-36-no-two-large-pairs/PROOF.md), it follows that P has no such pair. The case of no such pair remains open here. This is a local conclusion, not a new global Sidon bound.

We use [the two-space spectral setup F](https://github.com/mxym/math/blob/c887c4fd6198179625196a6ed18959d11a25ca22/research/theory-2026-12-13/sidon12-size76-q0-36-forced-frequency-line/PROOF.md). The 36 points in X project injectively by W. Each nonzero X direction has at most two unordered pairs because of the two possible lifts along g. There are exactly nine X-planes (four-subsets of distinct points summing to zero). For any nonzero frequency of E, the four extensions to X have 36-side Walsh magnitudes 4 or 12 if it annihilates W, and 0 or 8 otherwise. Indeed all four extensions agree on W. In a linear splitting of the two label coordinates these four values are the two-bit Walsh transform of the four cell spectra. In particular every cell magnitude is at most 12, and at most 8 at frequencies not annihilating W. Independent translations of the cells can change signs but not these necessary magnitude bounds or the parity and square sums used below.

Suppose now that P has one T-pair. At most one other pair in X can then have this direction, and that pair necessarily lies in a single cell. In particular **at least two** of the small cells contain no T-pair, before any computational test. Identify E with D⊕⟨T⟩ for a binary seven-space D and write T as bit 128. The projection of P to D has sixteen singletons and one doubled site, and its multiset sum is zero. Every six-set without a T-pair goes to six distinct points in D with sum zero. After translation one of these projected six points is zero, and the other five are distinct nonzero vectors with zero sum. No proper nonempty dependency exists, since it or its complement would have size one or two. Consequently the six points form an affine four-dimensional cap. Upstairs they have affine rank five: they span that four-space modulo T and their six-point sum supplies the extra direction T.

## 2. Multiset catalogue in D

The nonprincipal spectrum of the projected 18-list has magnitudes 2,6,10: its weights are even by zero sum, and the preceding bound applies. Therefore it spans D affinely. The catalogue uses parameters (d,n,u,r): binary dimension d, total length n, maximum permitted nonprincipal magnitude u, and r double sites with all other sites single or empty. The top input is (7,18,10,1); only there require zero sum.

Uniform full multisets of multiplicity one or two are immediate. Exclude impossible sizes by 2r≤n and d+1≤n−r≤2^d. For any other affinely spanning multiset the exact maximum magnitude t is positive, of parity n, at most min(u,n−2), and satisfies

    n²+(2^d−1)t² ≥ 2^d (n+2r)

by Parseval. At the top require t=6 or 10. Split at a maximizing character into halves of sizes h=(n+t)/2, l=n−h, placing the larger half at label zero. Each residual nonprincipal frequency has half magnitudes summing to at most t (the parent values are the sum and difference). Hence the large half spans dimension d−1, as h>t.

Try all q double sites in the small half with 0≤q≤r and 2q≤l. Take every recursively retained large half at (d−1,h,t,r−q). A common affine normalization extends to both halves; afterwards a shear in the label bit can translate the small half independently. Thus include zero there as a doubled site if q>0, as a singleton otherwise. List the other distinct sites increasingly, choosing multiplicity one or two subject to exactly q doubles. In `catalogue.cpp` the upper bound on the next index leaves one available site per remaining distinct value. At the top the label multiplicity l must be even and the two half sums must agree, which fixes a final singleton when only one point remains. Keep precisely the splits satisfying the half-spectrum bounds.

Every reduction to an earlier representative uses a full affine map preserving **multiplicities**. The independent checker `check_maps.py` generates all candidate splits, checks full invertibility and compares sorted image lists to the candidate lists. It does not trust fingerprints or the C++ equivalence search. In `maps.bin` each group has four bytes d,n,u,r, then a four-byte little-endian count; each record consists of a two-byte little-endian representative index, then d+1 bytes for the images of zero and the ascending unit vectors. The map is from that representative to the current candidate, with the next unused index introducing a new retained representative.

There are 939,034 trial splits and 346,064 checked maps over all recursive levels. The top has 807,736 trial splits and 324,567 passing the bounds; its covering list contains 5,944 representatives. No inequivalence count is asserted.

## 3. Lift the 18-list and mark actual W

An affine change x↦Ax+c in D extends to E by leaving the lift bit unchanged. It transports W linearly, acting by A on its projection. The doubled site has both lifts in P. On the sixteen singletons choose the first affine basis of their own affine span by greedy elimination on (1,x) in ascending x order. A shear adding an affine function of x to the lift bit sets all these basis bits to zero. The affine function exists because the chosen augmented columns are independent; they need not span all of D. The shear fixes T and transports the possible W marks, including their lift bits. Thus searching all marked W after this step is valid. Because the doubled site contributes one lift bit equal to one, the remaining lift mask must have even weight (zero allowed) for P to sum to T.

The frequencies of E are split into T-even and T-odd, respectively z and z+128 for z in 0,…,127. Since W avoids T, its projection in D has dimension two. Each nonprincipal even frequency with magnitude ten on P must kill this projected two-space. If its common annihilator contains fewer than three nonzero points, no lift can work. For each remaining lift:

1. Require all odd magnitudes at most 12. Count planes of P by adding binom(m,2) for each of its direction multiplicities m and dividing by three. Require at most nine planes and no direction of multiplicity greater than two.
2. In the common annihilator of the even magnitude-ten frequencies, try **both** lifts of every nonzero projected vector. A permitted vector cannot be a direction of P, and must annihilate every odd frequency of magnitude twelve. Both tests follow from injective projection by W and the magnitude bound outside its annihilator.
3. Enumerate W by vectors x,y with x,y,x+y all permitted, whose low seven bits are strictly increasing in that order. This is the unique ordering of a projected binary two-space, with the lifts supplying the actual two-space in E. No search restricted to a preferred graph of lift bits is used.

The eight entries of `frames.log` are:

    5944   4155   531840   527685   181722   47288   4064   67967

respectively covering representatives, representatives through the even common-annihilator test, lift masks, lifts through the odd magnitude bound, through the plane bound, through the direction bound, lifts with any mark, and actual lift/mark pairs. In `frames.dat` each row is a representative index, lift mask, internal plane count, two actual W generators and the eighteen actual points of P. The independent `check_frames.py` reconstructs the complete set of 67,967 rows, using a span set for the affine basis and pair combinations for the marks.

## 4. Necessary tests for the small supports

This stage differs from the case T in W. Test the actual marked W at **each** frequency. For a T-odd frequency θ=z+128 the cell evaluations have odd weight since each cell sums to T. Their four spectral values v₀,v₁,v₂,v₃ are therefore divisible by four. The three small magnitudes are zero or four. Let b_i=v_i/4 modulo two; for the large cell this is one at magnitudes four **and twelve**. Because the sum of the four cell spectra is an extension value,

    b₁ + b₂ + b₃ = b₀ + 1_{θ annihilates W}                     (mod 2).

The signs from possible cell translations do not matter here. When |v₀|=12 all three small values vanish by the two-bit Parseval bound ∑v_i²≤144. When |v₀|=8 and θ does not annihilate W the bound is ∑v_i²≤64, again forcing all three small values to vanish. At |v₀|=8 **on** the annihilator we do not apply this avoidance test.

For a projected small direction space U (dimension four or three) in D the T-even frequencies in its annihilator give small magnitude six. For such a nonprincipal frequency:

* outside the W annihilator the large magnitude must be two, since two cells of magnitude at least six already exceed the square budget 64;
* on the W annihilator the large magnitude can be two or six, but not ten. A ten and a six, with the other two magnitudes at least two by even evaluation weight, already use 144. Equality would force all four extension magnitudes to be twelve, whose signed averages are multiples of six, not ten.

These are exactly the `valid` tests for U, exempting zero. All these restrictions are necessary but not claimed sufficient.

### 4a. No small T-pair: recovering the fifteen directions in the same coordinates

On the odd slice the support of a cell without a T-pair is a 48-site pullback of a six-cap. Indeed after translating the cell to include zero its other projected points can be written as a basis of U followed by the sum of that basis. Write the four corresponding evaluation bits as x_j. The fifth bit is 1+∑x_j because the upper six-point sum is T. Thus b_i is one exactly for weights 0,1,4 among the x_j, an affine six-cap in the four-dimensional frequency quotient. In the ambient odd coordinates the four bits are the dot products of z with that chosen basis, plus fixed lift bits.

Enumerate all 11,811 four-spaces of D by reduced row echelon bases and all 448 six-subsets of the four-bit quotient summing to zero. This covers the required caps in any chosen basis. Each U has sixteen coefficient vectors j and a frequency map `lab[z]` of dot products with its basis. The odd avoidance test filters the 448 supports using the images of the forbidden sites under this map. For each cap indicator b on the quotient the square of the small signed spectrum gives

    16b(y)=6+2∑_{j≠0} (−1)^(δ_j + j·y).

Here δ_j is the T bit in the unique direction above the nonzero vector with coefficient j; every nonzero projected direction occurs once. Fourier inversion gives the unnormalized transform of b at j≠0 as 2(−1)^δ_j. Thus each support supplies all fifteen true directions. Two records cannot have identical 48-site support with different U because the period space of such a support is precisely the annihilator of U (a six-cap cannot consist of three pairs of a common direction).

Any direction in W is forbidden. A direction already used by two pairs of P is also forbidden. Each direction shared with a P-pair gives a plane of type 2+2; keep the single small block only if these planes plus P's own planes fit the bound nine.

For these cells the fifteen directions determine the six points up to translation in E. Label each direction by its edge of a complete six-vertex graph. Two edges meet if and only if the sum of their labels belongs to the list: this is immediate in one direction, while any exception in the other would give a nonempty even dependency among at most six affinely independent points. Given two adjacent edges, the edges adjacent to both are the three remaining star edges and the third edge of the triangle. Discard that triangle edge, namely the sum of the initial two. The five star directions together with zero are precisely the translated cell. The routine `recover` implements this and verifies the full direction set.

### 4b. A small T-pair: physical plane and its offset

If one of the small cells contains a T-pair, its four other points have **actual sum zero in E**, since they are obtained by removing the pair of sum T. They form an affine plane with linear direction space L of dimension two in E. It cannot contain T in its direction space, or there would be extra T-pairs. Up to translation of this cell its form is

    L ∪ {y,y+T},     y ∉ L+⟨T⟩.

Indeed a doubled site in the projection onto D cannot coincide with any point of the projected plane, since it already contains both lifts. Thus the projected affine dimension is three and the actual affine dimension is four.

Enumerate all 10,668 physical planes L by ordering their nonzero points a<b<a+b as integers in E, excluding T. The T-odd support is the 32-site set of odd functionals killing L: the T-pair cancels, leaving the plane sum. The T-even spectrum has magnitude six precisely on the annihilator of the projected span of a,b,y. We use the same odd avoidance and even `valid` tests as above, with the true lifted L and true W.

For each L there are 31 nonzero cosets of L+⟨T⟩ in E; take the least integer representative of each. Adding T to y exchanges the two points. Adding any vector of L to y is exactly translating the entire small cell by that vector, as L is invariant. The directions of this cell are each of the three nonzero L-vectors twice, T once, and the eight points y+L+⟨T⟩ once each. Its only internal plane is L. Require no direction in W, at most two uses of each direction jointly with P, and at most nine internal and 2+2 planes jointly with P. We do not assume the odd support determines y, or that individual cell shifts are automorphisms. All coset representatives remain available, and every relative translation is included in §6.

## 5. Matching and fixed-plane accounting

All three nonzero labels can be permuted by a linear change of the two labels. Two 48-site supports cannot coincide: then the fifteen actual directions coincide, producing at least fifteen 2+2 planes. Select the first two cells as 48-site supports in decreasing order as unsigned 128-bit integers. Take the third support from the XOR in §4. If its weight is 48, require it to be strictly smaller than the second, and look up that support. If its weight is 32, keep **all** matching plane placements with that support, without the ordering restriction on the last cell. There is no other branch.

Every four-point plane in X is either internal to one cell, of type 2+2, or has one point of each label: this follows from the sum of its labels. The number fixed before choosing translations is

    f = ∑ planes internal to each cell + ∑_{i<j} ∑_d m_i(d) m_j(d),

where m_i(d) is the multiplicity of direction d inside cell i. Every 2+2 plane has a unique partition by its two labels. A repeated direction internal to one cell is not charged as a 2+2 plane: in the matching loop the outgoing cell's full list is compared with the previous counts **before** incrementing any of them. We require f≤9 and ∑_i m_i(d)≤2 for every nonzero d.

The 67,967 marked frames produce 16,493,884 individual 48-site records after spectral filters, and 3,336,851 after the individual direction and plane filters. On the other branch 3,888,368 choices of a frame and L pass odd avoidance and the tests on the three doubled directions; 20,425 placements including y pass all individual tests. The 38,074 matched triples in `triples.txt` (frame index followed by three physical six-sets in E) are **necessary candidates only**. The exact counts are:

    small cells                  matched    through fixed planes and capacity
    three without T-pair          37,920     1,066
    two without, one with            154         2
    total                         38,074     1,068

The remaining mixed-plane budgets 9−f equal 0,1,2,3 for 743,273,36,16 candidates respectively.

## 6. Restoring all relative shifts

Use coordinates (x,i) of E and a two-bit label i, stored as x+256i. Write the four normalized cells as P,A,B,C with labels 0,1,2,3 respectively. If arbitrary shifts s_i of the cells are required, put r=s_0+s_1+s_2+s_3 (binary vector sum). These configurations are equivalent to keeping P,A,B fixed and shifting C by r: subtract the affine function of the two label bits interpolating s_0,s_1,s_2 at labels 0,1,2. This affine transformation has linear part fixing E and thus W pointwise; it preserves the pair and plane tests and the spectral requirements by relabeling frequencies. Translation of the whole set preserves its matrix because size and sum are even and zero respectively. Here r denotes a shift, not the multiplicity parameter of §2.

For each cell ∑x=T and its size is even. Consequently the label-label and cross-label blocks of the full matrix ∑(x,i)(x,i)ᵗ vanish, using also that all four labels sum to zero. Within E let M₀ be the sum of xxᵗ before the shifts and let u,v be the actual marked basis of W. The required rank-two alternating matrix with this image is exactly u∧v = uvᵗ+vuᵗ: extend u,v to a basis and use that the only invertible alternating matrix in dimension two over the binary field has both off-diagonal entries one. Hence

    M₀ + u∧v = T∧r.

The row corresponding to bit 128 of the left side forces the low seven bits t of r, with the last bit of that row zero. Check the full left side equals T∧t; then the **only** possible r are t and t+T. All 1,068 pass, giving precisely 2,136 shifts. Independently `check_frames.py` takes all 256 shifts per triple and directly recomputes the full ten-dimensional matrix using the points with the label bits present.

For every surviving shift count quadruples (p,a,b,c) in P×A×B×C with p+a+b+c=r. These are exactly the mixed planes and each is counted once. Require this number to equal 9−f. Exactly 16 pass, all without a small T-pair and with f=9. **Every one has a direction with at least three unordered pairs in the actual labeled X coordinates**, violating the capacity two. No final spectral filter is needed. This proves the claimed exclusion.

The entire 16-row terminal table `mixed.txt` gives zero-based frame, representative, lift mask, zero-based matched triple, shift, W basis, plane counts, all 36 marked points of X and the first violating direction with its multiplicity. In `controls.log` each violating unordered pair is decoded as two label:coordinate entries. For example frame 19,363, lift 139, triple 10,677 has r=122 and W generated by 138 and 227. Direction 843 occurs on (4,847),(64,779),(147,984), each with labels 0 and 3. This was also the unique terminal record among the frames of index divisible by 67 in a preliminary sample; the proof uses **all** frames.

## 7. Reproduction

Use a writable directory, GCC with C++17 and unsigned 128-bit integers, Python ≥3.10 and assertions enabled. Run `sh replay.sh` to verify the manifest, rebuild all three native stages, execute the three independent checks and compare all tables, receipts and logs byte for byte. The six original exit codes (catalogue, frames, match, check_maps, check_frames, check_controls) were zero.

The Python checks cover all affine maps, actual marked lifts and each matched triple's odd identity, fixed planes, capacity and terminal tests. For the odd identity the second binary digit of the evaluation weight w gives floor(w/2) modulo two; v/4 modulo two is floor(n/4)+floor(w/2) modulo two, since w is odd and n is 2 modulo four. Additionally `check_controls.py` independently generates **all** small triples for frames 6,423 and 19,363 from physical six-sets, not direction inversion. It lists all permitted dimension-three kernels by independent generator triples, forms their annihilators, and uses the least translate of each six-cap through zero with all odd lifts fixing the zero lift. For the plane type it first marks a projected plane, then tests all four linear lifts and the offset choices. It recovers the four and three matching triples of the two frames respectively, including a plane placement at frame 6,423. These controls do not replace the full native matching search.

