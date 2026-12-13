# Type I in the nonconstant positive chart is excluded

Assume a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, a 36+40 split, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. We exclude **Type I** of the [two-partition theorem](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md).

Indeed the [single eight-cell analysis](https://github.com/mxym/math/blob/ad3c0ae0167112baca0612a464de1df012689ac0/research/theory-2026-12-13/sidon12-size76-40-type-I-eight-cell-templates/README.md) excludes physical sizes 12,12,12,4 in Type I. The [sixteen-cell proof](https://github.com/mxym/math/blob/7237e9652988783c4aedfa0d4dd2bd7654dd584b/research/theory-2026-12-13/sidon12-size76-40-type-I-no-sixteen/README.md) excludes 16,8,8,8. We treat the last profile **12,12,8,8** below. No conclusion about Type II, other charts, or the unrestricted size-76 problem follows.

The proof retains the two eight-lists in actual common coordinates up to allowed affine shifts. For the two twelve-lists we do not enumerate point configurations. Their unknown ordinary spectra obey linear constraints on sign bits; all 6,393,856 surviving assignments fail a final simultaneous test of three cross-label pair counts. They need not individually be realizable as spectra of lists.

## 1. Data and coordinate transport

Write X=ker(a)/⟨g⟩ and W for the two-dimensional image of the 40-side moment, with marked character ξ. Write X/W=K⊕B, with K six-dimensional and B the binary label plane. Use the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) and [five-pair bound](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md). In particular:

* Each cell has zero sum in X, with indices counted, and its projected list in K has zero sum. Every pair below means an unordered pair of distinct indices, allowing equal projected points. The total number ρ of pairs at equal projected coordinates within cells is one or three. The total within-cell pair count at x≠0 in K is odd and at most five. At nonzero label difference it is even at **each** K coordinate, including zero, and at most eight by the original lift capacity.
* At t in K* let Fᵢ(t)=∑χ_t(y) on cell i, where χ_t(y)=(−1)^t(y). Write vᵢ for the corresponding ξ-weighted sum. The marked parities gᵢ=vᵢ/4 mod 2 are specified by the common frequency frame. The marked magnitude-eight sets are disjoint and lie in the positive locus p=1. We use the marked spectra only for necessary constraints, not to assert simultaneous W lifts.
* Each ordinary Fᵢ is divisible by four, by the sizes and zero sums. For t≠0 the four transforms ∑ᵢ χ_e(i) Fᵢ(t), over e in B*, belong to {0,8,−8}. Thus ∑Fᵢ(t)²≤64. If any magnitude is eight it is the only nonzero magnitude; otherwise the number of fours is even. If all four magnitudes are four, the product of their signs is negative: positive product would give the sign pattern ±χ_e and hence magnitude sixteen.

### 1.1 The two size marks

