# Rank census and unavoidable quadratic null vector for a width-46 section

Author: Zhang, Yongxian.

## What is local, and what is conditional

The local census is on a 46-cap H of PG(5,3) with no nine-point solid and no four-space of size at least twenty, with a distinguished four-space cut of size nineteen. In the standard punctured Hill coordinates described below, it gives the ranks of the linear and quadratic evaluation rows of **all** its true 19-cut normals. Linear rank can be 4, 5 or 6; quadratic rank is never 21. A nonzero quadratic in the kernel exists for a structural reason, not just in the recorded examples.

There is a conditional application in PG(6,3) at size 118. It additionally assumes that for **every** true 19-cut of this fixed H the four hyperplane widths are 46,43,43,43. Having merely one such pencil is insufficient. In particular the earlier restrictions on marked width-44 members do **not** give this hypothesis; the two patterns with an unmarked width-44 member are not addressed here. No existence or nonexistence of a 118-cap, or new ambient bound, is asserted.

## Physical domain

For the local chart transfer use only the punctured single-section statements of *Common-cut entry and the middle reduction* in mxym/math add49445486c2b428dcb3683525174fd72d747e7 (component SHA256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9). The 19-cut, without a nine-solid, is carried to one of the two 20-lists K with the **first** direction q removed. The absence of a twenty-cut in H is needed for the punctured classifier. The exterior bank of each 44-subset retaining this cut belongs to a signed translate of its chart's 36-list A. Changing one point at a time, two consecutive 25-label lists share 24 labels, whereas distinct signed translates overlap by at most 20 in Δ and 10 in Γ. Thus all 27 exterior labels belong to a single such translate. Absorb that translate and sign in the transverse generator. The local result may instead be read directly for the following two explicit chart domains without this input.

Take the Hill list of normal.py, with ten supports of size three and the normalized full-support vectors with an even number of entries equal to 1. For Δ and Γ (g=0,1), use normals 000001 and 000111. Remove the first nonzero coordinate position of the normal after normalizing its evaluation to one off the kernel, and normalize projectively after restriction to the kernel. These yield K and A in sorted five-trit lexicographic order. The chart's full 56-list B consists of (k,0) for k in K and (a,1) for a in A. Its 364 normalized hyperplanes have widths 11 and 20, with 308 of width 20. Two distinct normals meet B in at most eight points, as checked for every pair. Thus all 46-subsets of B inherit the cap and solid bounds.

Let L be the ten omitted points: (q,0) and nine affine points (A_i,1), given by a 36-bit mask r with bits numbered from zero. The candidate H is B minus L, **not** H with q restored. Each of the 198 width-20 normals not containing q must hit at least one bit of r. Other normals automatically comply. This is necessary and sufficient for no twenty-cut. For the 308 original width-20 normals, exactly one hit in L gives a true 19-cut, two a true 18-cut; no other original normal can give either size.

The reported reduction is by the specific checked group used here, not by all projective isomorphisms. The program constructs invertible additive maps M of five-space, verifies the generating coordinate steps on every point, and requires preservation of K projectively and q projectively. It verifies an actual shift t with MA+t=A for each permutation used. The map (x,s)↦(Mx+st,s) realizes it in six coordinates. The list of 8 or 36 distinct permutations includes the identity and is closed under composition. Both rank statistics are invariant: normals transform contragrediently, linear and homogeneous quadratic polynomials change basis invertibly, and individual projective rescaling is harmless. Different choices of distinguished cut or reference chart can count the same unflagged H more than once.

## Rank computation

The rows at p are p itself and the 21 products p_i p_j, j≤i. In census.cpp the recursion chooses an unhit required cut, branches on the first eventual selected point of its available part, and forbids all earlier choices on subsequent branches. If none is required it uses the whole available list. Thus every satisfying mask occurs once. The code takes only the integer-minimum image mask in each group orbit, records its orbit length by dividing by the number of stabilizers, and requires the weighted total to equal the raw count. Ternary row entries one and two are stored in disjoint bit sets. Swap these to normalize a pivot of two. In subtracting (s,t) from (x,y), a one comes from the three pairs (2,1),(1,0),(0,2), and a two from (1,2),(2,0),(0,1). This is the bit elimination in M::add.

| Linear | Quadratic | Δ representatives | Δ raw | Γ representatives | Γ raw |
|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 10 | 72 | 2 | 72 |
| 5 | 10 | 0 | 0 | 1 | 6 |
| 5 | 11 | 6 | 48 | 0 | 0 |
| 5 | 14 | 1 | 2 | 2 | 2 |
| 6 | 12 | 49 | 392 | 11 | 396 |
| 6 | 13 | 208 | 1,664 | 44 | 1,560 |
| 6 | 14 | 827 | 6,596 | 200 | 7,182 |
| 6 | 15 | 3,314 | 26,364 | 734 | 25,998 |
| 6 | 16 | 14,786 | 118,116 | 3,263 | 117,300 |
| 6 | 17 | 48,941 | 391,392 | 10,897 | 391,950 |
| 6 | 18 | 114,945 | 919,194 | 25,585 | 920,331 |
| 6 | 19 | 231,509 | 1,851,548 | 51,597 | 1,856,657 |
| 6 | 20 | 454,919 | 3,638,376 | 101,527 | 3,653,286 |
| Total | | 869,515 | 6,953,764 | 193,863 | 6,974,740 |

Quadratic rank 20 accounts for 556,446 representatives. The remaining 506,932 have a quadratic kernel of dimension at least two, including all 22 representatives with deficient linear rank. Those 22 are **not** the whole quadratic tail. Each representative has between 8 and 31 true 19-cuts and at least 25 true 18-cuts. The two original zero-exit ledgers are rank-0-0.log and rank-1-0.log; the final zero specifies no forced pilot prefix.

