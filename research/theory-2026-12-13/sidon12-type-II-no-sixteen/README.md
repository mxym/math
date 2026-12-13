# Type II has no sixteen-cell

Assume a size-76 binary Sidon set in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at its nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. **Type II cannot have physical sizes 16,8,8,8.** We do not address its profiles 12,12,8,8 and 4,12,12,12 here. This does not give a new overall upper bound.

## 1. Frames and input

The [Type II two-plane reduction](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md) gives the six simultaneous frames (c,a), now using a for the separate four-bit parameter 0,1,2. Write H,N,C,D as 0,1,2,3 in the two-bit label plane. Use d for the label of the sixteen. At c=0 use all three a and all four d. At c=1:

* a=0 requires d=1 by §3 of the reduction: N cannot have eight entries.
* a=1 allows all four d at this stage.
* a=2 requires d=0 or 3 by §2: H,D cannot both be eights.

Thus there are 19 positions, including all permitted by §7 of the reduction. In each position use the [eight-list dictionary](https://github.com/mxym/math/blob/b1e95d1d2520b134d0185f9c2e0b1f69cc107c04/research/theory-2026-12-13/sidon12-type-II-eight-dictionary/README.md) at the three labels d XOR i, for i=1,2,3 in order. This dictionary includes repeats, all possible single-cell marked peak sets and the actual frame moment in the common six-dimensional space K. It uses the ranks two, four and six separately. The dictionary files are included unchanged; in particular the regenerated input is:

    b4ccaf67e493d4a476bd69027f3284bc2c69113d017a39514514adc86dce01be  chart.hpp
    4f25ea2fa7a52b4e82e7fd7ab05f7898ae63d020a2e2014604428e54c08c4e59  pilot.cpp
    f22f289476edcb0a138e2476ef3fd8d1ab4584ab0aaeaac4ccfe97ba17070e85  pilot.log

For each index-list the signs from the marked character ξ of W are combined into sign-mask:peak-mask entries. These masks are tested only for existence of a simultaneous choice on the three eights with pairwise disjoint marked peaks, peaks meaning magnitude eight. Such disjointness is necessary by [the two-partition theorem, §1](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md) in the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). We never hypothesize that these masks are sufficient for a lift.

Use computational labels 0,1,2,3 after subtracting d. Write V for the unknown ordinary (unmarked) Walsh sum of the sixteen and Fᵢ for the ordinary sums of the three eights. The three eight-lists may all be put in their dictionary translations at once: there is a unique affine map from the label plane to K with any prescribed values on 1,2,3, since those labels are an affine basis. Its value at 0 is their XOR. Adding this map translates each cell, preserves peak locations, and shifts both pairs of lists of a fixed label difference by the same amount in their cross histograms. In the full ordinary transform it permutes label frequencies up to signs. The sixteen is sought with **all** possible signs in these new coordinates; no constraint is placed on its translation.

## 2. Necessary constraints and the three cross histograms

