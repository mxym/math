# Two intersecting 43-sections at a nine-point solid

Author: Zhang, Yongxian.

## Result and hypotheses

Let X be a 118-point cap in PG(6,3), under these hypotheses:

* Each projective four-space has at most 19 points.
* No projective four-space of width 19 contains a projective solid (dimension three) of width at least nine.

Then for **every** solid J of width nine there exists a hyperplane through J whose width is **not** 1 modulo three. Equivalently, the Gram form S = Σ_{x∈X} xxᵀ over F₃ cannot vanish identically as a quadratic form on the annihilator of such J. In particular **if S=0, all solids have width at most eight**. The proof is a finite enumeration with reproducible source, including its local atlas. No hypothesis about a Hill parent for a 43-section is used.

For example, when S=0 the second hypothesis follows from requiring that all solids inside hyperplanes of width ≥45 have width ≤8: the four hyperplanes through a 19-section have total width 118+3·19=175>4·43, hence one has width ≥44, which becomes ≥46 by the residue. Alternatively the same solid bound and prescribed pencil widths 46,43,43,43 also suffice. The main theorem above uses exactly the two listed hypotheses. It does not eliminate all Gram-zero caps, nor lower the overall 118 upper bound.

A representative of a point has two choices differing by sign, so its outer square is well-defined. For normal n the width is congruent to 118−nᵀSn. A solid of width j≥9 lies on 13 four-spaces all of width ≤18. Their sum 118+12j≤234 gives j≤9.

## The required local pattern

Suppose J has nine points and all 13 hyperplanes through J have width 1 modulo three. Write V=F₃⁴ for the underlying space of J. The quotient by V gives a projective plane PG(2,3), with 13 directions y for four-spaces and 13 lines for hyperplanes. Write the four-space width as 18−d_y. These nonnegative deficits sum to 8; on a ray there are 9−d_y points off J. A line ℓ yields width 45−Σ_{y∈ℓ}d_y, so its deficit is 2+3t_ℓ for a nonnegative integer t_ℓ. Counting over all lines gives Σt_ℓ=2; summing through one y gives 8+3d_y=8+3Σ_{ℓ∋y}t_ℓ. Thus d is the incidence vector of two lines, repetitions allowed.

If distinct, take their intersection y₀. The two unmarked lines through y₀ have ray sizes (7,9,9,9), and each marked one has (7,8,8,8). If repeated, take any point y₀ on that line. Each other line through y₀ has (7,9,9,9); the repeated one has (7,7,7,7). In both cases select two unmarked lines through y₀: we have two 43-sections, called panels, with **the same** J and seven further points D on y₀ in their 16-point intersection. The two remaining lines through y₀ must each have three equal off-axis banks, of sizes (7,9), (8,8) or (9,7) in order. These six banks must supply 48 points.

## Coordinates and solid census

We index V by 27w+9x+3y+r. A bank on a nonzero quotient representative e consists of vectors u+e with u∈V. A set of labels is stored by an 81-bit mask. Use the solid cap

    J₀ = {(1,x,y,x²+y²) : x,y∈F₃}.

The independent program controls.py checks uniqueness for this size, and the full stabilizer. A plane cap has size ≤4: through a selected point there are four lines and a putative five-arc has no tangents, impossible since lines through an external point would then partition five into pairs. Thus any nine-point cap spans its solid and has four independent points. Map them to the four coordinate rays. Excluding their secants, enumerate all five-point additions and check every projective line. All 144 resulting normalized sets are obtained from J₀ by taking an ordered independent four-tuple in J₀ to the coordinate rays with all eight relative signs. The number of maps giving one fixed image is also 144: it counts the projective stabilizer, since the source tuple is recoverable by taking inverse images and the signs are unique up to common scalar.

All 288 linear maps of V preserving the projective solid cap are checked independently. The native generation uses v=(x,y), t∈F₃², MᵀM=qI with q=±1, and ε=±1:

    (w,v,r) ↦ ε(w, Mv+w t, q r+2 tᵀMv+w tᵀt).

The independent check reads the maps themselves, reconstructs each from its basis images, checks it on all labels, and confirms distinctness, bijectivity and the action on J₀.

## One-panel inventory (panels.cpp)

On e,f,e+f,e−f write the banks A,B,C,D of sizes 9,9,9,7. These ray coordinates can be chosen in any order of the first three: PGL₂(3) acts sharply triply transitively on four points, so any permutation of all four is available. Negating a ray representative negates its labels, which does not change the bank class used below.

1. Any one bank forbids pair differences in ±J₀ and affine triples x+y+z=0. Translate a 9-bank to contain 0, then enumerate by increasing labels respecting these tests. For nonzero p on V put m=|J₀∩ker p| and f_A(i)=#{a∈A:p·a=i}. Require m+f_A(i)≤9 for all 40 projective p and all three phases. Each count is a solid section of the four-space. Minimize the translated mask among shifts putting some label at zero, then use the verified 288 maps followed by the same shift normalization. This yields 179,712 origin-containing banks before the solid filter, 17,250 translated representatives after it, and 101 linear orbits.
2. Order A,B,C by orbit index. Fix A to its orbit representative. Shears of e and f give independent translations on A and B. Take B to the minimum under translation and the group preserving A up to translation (restore A by an e-shear). The induced shifts on C and D cause no restriction, since those banks are not subsequently fixed by shear. This leaves 532,143 ordered prefix pairs.
3. Require C disjoint from A+B and D disjoint from A−B. To enumerate all C in allowed classes, for each origin-containing translation representative C₀ intersect the allowed pool shifted by −c for each c∈C₀; this gives every possible translating label. For c∈C,d∈D also forbid −c−d∈A and d−c∈B. The recursive D search uses the same within-bank conditions as in step 1. In room, partition an available pool into greedy cliques of the forbidden-difference graph. At most one label of each clique is usable; if too few cliques are formed we may discard that branch.
4. A four-space in the panel not containing J has a normal with p≠0 on V and two phases i,j. Its width is

       m+f_A(i)+f_B(j)+f_C(i+j)+f_D(i−j).

   Check all 360. Reject sizes above 19, and if any m+f term is nine require size ≤18 since this would be a nine-point solid inside the four-space. The same checks on partial sums are safe as counts can only increase. For every size 19 and another normal with independent p components, the four widths on their dual line sum to 43+3s, where s is the size of their solid intersection. Reject sums ≥70. (For proportional p components their common solid is in a four-space through J and was covered by the m+f check.) All these tests are necessary; no sufficiency is assumed.