## Independent low-rank and nonzero-form checks

The distinguished normal is (0,0,0,0,0,1). Every nonzero vector annihilating all 19-cut normals is therefore projectively represented by (v,0), for one of the 121 normalized five-vectors v. To recover every deficient mask, recover.cpp splits the sorted nine selected affine indices into the first four, joined with q, and the last five. Only pairs with the largest first index below the smallest second index are joined, giving each of the 94,143,280 nine-subsets exactly once in each chart, without using the original recursive cut solver. Store the bits of normals hit at least once and at least twice separately in each half. The union of the first masks must be all 308 normals. XOR of the first masks minus the twice-hit masks is exactly the list of true 19-cuts. Intersect their 121-bit annihilator lists; retaining a mask requires at least one common v. Each physical mask is counted once, and separately the number of pairs (mask,v) includes **all** projective v, i.e. (3^(6−linear rank)−1)/2 for that mask.

| Chart | All admissible masks | Deficient masks | Pairs (mask,v) | Distinct minimum masks |
|:---|---:|---:|---:|---:|
| Δ | 6,953,764 | 122 | 338 | 17 |
| Γ | 6,974,740 | 80 | 296 | 5 |

Only equality of actual minimum masks in the same chart merges rows. No rank or count alone is used to merge them. In low.log the 22 LOW lines list chart, literal mask, linear rank, quadratic rank, numbers of 19- and 18-cuts, then **every** annihilator as a zero-based index in the lexicographically ordered normalized six-vectors P6. The ranks on these masks are computed independently by ordinary ternary row reduction, using all 364 original normals. The two methods share the chart construction and its group. The join is not an independent repeat of the full rank census.

For a normal p put Q_L(p)=Σ_{x∈L}(p·x)² over F₃. At a true 19-cut precisely one of the ten omitted points has zero evaluation, so Q_L=9=0 in F₃. But Q_L is not identically zero. Indeed the omitted points span vector dimension at least five since ten Hill points cannot lie in a solid. If Q_L vanished identically, polarization would make the row space of the matrix of the ten columns self-orthogonal in F₃¹⁰. Thus its dimension is exactly five. A basis in systematic form [I₅ | A₀] would obey A₀ A₀ᵀ=−I₅, giving det(A₀)²=−1, impossible over F₃. Independently the join adds the coefficient vectors of these quadratics in the two halves, with factor two on cross terms, and checks they are not negatives **before** any twenty-cut filter. This covers every physical mask even prior to the orbit reduction.

## Conditional 118-point application

Place H at infinity and normalize the other 72 cap points to (x,1). Write X for their six-dimensional labels, T=Σx, and Q_X(p)=Σ(p·x)². Assume all true 19-cuts of H have the stated balanced pencils. Their three exterior counts n_t=|{x:p·x=t}| are each 24, so p·T=Q_X(p)=0 on these normals. In linear rank six, T=0. In lower rank T is restricted to zero or one of the listed annihilator directions with either sign. The quadratic kernel is of dimension 21 minus the quadratic rank; at rank 20 it is exactly the line spanned by Q_L. Write Q_X=λQ_L there, with λ∈F₃. The same conclusions below apply in a lower-rank model only if T=0 and the indicated proportionality are established separately.

The Gram matrix of B is zero, checked from its coordinates; equivalently all its hyperplane weights 36 and 45 are divisible by three. For any cut of H of actual size k, this gives Q_L(p)=−(46−k)=k−1 in F₃. As T=0, n₁=n₂ modulo three; since their sum with n₀ is 72, all three residues agree and equal −Q_X(p). Thus each companion hyperplane has width

    k+n_t ≡ λ+(1−λ)k   (mod 3).

The ambient Gram matrix has last row and column zero and first block (λ−1)Σ_{u∈L}u uᵀ. At λ=1 it vanishes globally, so every hyperplane width is 1 modulo three. At λ≠1 it is nonzero, and any other width-46 hyperplane must meet H in a cut of size 1 modulo three. Such a cut cannot have size nineteen by the balanced premise, so its size is **at most sixteen**.

If the maximum width is at most 46, then on any 18-cut the three counts are at most 28, have sum 72, and are congruent to λ. Before imposing any other conditions these give exactly the following sorted companion widths:

| λ | Width triples on an 18-cut |
|:---|:---|
| 0 | (36,45,45), (39,42,45), (42,42,42) |
| 1 | (34,46,46), (37,43,46), (40,40,46), (40,43,43) |
| 2 | (38,44,44), (41,41,44) |

In particular λ=2 requires a width-44 companion on **every** 18-cut, at least 25 distinct hyperplanes because different intersections with H are distinct. At λ=0, absence of a width-45 companion forces balance (24,24,24) on that 18-cut. The λ=1 case has not been excluded. Neither the table nor the census is a geometric realization or a proof that all pencils are balanced.

## Replay

CPython 3.10+ with assertions, GNU C++17, x86-64 with POPCNT. The inputs are generated locally without external files.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The first Python command reconciles ledgers, directly checks all 22 low-rank witnesses and all width triples, and does not redo the enumeration. Full mode additionally rebuilds both native programs, regenerates the complete rank and join outputs and compares every line to the separate original receipts. Binary hashes in those receipts identify the original builds, not a requirement on another compiler.

## Archive and separate run

The [original reproducibility archive](n46-rank118.tar.gz) has SHA-256 `88a31617aae8a69e77de01030291c5c0be257ecf246bcb17b2cdd3605f37faeb`. Extract it to follow the relative links above. The [separate replay](root-replay.log) completed with every verification and scripted comparison passing.