By the [six-frame proof](https://github.com/mxym/math/blob/733737ec02c3b57717eadc63a42adb981dd5f959/research/theory-2026-12-13/sidon12-size76-40-type-I-six-frequency-frames/README.md) choose a twelve-cell as distinguished label 0. In frame coordinates t=(x,l,w) of bit values (1,2,4,8;16;32),

    p=1+x₁x₂+x₃x₄+lw,       L=l+c,       gᵢ(t)=Fᵢˡ(x)+(l+c)p(t)   over F₂,

where Fᵢˡ here denotes the flat indicator given by mask i+4l of the frame, **not** the ordinary transform. For both c=0,1 take every frame n=0,…,5 and all three positions d=1,2,3 of the second twelve-cell. Thus there are 36 labelled inputs before the following joint maps.

For each c only six targets (n,d) are needed: (0,1), (0,3), (2,1), (2,2), (2,3), (4,1). This is a covering, not a claim of pairwise inequivalence. Each of the 36 lines of orbit.log before the summary gives c,n,d, target frame and target second twelve-label, the four images of the source labels, six two-hex-digit column images for R, a two-hex-digit shift b, and six column images for S=R⁻ᵗ. See orbit.py for the construction from four-dimensional symplectic bases and the shear of the six-frame proof. The witnesses can simply be checked on all 64 inputs.

In detail the marked frequency map is t′=Rt+b and the physical coordinate map is y′=Sy. Add b·y′ times any fixed vector of negative ξ character to the W coordinate. This preserves the marked character evaluation at t′ because t′·y′+b·y′=t·y. On the ordinary sheet it is the **linear** map Rt, not the affine map, that transports frequencies and hence peaks. The same maps apply to every cell, including repeats. The label map is affine; it carries the unordered pair of twelve-labels to the target pair. The checks include all ordinary and corrected marked dot products, p,L, the four gᵢ and the physical matrices Mᵢ from their polarizations: M′ᵢ′ R=S Mᵢ. Thus a change moving label 0 to the other twelve-cell is legitimate here. Mere equality of rank profiles or counts would not justify the reduction.

### 1.2 The two known lists

Order the cells as V,U,A,B′ on the respective original labels 0,d,e,f, where e<f are the remaining two labels. In formulas below use computational labels 0,1,2,3 in this order, a linear renaming with f=d+e. The first two cells have size twelve, the others size eight. We may normalize translations of A and B′ separately: an affine map from the label plane to K can prescribe those two shifts. It also acts on V,U, whose signs will range over **all** possibilities in the resulting coordinates. At a fixed label difference pair counts are translated by the same vector; label-frequency tests at fixed t are permuted up to sign. Marked parities and magnitudes are unchanged. No further relative translation is dropped.

For each known cell use the cited single-cell templates for its actual M. The files chart.hpp and frames.in are byte-identical to those of the sixteen-cell proof. For rank four, try the ten complementary plane decompositions of im M with the prescribed summed tensor and three nonzero offsets modulo im M. Also take one six-cap of that moment with a double added at any of the 64 positions. This includes triples and allows extra templates before the signing check. For rank two, take the seven four-spaces containing im M and T=16, the three parallel-pair models per space, and the eight plane-plus-doubles models per space. Enumerate all even ξ sign masks up to overall flip; retain every mask with the prescribed parity on all 64 frequencies and with marked peaks confined to p=1. Complementing the sign mask changes neither condition nor the peak set.

Test the two eight-lists for compatible coincidence count ≤3, disjoint marked peak sets for at least one pair of masks, no ordinary nonprincipal magnitude eight overlapping the other ordinary support, and at most five combined pairs at each x≠0. This leaves 9,302 of the 68,874 ordered list pairs, counted across the twelve targets. No assertion about completion of their markings is needed.

## 2. Ordinary amplitudes on the two twelve-lists

Write q_V=F_V/4 mod 2 as a Boolean indicator on K*, and similarly for the other cells. The marked parity and ordinary parity differ by an affine function: the difference before reduction is half the Walsh sum on the negative indices, whose number is even by zero sum in X. Modulo two this is half their number minus the count evaluating to one. Thus take all 64 linear corrections to g_V, setting the constant by q_V(0)=1. The full ordinary transform is divisible by eight, so

    q_U = q_V + q_A + q_B′   over F₂.

In particular q_U(0)=1. The code checks that q_U has the prescribed polar as well. Neither unknown parity can be one at a known nonprincipal peak. We write C,D for the two unknown supports of magnitude four, i.e. the one-sets of q_V,q_U with zero removed. Let G,J be the unknown sets of nonprincipal magnitude eight in V,U. They are disjoint subsets of the positions where both parities and both known ordinary transforms vanish.

For a single twelve-list with parity q, coincidence count r and peak set G, Parseval and inversion of the square give

    |G| = 10 + 2r − wt(q)/4,
    P(x) = 1 + q̂(x)/8 + |G|/2 − #{t in G : t(x)=1}      (x≠0),       (1)

where P is the list's internal unordered pair count, and the transform of q is unnormalized. Indeed (F/4)²=q+8δ₀+4·1_G, and ∑(F/4)²=4(12+2r). The known frame polars have rank two or four, so the Walsh coefficients of the Boolean indicator q are multiples of eight (also checked), and the peak sizes are even.

Choose ρ=1 or 3 and subtract the known coincidences to obtain the sum of the two unknown r values. Therefore h=|G∪J| is fixed. Try all nonnegative splits of the unknown coincidence total, allowing even impossible multiplicity patterns here. Let R be the available positions, and put

    b(x)=2+(q̂_V(x)+q̂_U(x))/8+h/2,     m(x)=# {t in G∪J : t(x)=1}.

The unknown combined internal count is b(x)−m(x). With known combined count P₀(x), at each x≠0 require

    max(0,h−#{t in R:t(x)=0}, b(x)+P₀(x)−5)
      ≤ m(x) ≤ min(h,#{t in R:t(x)=1}, b(x)),
    m(x) ≡ b(x)+P₀(x)+1 mod 2.                                         (2)

The parity is evaluation of XOR(G∪J) on x. The six basis values force that vector; the code checks consistency elsewhere and that the interval contains the required parity. Recursively take h distinct positions in increasing order with this XOR: the last position is forced, and for h=0 require zero XOR. Check (2) with the actual union. Split the union by all submasks of admissible sizes; the first peak size fixes the first coincidence count by (1). Check (1) for the two lists individually for nonnegativity.

There is another cheap necessary condition checked before that last nonnegativity test. A peak has a two-element minority set of **indices** among the twelve. For two distinct peaks the two sets cannot coincide: the nonprincipal sum frequency would have absolute value twelve. If they meet in one index their sum frequency is again a peak; if disjoint it has magnitude four. Thus every pair of distinct peaks in one list has sum in its own peak or four-set. This is the function closed in full.cpp. It concerns index signs, not distinct projected values.

## 3. Linear tests of the ordinary signs

Use one unknown bit for the sign of every nonzero nonprincipal coefficient of V and U, with sign (−1)^bit. The principal coefficients have known positive sign. Use the **same** bits in all the following equations.

### 3.1 List inversion

For V with ordinary signs bₜ, the inverse numerator

    3 + ∑_{t∈C} (−1)^bₜ χ_t(x) + 2 ∑_{t∈G} (−1)^bₜ χ_t(x)

is sixteen times the entry multiplicity. Consequently the sum of its signed coefficients restricted to frequencies containing any given zero, one or two designated coordinate bits must be divisible by four. For zero designated bits use x=0. For one bit subtract the value at its basis vector from that at zero, introducing a factor two; for two distinct bits use the mixed difference, introducing a factor four. The designated-bit condition means all specified bits are one; only the empty choice includes the constant 3.

For restricted subsets C′,G′ and principal term k=3 or 0, this gives

    ∑_{t∈C′} bₜ = (k+|C′|)/2 + |G′| mod 2,

with odd k+|C′| infeasible. Signs of peaks disappear modulo four here. Use identical equations for U.

### 3.2 Peak signs

For t in G and u,u+t nonzero frequencies with nonzero V coefficients, write σ for the sign at t. Since exactly two index evaluations differ from σ at t,

    |σ F_V(t+u) − F_V(u)| ≤ 4.

Opposite signs on the two terms would give magnitude at least eight. Thus the three sign bits at t,u,t+u sum to zero. The same argument holds for U and J.

### 3.3 Pair counts across the three label differences

Put v=F_V/4, u=F_U/4, a=F_A/4, b=F_B′/4 and define pointwise

    E₁=vu+ab,      E₂=va+ub,      E₃=vb+ua.

The three nonzero label differences pair cells exactly as indicated. Their histogram values at x in K are

    Pᵢ(x) = (1/4) ∑_t Eᵢ(t) χ_t(x),             i=1,2,3.              (3)

This follows by ordinary convolution, with each unordered cross-cell pair counted once. The principal Eᵢ values are 3·3+2·2=13 and 3·2+3·2=12 twice; the three row sums are 208,192,192. In particular the known list sizes have **not** been replaced by uniform twelve-cell sizes.

At four nonzero magnitudes four impose negative sign product as in §1, one binary equation. The two products in each Eᵢ then cancel. At exactly two fours, just one Eᵢ is nonzero and equals ±1 with sign bit the sum of the two contributing bits, known or unknown. A lone peak contributes nothing. Since all Pᵢ must be even, each numerator in (3) must be divisible by eight. As in §3.1, for zero or one designated coordinate the restricted coefficient sum is divisible by four. If the corresponding nonprincipal support has size s, the sum of its negative sign bits equals (s+k)/2 modulo two, with k the principal coefficient if included, zero otherwise, and odd s+k infeasible.

After these linear equations, enumerate **every** assignment of the free sign bits. The last test is the actual integer requirement

    Pᵢ(x) in {0,2,4,6,8} for i=1,2,3 and all x, with one assignment.      (4)

One may use a subset of (4) for rejection only. There is no assumption that a single test at x=0 would certify (4).

## 4. Totals and verification

Across the twelve targets, full.cpp prints the following counters, in order. Each is a search count with multiplicities, not an orbit count.

| step | total |
|---|---:|
| ordered eight-pairs | 68,874 |
| known-list tests | 9,302 |
| parity choices q_V passing the known peaks | 116,768 |
| of these, empty available set (diagnostic only) | 160 |
| choices of ρ admitting a size split | 170,944 |
| interval and XOR feasibility | 100,128 |
| unions by cardinality only, before XOR | 102,687,640 |
| unions with the required XOR | 1,777,328 |
| combined internal capacity | 289,880 |
| splits by size | 22,234,640 |
| peak closure | 418,652 |
| individual nonnegative pair counts | 146,688 |
| consistent linear tests without §3.2 | 67,920 |
| consistent with §3.2 | 14,224 |
| simultaneous assignments tested by (4) | 6,393,856 |

No assignment survives. For the main kernel, dimensions gives free dimension and number of corresponding consistent systems. For each of the three lanes the log gives the number of odd entries, out-of-range entries, rows with an odd entry and rows with an out-of-range entry. The eight joint counts use mask bits 1,2,4 for lanes passing all 64 tests. The last count is zero in every target. The primary solver pivots at the highest of two consecutive blocks of 64 frequency bits and traverses assignments in Gray order. The amplitude table records the input to this elimination **before** the linear tests.

The second kernel reverse.cpp reads all 146,688 amplitude inputs, not just the feasible ones. It recomputes the ordinary transforms of the physical eight-lists and checks the individual pair inversions of the twelve-lists using full squared arrays. It builds the sign equations with interleaved variables and low pivots, first using the peak triangles. In the cross products it retains **both** terms at four-fours positions, evaluating their actual signed sum instead of using the support shortcut. It checks the infeasibility or free dimension independently against every recorded row, and traverses signs by binary enumeration. It rejects all assignments by just the necessary three integer tests at x=0. This is an independent terminal kernel on the same amplitude input, not a second enumeration of peak unions.

The template checks in verify.py reconstruct both groups of known cells up to translation, independently of the C++ point ordering, from all small planes, offsets, six-cap and parallel-pair templates. The two marked and ordinary parity calculations have the same polar fixed by the checked moment, so the mask search may compare the marked parity at zero and the six basis vectors. A peak occurs exactly when a sign mask equals an evaluation row or its complement. The reconstruction verifies the 68,874 and 9,302 input counts. For each target a local positive example records c,n,d, the list indices, then each list's eight entries, sign mask and peak mask. Its marked transform is checked literally. These examples are not full chart extensions.

Two extra controls test normalization. The twelve-list 0,1,…,7,8,16,32,56 has fifteen nonprincipal fours and six peaks. Its signs, inverse and internal pair counts satisfy the corresponding tests. For a positive cross test with either constant k=12,13, identify each three-bit half with the field of order eight modulo X³+X+1. Set E(0)=k. For 16−k distinct slopes r use E(a,ra)=−ψ(ar²) at nonzero a, with ψ the additive character given by the low bit; put zero elsewhere. The slopes have disjoint punctured supports. Under the character pairing ψ(ax+by), a linear identification of dual coordinates, (3) becomes 4−2·#{r:r²=x+ry}, so all counts lie in {0,2,4}. The script checks the ordinary bit-dot convention and its exact inverse. These separate tests do not purport to give three jointly realizable histograms.

### Replay

Use Python 3.10+ and a C++17 compiler with 128-bit integers and the indicated x86 population-count option. Keep assertions enabled. In a copy of this directory run:

    python3 -BS replay.py

The script verifies SHA256SUMS, regenerates the 36 explicit transports, compiles both kernels, runs all twelve representatives, and compares each original stdout and exit code. It generates stages.dat in its temporary directory (13,206,351 bytes, SHA-256 8b08a2ca6993cf9f74564c1425156c14d825b2eafc76fd379949e3d01098d57f). This file is not an external input. Each frame record gives c,n,d and the two dictionary sizes; the following lists give the actual coordinates in order. Each amp line gives the two zero-based eight-list indices, the linear correction to q_V, the two coincidence counts, the masks for C,G,D,J and the predicted dimension (−1 for inconsistency). Masks use bit t for frequency t. The reverse kernel consumes this exact generated stream, and verify.py checks it against its digest and both summary logs. All terminal counts come from complete runs; no partial or interrupted trial is used.

## Archived verifier

```
printf '%s  %s\n' 947f46ac839ac5c8b78de6bc480ffa2e5075f5cc6c3872079f79616a726b307b sidon12-size76-40-type-I-excluded.zip | sha256sum -c
unzip sidon12-size76-40-type-I-excluded.zip -d sidon-type-i-replay
cd sidon-type-i-replay
sha256sum -c SHA256SUMS
python3 -BS replay.py
```