The local run considers 171,187,587 C placements, reduces to 27,390 before the partial-width test, and inspects 926,858 complete seven-label tails. Of these, 336,179 reach the dual-line tests. The output has 267,872 retained presentations, including 3,738 with no 19-cut. Presentations are not claimed to be pairwise inequivalent.

## Aligning two panels (couple.cpp)

Write d=e−f for the axis ray y₀. Viewed as a triple on e+k d, k=0,1,2, the first panel reads (A,−C,B). Neither panel can be independently reidentified on the axis after a common coordinate choice. We use the following exact gluing rule.

* An identification preserving J on the common intersection may be scaled to d↦d+t, with x↦Mx on V, where M is one of the 288 linear maps. Thus D↦MD+t. Choose the least translation-normalized D mask over all M. The routine tocanon enumerates **all** maps into this fixed D: the image of one label must be one of the seven target labels, determining t. Transport the triple by taking its kth bank to M times the bank plus k t.
* With V and d fixed pointwise, there remains e↦±e+j d+u. This cyclically shifts the triple, or reverses its indices while negating all labels and allows cyclic shifts, and gives one common translation of the three banks. Function choose minimizes over these options with one point in the first bank at label 0. The second panel has its own free generator g and can be normalized in this way independently. Indeed (V,d,e,g) is a full basis after fixing a basis of V.
* Each panel therefore has a set of normalized triples from all maps to canonical D. These are its orbit under the remaining common-axis stabilizer modulo the pointwise freedoms. Identical minima are checked to have identical sets, and distinct orbits are checked disjoint. Exchange panels so the smaller minimum is on the left, with equality allowed. Apply one common axis map to attain the left minimum, and **retain every option** for the right orbit. Swaps of the two leftover lines, or signs on their representatives, do not change the allowed ordered size list.

There are 12,986 D masks before axis reduction, 186 resulting groups, 232,183 left triples and 301,059 right options. The resulting 548,311,510 alignments include self-pairs and retain the relative maps.

## Six remaining banks

Now A_i and B_j denote the two aligned triples on e+i d and g+j d, respectively. Label pools C_k on e+g+k d and Z_k on e−g+k d exclude every A_i+B_j with i+j=k and A_i−B_j with i−j=k, respectively. All subscripts are modulo three.

Each pool must have capacity at least seven. The minima over each triple of pools must sum to at least 16; we check first by cardinality, then with forbidden-difference clique capacities capped at nine. For survivors partition the union of the six pools (with their ray labels kept) into greedy conflict cliques. The physical conflicts are:

* within a pool, a difference in ±J₀;
* within either triple, for x at i and y at j>i, a difference y−x in (j−i)D;
* between x∈C_i and y∈Z_j, either −x−y∈A_{−i−j} or y−x∈B_{j−i}.

These follow by taking the other two points on the joining line in seven coordinates. Each clique is built by intersecting the conflict neighborhoods of all its members, so any valid choice contributes at most one vertex per clique. **Every surviving alignment needs 48 vertices, but every such cover has fewer than 48 parts.** The fallback per-bank exact recursion therefore has no input. No clique count is used as an attained independent-set size.

Across all groups the successive counts (raw, cardinalities, individual capacity ≥7, sum of capped minima ≥16, cover ≥48, open) are:

    548311510 293736743 13808824 10179929 0 0

This contradicts the required pair of panels, proving the stated result.

## Reproduction

Use Python 3 with assertions enabled and, for native replay, GNU C++17 with unsigned 128-bit integers and POPCNT (on other platforms drop -mpopcnt where needed). Run from the extracted directory.

    python3 -B -S verify.py
    python3 -B -S verify.py --sample
    python3 -B -S verify.py --full

The first verifies file hashes, both receipts, all 186 full group counts and the separate coordinate controls. The second regenerates the entire 28,395,420-byte panel atlas from scratch, checks its SHA-256, reconstructs the axis reductions and replays a deterministic 194,416-pair sample in all groups. The last does both and also replays all 548,311,510 pair checks, requiring byte-for-byte agreement. No external atlas files or private paths are used. The atlas itself is reproducible, not included.

In joint.log a DONE row gives group index, D, number of left orbits, number of right options, then the six successive counts above. The sample stores one or two physical controls per group, 202 total. The independent Python check constructs all 70 fixed points and verifies the cap condition, recomputes the six pools from lines in PG(6,3), and forms the conflict cliques by direct collinearity against the 70 points. A real one-point extension to 71 is also checked as a positive control. These are local controls, not examples of 118-caps. Neither the sample nor a receipt-only check is presented as an independent implementation of the entire exhaustive join.
