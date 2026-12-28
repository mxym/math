# An integer inventory gap excludes S=4, E=0, Z=6 in both fourth-entry supports

Zhang, Yongxian

Assume the rank-38 fourth entry, with genuine 125 and 230; this argument does **not** assume presence or absence of 228. Write S for the count of nonliteral native 123s, E for the count of these with a positive edge, and Z for the surplus native 339s beyond their distinct S+E negative-edge invoices. Use the [existing native inventory](https://github.com/mxym/math/commit/3a7cc610e9915464df20788277c65af3c566cb40) and put W=C028/2−6S+E, the number of unoriented genuine *native* 028 lines. F=G014/2 counts all unoriented Fano lines, not only native ones. In particular **W−F is an integer**, even though both original-chart formulas have a factor 1/2.

Here is the only extra geometric row needed. With G actual grids, d(T) their incidence on each triangle, K=Σd(T)², and H the number of triangles with d≥4, the [unconditional grid catalogue](https://github.com/mxym/math/commit/d9d80df6a2b74f3a3f3aa1db09361df83ea85cdc) gives K≤787+3H. Let g=G121=2Σm_e as usual, and B the total number of triangular prisms that do not complete to grids. A high triangle contains physical edges of two kinds. A nondouble edge (m_e<2) can be used in at most one triangle, by λ=1; the whole graph has at most (2772−g)/2 of them. For a double edge in a high triangle, let b count its prisms as a rung: 6−b is a sum of cycle half-lengths at least two in the two-wing matching on twelve ports, so b∈{0,1,2,3,4,6}. Each grid on the edge triangle accounts for exactly one of these b prisms. The [exact-b4 and b6 full-completion exclusions](https://github.com/mxym/math/commit/077d5845497e234cc3877dd269130b369e3cdf78), together with the ordinary fact that five grids through the triangle force six, leave b=6,d=4 for such a double edge. Thus it consumes two distinct bad-prism rung incidences. The graph supplies exactly 3B such incidences. Counting the three edges of each high triangle gives 6H≤2772−g+3B. **No exclusion of four partial grids through a six-prism edge is assumed.**

Let I be the independent-positive native unit-339 inventory. The [prism fiber count](https://github.com/mxym/math/commit/3a7cc610e9915464df20788277c65af3c566cb40) yields B≤2I+2E and weighted bad loss b₁+4b₂≤4I+2E: independent-positive images have at most two prisms and other bad images are at most 2E singleton prisms from two-sided nongrid squares. The input row named prism042 was derived using K≤830 and a loss allowance of 4L; write s=prism042−4L for its original-coordinate vector with that loss removed. The literal042 count gives s≥830−K−(b₁+4b₂)+H₃, where H₃≥0. Combining the three inequalities, without adding a second K≤830 debit, gives the single valid row
```
6s − 258 + 3(2772−g) + 42 I + 30 E ≥ 0.
```
Indeed the bound 3(6H) contributes 3·3B≤18I+18E, and 6(b₁+4b₂) contributes 24I+12E. In particular the new row is valid throughout both supports, before imposing S=4, E=0, Z=6.

Conditioning **only** on those three equalities in the original-coordinate price yields
```
322 < 11346354409300563643549552547332804603848996987842195976786981273 /
      35173214180209211669703076365526618723060107971223365880933818
    ≤ W−F
    ≤ 4125253825297455137845568359905252429129728482121321524111145169 /
      12779385862591075429141001786754043193534309864392461754667776 < 323.
```
There is no integer W−F in this interval. This excludes the **whole (S,E,Z)=(4,0,6) slice**: no separate assumptions on the exact 121 count, F, D, I, 230 or 228 are required. It does not exclude all of S=4 or either fourth-entry support.

Run `python -IB verify.py` in the repository, or pass the same five split-checkout inputs and CONWAY_PRIOR value as in the preceding native-excess certificate. It replays both strictly positive linear combinations with exact rationals over all **221 coordinates** (80+56 and 83+53 inequality/equality terms).