These arguments reuse the Walsh method of [the Type I sixteen proof](https://github.com/mxym/math/blob/7237e9652988783c4aedfa0d4dd2bd7654dd584b/research/theory-2026-12-13/sidon12-size76-40-type-I-no-sixteen/README.md), not its geometric input. We specify the hypotheses again. Use sums without normalization, χ_t(x)=(−1)^t(x). In the positive chart the projection to X/W is written K plus the label plane. The following counts concern **unordered pairs of different indices** in the 40-list, including equal projected points.

* For label difference zero, at x=0 in K the count ρ is 1 or 3 by §1 of the positive chart. For every nonzero x the count is 1,3 or 5 by the [five-pair bound](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md).
* For each nonzero label difference and every x in K (also zero) the count is in {0,2,4,6,8}. Indeed the parity support is K by §2 of the positive chart. Each projected direction has only eight true lifts, all pair sums being distinct before projection.
* The full ordinary sum has nonprincipal magnitude zero or eight, and cell sums of vectors vanish so the coefficients are divisible by four. Thus for every nonzero t and every label frequency e,

      V(t) + ∑ᵢ χ_e(i) Fᵢ(t) ∈ {0,8,−8}.                              (1)

  At t=0 the sizes give 40 for e=0 and 8 otherwise. At t≠0, squaring (1) and averaging over e gives V²+∑ Fᵢ²≤64.

Form every ordered triple from §1. Require the three known internal pair counts already to fit the upper limits 3 and 5, require disjoint marked peaks as above, and forbid an ordinary nonprincipal peak of magnitude eight at any nonzero value of another input. If there is an input peak at nonzero t, then V(t)=0. Otherwise let j be the number of magnitude-four inputs there. For j=0 the options for V are 0,±8. For j=1 they are ±4, for j=2 only zero, and for j=3 just the sign of magnitude four making the product of all four signs negative. Indeed these are exactly the five-value trials in (1); with four magnitudes four, positive sign product would give a label character up to overall sign and hence magnitude sixteen at one extension.

Write A for the nonprincipal positions requiring magnitude four in V, G for a proposed subset of the blank positions (j=0 and no peak) where V has magnitude eight. For any i=1,2,3 and the remaining two indices j,k, the cross histogram at label difference i has transform

    V Fᵢ + Fⱼ Fₖ = 16 Eᵢ.                                            (2)

Its two terms come from the disjoint label pairs (0,i),(j,k), each unordered pair counted once. Here Eᵢ(0)=(16·8+8·8)/16=12. At t≠0, Eᵢ is nonzero only if i alone has magnitude four or j,k alone have magnitude four. In the former case it is the product of the signs of V and Fᵢ, in the latter of Fⱼ and Fₖ. The three-input case cancels by the forced sign; blank positions and input peaks give zero. Thus the three sets of free V bits in these tests are disjoint. For **each** i we take exactly those assignments on its free set for which

    (12+∑_{t≠0} Eᵢ(t) χ_t(x))/4 ∈ {0,2,4,6,8}       for every x in K.

The divisor is from 16/64. The Cartesian product of the surviving choices with the fixed signs fills A without contradiction or missing choices. The peak signs on G are still free. This reasoning used neither a Type I frame nor a Type I polar rank.

## 3. Internal pairs and final inverse

Let P(x) count internal pairs of the sixteen alone at x. Write Ĥ(x)=∑_{t∈H}χ_t(x) for an arbitrary frequency subset H. Squaring V, inverting, removing sixteen diagonal contributions, and dividing by two gives

    128 P(x) = 256 + 16 Â(x) + 64 Ĝ(x) − 1024 [x=0].                  (3)

We require P(x)≥0 and the combined counts in §2. In particular r=P(0) comes from one of the two possibilities for ρ. With h=|G|,

    h = 12+2r−|A|/4,         P(x) = (16+Â(x)+4h)/8 − |{t∈G:t(x)=1}|  (x≠0).

The indicated quotient is taken **as a whole**. One cannot in general divide Â by eight and h by two separately as integers. An inexact whole quotient discards the candidate; for the other possible total ρ, h changes by four and integrality is identical. At the six physical basis vectors the oddness of the combined count prescribes each bit of the XOR of G. The accelerated implementation enumerates all h-subsets with this XOR by choosing elements in increasing order and forcing the last one. For h=0 it checks that the required XOR vanishes. It then checks all 63 nonzero x, not only the basis.

For any support passing (3), use all surviving assignments ε on A and all 2^h assignments on G. A true list needs

    16 + 4∑_{t∈A} ε_t χ_t(x) + 8∑_{t∈G} ε_t χ_t(x) ∈ 64·ℤ_{≥0}     for every x.   (4)

Division by 64 would give exactly the multiplicity at x. Each trial stops at the first failing x. **No assignment passes**. We have not required marks on the sixteen or reconstructed W bits, so the result excludes the position already at the projected level.

## 4. Coverage and checks

Columns after (c,a,d) are ordered raw triples, triples passing all input constraints, triples with all three cross tests feasible, supported trials from (3), assignments in (4), and passes. Counts include search multiplicities, not isomorphism classes.

    c a d      raw   input   cross   supports   signs    passes
    0 0 0   394200     936       0        0         0     0
    0 0 1    17520    9016     624      432   1585152     0
    0 0 2   108000    4472     824      384   9486336     0
    0 0 3   657000     528       0        0         0     0
    0 1 0   657000     872       0        0         0     0
    0 1 1    17520    8440     592      432   1585152     0
    0 1 2   108000    4024     760      384   9486336     0
    0 1 3   394200     592       0        0         0     0
    0 2 0   554400     544       0        0         0     0
    0 2 1    14784    4540     360      256   1055744     0
    0 2 2    86400    2616     524      208   4751360     0
    0 2 3   415800     264       0        0         0     0
    1 0 1   332880     768       0        0         0     0
    1 1 0  2696328      64       0        0         0     0
    1 1 1    61560     288       0        0         0     0
    1 1 2   332880     640       0        0         0     0
    1 1 3   354780      32       0        0         0     0
    1 2 0   394200     112       0        0         0     0
    1 2 3   328500     112       0        0         0     0
    total  7925952   38860    3684     2096  27950080     0

The intermediate totals are 5,309,136 after the coincidence budget, 46,040 after the ordinary peak test, and 42,756 after the marked peak test before the nonzero internal capacity bound. The 2,096 supported trials give 1,746,880 assignments on A before the peak signs. In particular no c=1 position survives even the cross tests; the six controls below all have c=0.

Run with assertions enabled, Python 3.10+ and g++ on an x86 host supporting population count:

    python3 -BS replay.py

The driver verifies the source and log hashes and runs all seven stages in a new temporary directory, matching each output and exit code.

* pilot.cpp and check.py regenerate and independently check the dictionary. coarse.cpp uses chart.hpp to regenerate the triples and filter them. support.cpp reads coarse.log, enumerates the cross-compatible signs by bit counts and applies the XOR version of (3). invert.cpp tests (4) in increasing order of x.
* direct.cpp needs only pilot.log. It forms the three ordinary transforms from the actual entries, tries all five values in (1), checks (2) using the unscaled products and inverse numerators 0,128,256,384,512, and enumerates **every subset of the blank set** for (3) without any XOR prescreen. It then transforms separate signed contributions and combines them to test (4) in decreasing order of x. The two implementations read the same single-cell data, not each other's survivors.
* In both support logs, a support line starts with c,a,d, three zero-based list indices for labels d XOR 1,2,3 respectively, r, mask A, mask G, and the forced negative mask on A. Then for each of the three free sets come its number of passing sign assignments and all their negative V masks. Bit t corresponds to frequency t. These are ordinary signs, not the dictionary ξ signs.
* compare.py compares the complete multisets including all three sign lists (ignoring enumeration order), the 19 frame keys, and counts. On one trial for each of the six positions with supports it uses the literal lists and mark choices to verify the input peaks, all label extensions and both histogram equations. One choice of signs is given for each, with the first failing x and numerator in (4). These are positive controls through (3), not physical sixteen-lists.
* A separate local inverse control has an **odd** h. Take S to consist of 0, the six unit vectors and their sum; take T to be the kernel of the map taking the units in order to the three-bit vectors 1,2,3,4,5,6. The list S followed by T contains zero twice and has |A|=28, h=7, r=1. The checker reconstructs all its pair counts and multiplicities directly using (3) and (4). This tests the combined normalization, not extension to a full chart.

Reconstruct the 569,600-byte archive from the four parts in this directory:

```sh
cat sidon12-size76-40-type-II-no-sixteen.zip.part0[0-3] > sidon12-size76-40-type-II-no-sixteen.zip
printf '%s  %s\n' cf5166f8fcb2977f5b4c4e055976c339d08e63617e48c612bf1831257f18b3af sidon12-size76-40-type-II-no-sixteen.zip | sha256sum -c -
mkdir replay
unzip -q sidon12-size76-40-type-II-no-sixteen.zip -d replay
cd replay
python3 -BS replay.py
```
