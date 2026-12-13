# Type I cannot have physical sizes 16,8,8,8

Assume a binary Sidon set of size 76 in dimension twelve with affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty, and nonconstant L. We exclude **Type I of the [two-partition theorem](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md) with physical sizes 16,8,8,8**. This leaves Type I with sizes 12,12,8,8 and does not address Type II.

The proof uses actual projected lists for the three eight-cells. Rather than assume a dictionary for the sixteen-cell, we solve for its ordinary Walsh spectrum in the same coordinates. None of the 65,372,160 final spectrum assignments has a nonnegative integral inverse. The counts include multiplicities of the search; they are not isomorphism counts.

## 1. Coordinates and necessary conditions

Write K for the six-space and use the two-bit labels 0,1,2,3. Use label 0 for the sixteen-list; label i=1,2,3 carries an eight-list. Let V(t) denote the unknown ordinary transform of the sixteen-list and Fᵢ(t) the three known ordinary transforms, with t in K*. Here and below ordinary means no signs from the W bits. The marked ξ signs will be used only for the three input cells. Normalize Walsh sums without a factor, writing χ_t(x)=(−1)^t(x).

We use these established conditions.

* The [six common frequency frames](https://github.com/mxym/math/blob/733737ec02c3b57717eadc63a42adb981dd5f959/research/theory-2026-12-13/sidon12-size76-40-type-I-six-frequency-frames/README.md) apply with label 0 distinguished. In the bit coordinates of that proof the low four bits of t are x, the next bit l and the highest w. We have T=16, z=32, p=1+x₁x₂+x₃x₄+lw and L=l+c. We use all six frame rows for **each** c=0,1. The constant specifies |pL|=16,20 respectively. The file frames.in contains the eight masks per frame from that proof, four labels in each l half. The marked parity of each cell is its indicated flat value plus (l+c)p. Its polar gives the actual matrix M in the common K coordinates.
* The [single-cell templates](https://github.com/mxym/math/blob/ad3c0ae0167112baca0612a464de1df012689ac0/research/theory-2026-12-13/sidon12-size76-40-type-I-eight-cell-templates/README.md) give a small list of possible eight-cells up to translation for each fixed M. The marked magnitude-eight positions of different cells are disjoint and lie in the positive locus of p.
* By the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), all lists have zero sum, with repetitions allowed. The total number of unordered pairs projecting to identical K values within cells is one or three. At every nonzero x in K the total internal pair count is odd and [at most five](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md). At each nonzero label difference, the count at each x in K, including x=0, is even and at most eight (there are eight original lifts). All counts are of unordered pairs of different indices.
* Ordinary cell coefficients are divisible by four. The full ordinary transform takes only 0,±8 at nonprincipal frequencies:
  
      V(t) + ∑ᵢ χ_e(i) Fᵢ(t) ∈ {0,8,−8},       (t,e)≠(0,0).        (1)
  
  Here e is a label frequency. In particular V(t)²+∑ Fᵢ(t)²≤64 for t≠0, by orthogonality. At t=0 the sizes themselves give (1) for e≠0.

The three eight-cell translations can be fixed simultaneously: the labels 1,2,3 are an affine basis of the binary label plane. An affine map from that plane to K prescribing their three translations also translates the sixteen-cell by their XOR. There is no constraint on that translation, since we seek **every** V in the resulting coordinates. Such shifts multiply cell transforms by characters without changing individual marked parities or peaks; they permute the full label-frequency tests up to sign, and translate pair histograms at a fixed label difference by a common vector. No remaining relative translation is discarded. In particular the unknown signs of V in (1) are not independently normalized for different label differences.

## 2. Input lists

The generator chart.hpp used by pilot.cpp computes M directly from the polar of the frame parity. At rank four it tries the ten unordered splittings of im M as two planes of the correct tensor, and all three nonzero offsets in K/im M, that is, even the cases that might later fail the T-direction condition. For repeats it takes one six-cap with this M and adds two copies of each possible position in K. The uniqueness up to translation in the single-cell proof is important here. At rank two write N=im M. For each of the seven four-spaces containing N+⟨T⟩ the generator tries one parallel-pair list per displacement in N other than zero, of the prescribed moment; it also tries the plane N with doubles at T and at each of the eight positions outside N+⟨T⟩ in that four-space. These are precisely the input templates covered by the cited proof.

For each eight-list the generator tries all even ξ masks up to overall flip (zero final bit), checking the marked parity at every frequency, and requiring p=1 wherever the marked magnitude is eight. Only the mark and magnitude matter, so complementing the sign row does not lose admissibility, even with repeated entries. Keep the list when any signing passes, and retain **all** such peak sets. The Python check constructs the frame masks independently by the plane equations, rebuilds the projected templates up to translation, and verifies all signing records. It uses agreement of the parities at zero and a basis only after checking the common polar: their difference is affine. Peaks are sign masks equal to the evaluation row or its complement. There are 1,392 list entries and 2,652 sign records for c=0 and 1,330 and 2,618 for c=1.

Form ordered triples in label order. Require at most three projected coincidences, at least one choice of mutually disjoint **marked** peak sets, and no **ordinary** magnitude eight at the same nonprincipal t as a nonzero value in another input cell. These tests are necessary, not sufficient. There is no assumption that the surviving marks extend through W. The coarse totals are:

| c | raw triples | coincidence budget | marked disjointness | ordinary peaks |
|---:|---:|---:|---:|---:|
|0|2,772,480|2,194,608|2,152,004|44,484|
|1|2,419,366|1,242,590|1,236,654|13,508|

The last column has 57,992 triples. The proof kernel direct.cpp rebuilds this last selection from the lists in pilot.log and then applies the five-pair capacity to their internal pairs. It does not use any output of the optional accelerated method below.

## 3. Determining the available amplitudes in V

For each t≠0, try the five values −8,−4,0,4,8 for V(t), testing all four extensions (1). Equivalently:

* If one input already has magnitude eight then V(t)=0.
* Otherwise let j be the number of input magnitudes four. For j=0 there are three choices 0,±8. For j=1 the choices are ±4. For j=2 the only choice is zero. For j=3 there is one forced value ±4, making the product of the four signs negative. Indeed a positive product would give a label character up to overall sign and hence a full magnitude sixteen.

Call the set of required magnitude-four positions C, and the set of optional magnitude-eight positions B. Neither includes the principal coefficient V(0)=16. We will try every subset H of B as the support of the nonprincipal magnitude eights. Here H is **ordinary**, not the marked peak set.

## 4. The three cross histograms use one assignment

For each i let j,k be the other two input labels. At label difference i the two disjoint label pairs are (0,i) and (j,k). The ordinary transform of the cross histogram is

    V Fᵢ + Fⱼ Fₖ = 16 Eᵢ.

The principal value Eᵢ(0)=12 comes from (16·8+8·8)/16. Elsewhere the only nonzero Eᵢ are ±1:

* If just i has magnitude four, Eᵢ is the product of the sign in V and the sign of Fᵢ.
* If just j,k have magnitude four, Eᵢ is the known product of their signs.
* When all three have magnitude four, the forced sign in V makes the two products cancel. Positions in B have all three inputs zero, so even the not-yet-selected values in H play no role.

Thus the three sets of free V bits in these tests are **disjoint**, and their union together with the forced bits is C. The direct kernel enumerates all signs of V on each free set, converting a V sign flip into exactly the corresponding Eᵢ sign flip. A sign mask is kept only if the actual cross counts

    (12 + ∑_{t≠0} Eᵢ(t) χ_t(x))/4

are in {0,2,4,6,8} for all 64 x. This uses the inverse factor 1/64 on 16 Eᵢ. The three resulting sets of choices form a Cartesian product precisely because no free V sign is shared between them. There is one compulsory sign on every three-input position. We take all combinations with those fixed signs.

## 5. Internal pair counts and complete inversion

For a proposed H, the number P₀(x) of unordered pairs of distinct indices within the sixteen-list at direction x is determined without using any signs:

    128 P₀(x) = 256 + 16∑_{t∈C} χ_t(x) + 64∑_{t∈H} χ_t(x) − 1024 [x=0].   (2)

This is Fourier inversion of V², subtracting sixteen diagonal terms at zero and accounting for the two orders of each pair. Require P₀(0)≥0 and the sum with the other three zero counts to be one or three. For every nonzero direction require P₀(x)≥0 and the sum of all four counts to be 1,3 or 5. The direct kernel enumerates **all** subsets H of B for triples with the three cross equations feasible.

For every surviving support, take the Cartesian product of §4, and all 2^|H| sign choices on H. Convert them to one sign ε_t on C∪H. A physical sixteen-list requires for every x

    16 + 4∑_{t∈C} ε_t χ_t(x) + 8∑_{t∈H} ε_t χ_t(x) ∈ 64·ℤ_{≥0}.      (3)

Indeed division by 64 would give the projected multiplicity at x. There is no such assignment.

| c | frame | coarse | input capacities | cross feasible | supported trials | all sign choices | (3) passes |
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|5780|5260|320|264|10,616,832|0|
|0|1|4688|4392|468|292|12,713,984|0|
|0|2|9312|9056|40|16|32,768|0|
|0|3|9312|9056|40|16|32,768|0|
|0|4|7696|7440|32|8|16,384|0|
|0|5|7696|7440|32|8|16,384|0|
|1|0|168|32|0|0|0|0|
|1|1|5784|5560|56|56|41,943,040|0|
|1|2|336|192|0|0|0|0|
|1|3|336|192|0|0|0|0|
|1|4|1608|1536|0|0|0|0|
|1|5|5276|4872|0|0|0|0|

This excludes the stated allocation. In the 660 supported trials the input cells are genuine projected lists, but the unknown cell at that stage is only a proposed squared spectrum.

## 6. Reproduction and second implementation

Run with Python 3 and g++ supporting C++17:

    python3 -BS replay.py

This verifies the manifest, compiles in a fresh temporary directory and matches all seven outputs and exits. The minimal computation is pilot.cpp (input frames.in) and direct.cpp (reads pilot.log). The latter checks (3) literally for all sign choices, without the following shortcuts. In a fit line the first eight numbers are c, frame, the three zero-based within-cell list indices, P₀(0), the 64-bit mask H and the forced negative mask on C. Then come three lengths and lists of negative V masks on the three free sets. All sets use the common frequency-index bits.

A second implementation is included as a cross-check.

* sieve.cpp uses |H| from the zero equation in (2) and the XOR of the members of H from the other equations modulo two (divide the right hand side by 128 first, writing each character sum as |H| minus twice a count). The program verifies the integral divisions it uses. It checks bounds and feasibility of negative signs in each cross histogram modulo eight. Indeed, for support S of nonprincipal Eᵢ and negative subset N, the numerator before division by four is 12+|S|−2|N| at x=0. Subtracting that from the value at x gives −2|Sₓ|+4|Nₓ|, with subscript x selecting t(x)=1. This prescribes |N| modulo four and the XOR of N. A subset recurrence checks possible free signs after removing the fixed negatives. No rows exceed the support guard of 22 positions (the diagnostic records at most 20), and the support equation is tested for the survivors.
* fit.cpp enumerates actual cross-compatible signs. check.py checks the 660 trials from the two methods as multisets, including the sign lists, with differences in iteration order ignored. It also rechecks the single-cell dictionary and 41 coarse positive controls.
* invert.cpp and full.cpp perform the secondary inversion, separating the two initial trials (one for each c, indices 0 and 604 of fit.log) from the other 658. Write D(x)=4+∑_{t∈C} ε_t χ_t(x)+2|H| and let N be the negative subset of H. The left side of (3) divided by four is D(x)−4 wt(N XOR Hₓ). Its divisibility by sixteen prescribes wt(N) modulo four at x=0, and then the XOR of N using the six basis values of x. This only selects a bucket; the code still tests all coordinates for nonnegative integrality. Among 2,144,256 choices on C and 65,372,160 including H, the buckets contain 256,032 assignments, again with no valid inverse. The first and remaining runs are summed and checked by replay.py.

A preliminary diagnostic of the direct implementation allowed negative P₀(0) when the *total* zero count was legal. That relaxation added 48 rows with P₀(0)=−1, all failing (3). The reported program explicitly requires nonnegativity at zero as well as outside zero. No preliminary counts enter the proof.

## Archived verifier

```
cat sidon12-size76-40-type-I-no-sixteen.zip.part00 sidon12-size76-40-type-I-no-sixteen.zip.part01 > sidon12-size76-40-type-I-no-sixteen.zip
printf '%s  %s\n' a997bb4794772dd8a2681ad93dc7d6e319299ea15b1f23465a44777660491215 sidon12-size76-40-type-I-no-sixteen.zip | sha256sum -c
unzip sidon12-size76-40-type-I-no-sixteen.zip -d sidon-no16-replay
cd sidon-no16-replay
sha256sum -c SHA256SUMS
python3 -BS replay.py
```
