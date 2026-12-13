# At most one large-cell pair has the common sum

## 1. Precise statement

Use the setting of [the nonzero common sum in Y result](https://github.com/mxym/math/blob/3f51015040e3ce3f781c48bff88d872edd0f7be2/research/theory-2026-12-13/sidon12-size76-q0-36-nonzero-common-y-sum/PROOF.md). The assumptions are 76 Sidon points in binary twelve-space, affine hyperplane width at most 45, nonzero point sum g, polar rank ten with q zero on the radical, the 36+40 split and rank **two on the projected 36-side**. For a positive frequency line, write X for the ten-space of the 36-side, E for the joint kernel of the two line characters (dimension eight), and W≤E for the image of the 36-side matrix (dimension two). The four labels on X/E split the points into P of size 18 and three six-sets. The four cell sums agree at T in E, and T is **outside** W.

We show that **at most one unordered pair of P sums to T in X**. Equivalently, under projection by T the large cell has at most one doubled site. This is a local statement; neither the zero-pair nor the one-pair case is excluded.

We use [the two-space spectral setup F](https://github.com/mxym/math/blob/c887c4fd6198179625196a6ed18959d11a25ca22/research/theory-2026-12-13/sidon12-size76-q0-36-forced-frequency-line/PROOF.md). The 36 points in X project injectively by W. Each nonzero X direction has at most two unordered pairs because of the two possible lifts along g. There are exactly nine X-planes (four-subsets of distinct points summing to zero). For any nonzero frequency of E, the four extensions to X have 36-side Walsh magnitudes 4 or 12 if it annihilates W, and 0 or 8 otherwise. Indeed all four extensions agree on W. In a linear splitting of the two label coordinates these four values are the two-bit Walsh transform of the four cell spectra. In particular every cell magnitude is at most 12, and at most 8 at frequencies not annihilating W. Independent translations of the cells can change signs but not these necessary magnitude bounds or the parity and square sums used below.

Suppose now that P has two T-pairs. This exhausts the T direction. Identify E with D⊕⟨T⟩ for a binary seven-space D and write T as bit 128. The projection of P to D has fourteen singletons and two doubled sites, and its multiset sum is zero. Every six-set goes to six distinct points in D with sum zero. After translation one of these projected six points is zero, and the other five are distinct nonzero vectors with zero sum. No proper nonempty dependency exists, since it or its complement would have size one or two. Consequently the six points form an affine four-dimensional cap. Upstairs they have affine rank five: they span that four-space modulo T and their six-point sum supplies the extra direction T.

## 2. Multiset catalogue in D

The nonprincipal spectrum of the projected 18-list has magnitudes 2,6,10: its weights are even by zero sum, and the preceding bound applies. Therefore it spans D affinely. The catalogue uses parameters (d,n,u,r): binary dimension d, total length n, maximum permitted nonprincipal magnitude u, and r double sites with all other sites single or empty. The top input is (7,18,10,2); only there require zero sum.

Uniform full multisets of multiplicity one or two are immediate. Exclude impossible sizes by 2r≤n and d+1≤n−r≤2^d. For any other affinely spanning multiset the exact maximum magnitude t is positive, of parity n, at most min(u,n−2), and satisfies

    n²+(2^d−1)t² ≥ 2^d (n+2r)

by Parseval. At the top require t=6 or 10. Split at a maximizing character into halves of sizes h=(n+t)/2, l=n−h, placing the larger half at label zero. Each residual nonprincipal frequency has half magnitudes summing to at most t (the parent values are the sum and difference). Hence the large half spans dimension d−1, as h>t.

Try all q double sites in the small half with 0≤q≤r and 2q≤l. Take every recursively retained large half at (d−1,h,t,r−q). A common affine normalization extends to both halves; afterwards a shear in the label bit can translate the small half independently. Thus include zero there as a doubled site if q>0, as a singleton otherwise. List the other distinct sites increasingly, choosing multiplicity one or two subject to exactly q doubles. In `catalogue.cpp` the upper bound on the next index leaves one available site per remaining distinct value. At the top the label multiplicity l must be even and the two half sums must agree, which fixes a final singleton when only one point remains. Keep precisely the splits satisfying the half-spectrum bounds.

Every reduction to an earlier representative uses a full affine map preserving **multiplicities**. The independent checker `check_maps.py` generates all candidate splits, checks full invertibility and compares sorted image lists to the candidate lists. It does not trust fingerprints or the C++ equivalence search. In `maps.bin` each group has four bytes d,n,u,r, then a four-byte little-endian count; each record consists of a two-byte little-endian representative index, then d+1 bytes for the images of zero and the ascending unit vectors. The map is from that representative to the current candidate, with the next unused index introducing a new retained representative.

There are 732,226 trial splits and 384,124 checked maps over all recursive levels. The top has 538,712 trial splits and 354,072 passing the bounds; its covering list contains 5,338 representatives. No inequivalence count is asserted.

## 3. Lift the 18-list and mark actual W

An affine change x↦Ax+c in D extends to E by leaving the lift bit unchanged. It transports W linearly, acting by A on its projection. The two doubled sites have both lifts in P. On the fourteen singletons choose the first affine basis of their own affine span by greedy elimination on (1,x) in ascending x order. A shear adding an affine function of x to the lift bit sets all these basis bits to zero. The affine function exists because the chosen augmented columns are independent; they need not span all of D. The shear fixes T and transports the possible W marks, including their lift bits. Thus searching all marked W after this step is valid. Because the two doubles contribute two ones, the remaining lift mask must have odd weight for P to sum to T.

The frequencies of E are split into T-even and T-odd, respectively z and z+128 for z in 0,…,127. Since W avoids T, its projection in D has dimension two. Each nonprincipal even frequency with magnitude ten on P must kill this projected two-space. If its common annihilator contains fewer than three nonzero points, no lift can work. For each remaining lift:

1. Require all odd magnitudes at most 12. Count planes of P by adding binom(m,2) for each of its direction multiplicities m and dividing by three. Require at most nine planes and no direction of multiplicity greater than two.
2. In the common annihilator of the even magnitude-ten frequencies, try **both** lifts of every nonzero projected vector. A permitted vector cannot be a direction of P, and must annihilate every odd frequency of magnitude twelve. Both tests follow from injective projection by W and the magnitude bound outside its annihilator.
3. Enumerate W by vectors x,y with x,y,x+y all permitted, whose low seven bits are strictly increasing in that order. This is the unique ordering of a projected binary two-space, with the lifts supplying the actual two-space in E. No search restricted to a preferred graph of lift bits is used.

The eight entries of `frames.log` are:

    5338   1852   60896   60896   28136   7016   144   449

respectively covering representatives, representatives through the even common-annihilator test, lift masks, lifts through the odd magnitude bound, through the plane bound, through the direction bound, lifts with any mark, and actual lift/mark pairs. In `frames.dat` each row is a representative index, lift mask, internal plane count, two actual W generators and the eighteen actual points of P. The independent `check_frames.py` reconstructs the complete set of 449 rows, using a span set for the affine basis and pair combinations for the marks.

## 4. Necessary tests for the small supports

This stage differs from the case T in W. Test the actual marked W at **each** frequency. For a T-odd frequency θ=z+128 the cell evaluations have odd weight since each cell sums to T. Their four spectral values v₀,v₁,v₂,v₃ are therefore divisible by four. The three small magnitudes are zero or four. Let b_i=v_i/4 modulo two; for the large cell this is one at magnitudes four **and twelve**. Because the sum of the four cell spectra is an extension value,

    b₁ + b₂ + b₃ = b₀ + 1_{θ annihilates W}                     (mod 2).

The signs from possible cell translations do not matter here. When |v₀|=12 all three small values vanish by the two-bit Parseval bound ∑v_i²≤144. When |v₀|=8 and θ does not annihilate W the bound is ∑v_i²≤64, again forcing all three small values to vanish. At |v₀|=8 **on** the annihilator we do not apply this avoidance test.

For a projected small direction space U of dimension four in D the T-even frequencies in its annihilator give small magnitude six. For such a nonprincipal frequency:

* outside the W annihilator the large magnitude must be two, since two cells of magnitude at least six already exceed the square budget 64;
* on the W annihilator the large magnitude can be two or six, but not ten. A ten and a six, with the other two magnitudes at least two by even evaluation weight, already use 144. Equality would force all four extension magnitudes to be twelve, whose signed averages are multiples of six, not ten.

These are exactly the `valid` tests for U, exempting zero. All these restrictions are necessary but not claimed sufficient.

### Recovering the fifteen directions in the same coordinates

On the odd slice the small support is a 48-site pullback of a six-cap. Indeed after translating the cell to include zero its other projected points can be written as a basis of U followed by the sum of that basis. Write the four corresponding evaluation bits as x_j. The fifth bit is 1+∑x_j because the upper six-point sum is T. Thus b_i is one exactly for weights 0,1,4 among the x_j, an affine six-cap in the four-dimensional frequency quotient. In the ambient odd coordinates the four bits are the dot products of z with that chosen basis, plus fixed lift bits.

Enumerate all 11,811 four-spaces of D by reduced row echelon bases and all 448 six-subsets of the four-bit quotient summing to zero. This covers the required caps in any chosen basis. Each U has sixteen coefficient vectors j and a frequency map `lab[z]` of dot products with its basis. The odd avoidance test filters the 448 supports using the images of the forbidden sites under this map. For each cap indicator b on the quotient the square of the small signed spectrum gives

    16b(y)=6+2∑_{j≠0} (−1)^(δ_j + j·y).

Here δ_j is the T bit in the unique direction above the nonzero vector with coefficient j; every nonzero projected direction occurs once. Fourier inversion gives the unnormalized transform of b at j≠0 as 2(−1)^δ_j. Thus each support supplies all fifteen true directions. Two records cannot have identical 48-site support with different U because the period space of such a support is precisely the annihilator of U (a six-cap cannot consist of three pairs of a common direction).

Any direction in W is forbidden. A direction already used by two pairs of P is also forbidden. Each direction shared with a P-pair gives a plane of type 2+2; keep the single small block only if these planes plus P's own planes fit the bound nine.

## 5. Joint contradiction before any translation search

In X the four distinct cell labels form a binary two-space. Every X-plane is internal to one cell, of type 2+2, or uses all four labels once. The first two counts are unchanged by every choice of relative translations. The first count here is precisely the number of planes in P. The second is the sum, over unordered pairs of cells, of products of their pair counts in each common direction. Each such plane has just one partition by cell; these counts do not double count it. If two of the small supports coincided, their fifteen directions would coincide, already giving fifteen 2+2 planes; thus the three must be distinct.

In `match.cpp` the 449 frames yield 243,384 individual small supports after the spectral tests, 63,922 after the individual direction and plane tests. Each frame's list is sorted by the full 128-bit odd masks in common coordinates. For each pair in decreasing order the corrected XOR determines the third support, sought strictly below the second. All three nonzero labels can be permuted by a linear change of labels. This gives **124 necessary-condition triples**, not 124 realizations.

The rows of `triples.txt` give the zero-based frame index followed by three lists of fifteen actual directions. The independent check calculates the internal plus 2+2 count for each. Every one already exceeds nine (24 additionally exceed pair capacity). Since the still uncounted mixed planes have nonnegative count, no translations can help. No mixed-plane or real-lift feasibility is assumed. This rules out two T-pairs in P.

## 6. Reproduction

Use a writable directory, GCC with C++17 and unsigned 128-bit integers, Python ≥3.10, and assertions enabled. Run `sh replay.sh` to check hashes, rebuild the three native stages, execute both independent checkers and compare all outputs byte for byte. The five original exits in order catalogue, frames, match, maps and frame verification were zero. The two Python scripts alone check all maps, all marked lifts and all last-step conflicts; they do not replace the native enumeration of small supports.
