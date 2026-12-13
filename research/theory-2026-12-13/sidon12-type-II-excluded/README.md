# Excluding Type II by three ordinary cross histograms

Assume a size-76 binary Sidon set in dimension twelve, affine hyperplane width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty, and L nonconstant. In the terminology of [the two-partition theorem](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md), **Type II is impossible under these assumptions**. The new part is the four-cell, cross-weight-24, four-peak case. This does not lower the overall bound 76.

## 1. Coverage of the three size profiles

Use the common six-dimensional space K and two-bit labels H,N,C,D in order 0,1,2,3. The [Type II reduction](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md) supplies the simultaneous frames and sizes. For the ordinary cross weights the [dichotomy](https://github.com/mxym/math/blob/86de2499a8b75823746b47c7189dfe37b23e8ef6/research/theory-2026-12-13/sidon12-type-II-cross-dichotomy/README.md) gives only (16,16,16) or (16,16,24) in order of label differences 1,2,3. The [three-sixteens proof](https://github.com/mxym/math/blob/0e584ef01cf2eda3db1299099f1fd1d0f6d668fb/research/theory-2026-12-13/sidon12-type-II-no-three-sixteens/README.md) excludes the first possibility.

* Sizes 16,8,8,8: excluded in [the sixteen-cell proof](https://github.com/mxym/math/blob/3e83016e63ed0cbd729c3ad8c071afa93b72eeae/research/theory-2026-12-13/sidon12-type-II-no-sixteen/README.md) independently of this dichotomy.
* Sizes 12,12,8,8: [the double-twelve proof](https://github.com/mxym/math/blob/3e237370e330c18323f1b2a62d64a5d80d8198db/research/theory-2026-12-13/sidon12-type-II-double-twelve-no-twenty-four/README.md) excludes the 24 alternative.
* Sizes 4,12,12,12: [the four-peak proof](https://github.com/mxym/math/blob/02d61e209aef9a920e6c9f14cac26f8b80b69af5/research/theory-2026-12-13/sidon12-type-II-four-peak-frame/README.md) reduces the 24 alternative to the frame c=1, frame parameter 2, with N the four. We exclude precisely this remaining pattern below.

## 2. The 64 magnitude systems

For the rest of the proof we need only ordinary sums Fᵢ(t) on the four lists in K, with the principal values (12,4,12,12). The projection retains multiplicities. Write qᵢ=Fᵢ/4 modulo two, **including the principal position**. Use coordinates (x,y,z,u,l,w) of bit values 1,2,4,8,16,32 for a frequency t; here z is the third coordinate, not the name for the last unit in the previous proof. Let v=(x,y,z,u) be the four low bits. In the preceding frame α(v)=x. The four-list N is an affine plane in physical direction J whose annihilator is x=l=0. We may put it through the origin, so F_N=4q_N. By the four-peak proof,

    q_N=(1+x)(1+l),    q_H=q_N+A,    q_C=q_N+R,    q_D=q_N+A+R,
    A(v)=xy+zu+a·v,                 R(v)=yu+r·v.

Here a,r are new four-bit coefficient masks. No constants are missing since every qᵢ(0)=1. In four variables A,R,A+R have weights 10,8,10. The corresponding six-variable q_H,q_C,q_D have weights 40,32,40; by equation (1) of the four-peak proof each of A,R,A+R therefore has weight four on x=0. These counts give precisely the following distributions of the pair (A,R):

          00  10  01  11
    x=0    2   2   2   2
    x=1    0   4   2   2

Write e for the unique nonzero v with (A,R)=00. To reduce the coefficient scan, balance on x=0 requires a_y=1 and r_z=1: otherwise a nonsingular two-variable quadratic would have to be balanced. For A+R the quadratic term there is (y+z)u, so its linear part must be nonzero on the radical direction y=z=1,u=0, or r_y=1+a_z. Finally the sign sum of A on the full four-space is 4 times (−1) to the exponent a_x a_y+a_z a_u, by the two hyperbolic pairs. Weight ten gives a_x=1+a_z a_u. Thus only four bits a_z,a_u,r_x,r_u are free. Of their sixteen combinations, the table leaves the following triples (a,r,e) in decimal:

    (3,6,8)   (3,15,14)  (11,14,12)  (11,7,10)
    (7,4,8)   (7,12,12)  (14,5,14)   (14,13,10).

Let Y be the twelve with the unique projected coincidence, either H or D. The peaks are ordinary magnitudes eight. There are two blocks of two peak positions, (v,l,w) with v=0 or e, l=1, w free. In each block Y has one peak and C the other; choose the w bit for Y independently in each block. The other twelve has none. Thus there are 8·2·2²=64 systems. At every nonprincipal position the magnitudes are four for qᵢ=1, eight for a prescribed peak, zero otherwise. These prescriptions follow from the preceding proof, not from a trial placement of physical points.

## 3. Normalizing the signs

Set mᵢ(t)=|Fᵢ(t)|/4 and write Fᵢ=4mᵢ(−1)^{bᵢ}, setting the bits at zero entries and the principal entry to zero. N has all signs positive on its support, fixed as above. For the other three lists there are 113 sign bits: 39+31+39 odd nonprincipal entries and four peaks.

An affine map from the two-bit label plane to K gives four shifts whose XOR is zero, with any three freely prescribable. Translating the lists by these shifts multiplies their spectra by the corresponding characters, and at any t permutes the full label transforms up to sign. In both label pairs of a given difference d, the shift of their sum is the same. Hence every histogram test below is invariant under this simultaneous operation. The shifts also preserve the ordinary parities, magnitudes, and coincidences.

In the forward computation first put N through the origin. On each of H,D choose six independent nonzero supported frequencies in increasing order, verified to exist in every system. There is a unique shift of that list setting the six signs positive: the six evaluations are an invertible linear system. The three prescriptions on N,H,D have a simultaneous extension, with C shifted by their XOR; no sign of C is fixed by decree. In the reverse computation use N,C,D instead and decreasing frequency order, transporting H. Neither computation independently translates all four lists.

## 4. Linear necessary equations

All sign equations below are binary. For a restricted sum of signed magnitudes to vanish modulo four it is necessary and sufficient that the unsigned sum be even and that the sum of the signs bᵢ at odd magnitudes equal half the unsigned sum modulo two. The sign variables are the exponents, not the values ±1.

**List constraints.** For every physical point s, the sum over t of mᵢ(t)(−1)^{bᵢ(t)}χ_t(s) is sixteen times its multiplicity by Walsh inversion, with χ_t(s)=(−1)^{t·s}. For each mask of at most two bits, sum just over t containing the mask. The resulting signed sum at s=0 is divisible by four: take differences in the indicated coordinate directions at zero in the original formula and divide by two for each direction. This includes the empty mask, for which the principal contribution is three on each twelve. We impose the resulting mod-four equations.

**Peak triangles.** At a peak t of a twelve, multiplying its evaluation vector by the majority sign σ=(−1)^{bᵢ(t)} leaves just two negative indices. Hence |σFᵢ(t+v)−Fᵢ(v)|≤4 for every v, with indices counted even in a repeated list. If v,t+v are nonzero and supported, both magnitudes are at least four. Therefore bᵢ(t)+bᵢ(v)+bᵢ(t+v)=0.

**Label signs.** At a nonprincipal position with four magnitudes four the sum of the four sign bits is one. Otherwise the signs form a label character up to overall sign, giving a full magnitude sixteen, contrary to the ordinary bound eight in [the positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). The remaining nonprincipal positions have either one peak and nothing else or exactly two magnitudes four.

**Cross constraints.** Let P_d(s) count unordered pairs of distinct indices with nonzero label difference d and physical difference s in K. By the positive-chart parity support K these counts are even, including at s=0. Each direction has only eight lifts before projection, so P_d(s) belongs to {0,2,4,6,8}. Use the two unordered pairs (0,d),(j,k) of labels for this d. Then

    64 P_d(s) = ∑ₜ [F₀(t)F_d(t)+Fⱼ(t)Fₖ(t)] χ_t(s).

The principal term is 12·4+12·12=192 for every d. The four-four positions cancel by the sign equation; lone peaks contribute zero. Let f_d consist of positions with exactly two magnitudes four at labels p,q with p XOR q=d. Their sizes are 16,16,24 by the table in §2. Thus

    4 P_d(s) = 12 + ∑_{t∈f_d} (−1)^{bₚ(t)+b_q(t)} χ_t(s).                 (1)

This must be divisible by eight. As above, the signed restricted sums for masks of size zero or one must vanish modulo four. For the empty mask the extra 12 is a multiple of four, and for singletons it is absent. The test is linear in the same sign variables on all three supports.

For clarity, the two choices of six-frequency normalizations also give equivalent **relaxed** linear systems before the nonlinear tests. With N fixed through zero, use zero shift there, freely shift two other cells and transport the last. This is a twelve-bit action, free since each twelve has spanning support. The peak and four-sign equations are invariant by linearity and zero total shift. In a list restriction a shift changes the signed sum by twice a sum on an additional affine hyperplane. The parity on that intersection is zero: qᵢ has degree at most two and the dimension, when nonempty, is at least three. For a cross restriction the same argument uses degree at most three for the indicator of f_d (a function of four low bits of even weight), on dimension at least four. Indeed every polynomial of degree below the dimension sums to zero modulo two on an affine space. Thus each normalization picks one point from each orbit and the exact cross tests are invariant. There is no need for the ordinal of a sign assignment to agree between programs.

## 5. Exact simultaneous test

Each of the 64 systems has these dimensions, in forward order:

    after the two six-frequency choices    101
    after list constraints                   38
    after peak triangles                     22
    after label signs                        19
    after cross constraints                  14

The forward computation tests (1) on the **same assignment** for d=1,2,3, requiring every value to be 0,8,16,24 or 32. Counts in fixed testing order are

    initial                   64·2¹⁴ = 1,048,576
    passes d=1                           655,360
    passes d=1,2                         262,144
    passes d=1,2,3                             0.

The third simultaneous cross test eliminates every remaining assignment. The optional final ordinary list reconstruction receives **no input**. No failed reconstruction or further W-lift test is used.

The reverse computation reconstructs all 64 systems independently by scanning 16² coefficient pairs against the distribution table. It reverses pivot direction, changes variable and constraint order, uses the other normalization, and forms the actual four spectra at every assignment. It transforms the unscaled products in all three lanes and tests all entries for membership in {0,128,256,384,512}, without stopping at the first failing lane. The histogram by bit mask of passed lanes (bit d−1 for difference d) is

    mask          0       1       2       3   4       5       6   7
    count         0  131072  131072  262144   0  262144  262144   0.

In particular the third lane can pass, but never with both others. All 64 keys are compared individually by their three cumulative counts; the two eliminations agree. The remaining four-peak frame is impossible, completing the Type II exclusion within the hypotheses of §1.

## 6. Reproduction and controls

On x86 with population count, Python 3.10+ and g++ supporting 128-bit integers, with assertions enabled, run:

    python3 -BS replay.py

The driver checks SHA256SUMS, compiles and runs in a fresh directory, and compares each log byte for byte and each exit code to zero.

* generate.py emits in generate.log one header (a,r,e,Y,w₀,wₑ), four rows of two 64-bit masks for nonprincipal magnitudes four and eight, then fifteen rows of four negative masks giving one particular solution and a basis of fourteen homogeneous solutions. Bit t denotes the actual frequency. Assertions on extra properties of the eight coefficient pairs are diagnostics, not pruning.
* physical.cpp reads this stream and uses Gray order and bit counts for (1). After the zero-based ordinal and six-key fields in each done line come the three cumulative lane counts and four unused list-stage counts. reverse.cpp reads no data and reports each eight-bin histogram.
* controls.py compares the two logs by key. In the first system the basis masks 0,16,144 give pass masks 6,3,2 by literal character sums of unscaled products. These are local checks, not realized lifts. A separate test takes actual lists: N={0,1,2,3}, H the translates of N by 0,4,8, C its translates by 0,8,16, and D the translates of {0,1,4,5} by 0,8,32, with addition by XOR. For d=1 the 192 actual pairs agree pointwise with the product formula and obey the required single-lane bounds. These lists are not claimed to satisfy the other hypotheses.

Reproduction archive: `sidon12-type-II-excluded.zip`, SHA-256 `d4e9f6a7df6fcb201f939ef95d6e064e4efed07456ea129f90da038a142b3588`.
