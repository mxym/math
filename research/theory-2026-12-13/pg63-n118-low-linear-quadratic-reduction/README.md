# Low-linear-rank width-46 sections: 55 marked cases and a two-class restriction

Author: Zhang, Yongxian.

## Precisely what is being tested

Take a putative 118-cap in PG(6,3), every hyperplane of width at most 46. At infinity H use one of the nineteen remaining flagged 46-point presentations of the rank census mxym/math 58d4729b75a1dc59b6e25ee5e62e624f46211404. These are the LOW rows of low.log **except** Δ mask 9196161154 and Γ masks 10813063441 and 17735882888. The three omitted rows were studied separately in 6dacd68c33de4f4bcaff78555064424106a27680, under additional hypotheses. This note does not need to eliminate them to study the specified list.

Write the 72 outside points as (x,1) and require T=Σx≠0. Assume that **each** four-space of size 19 in H has all three companions of width 43. Let W and V denote the actual 19-cut and 18-cut normals in H. For the quadratic restrictions below assume additionally:

* at each p∈V with p·T≠0, all three companions have width ≤43;
* at each p∈V with p·T=0, none has width exactly 44.

These extra assumptions are not asserted universally. In particular, our tests here do not turn a possible 44-companion into an actual one, or say it is marked. A uniform bound ≤43 on all companions on V would suffice.

For the **24 cases in which [T] is an actual point of the cap**, the exterior quadratic Q_X, up to common translation, must be either 0 or −Q_H, where Q_H(p)=Σ_{x∈H∩X}(p·x)² with any projective representatives. Both alternatives pass the stated local tests. The corresponding ambient Gram ranks are three and two, respectively. We also give finite tables for the other cases. These statements are restrictions and positive controls for relaxations, not constructions or a new upper bound.

## Coordinates, actual cases and maps

Use normalized projective six-vectors over F₃ with first nonzero entry 1 in lexicographic order starting at zero. The two charts g=0,1 in verify.py use Hill normals 000001 and 000111 with the ten specified three-coordinate supports and the even parity rule for full supports. Delete the first nonzero position of a chart normal after normalizing evaluations as in the rank census. Remove the first of the 20 direction points and the nine of the 36 affine points indicated by the mask. The verifier constructs all 46 actual points and all 364 cut sizes in each case.

For p∈W the outside counts n_j=#{x:p·x=j} are all 24. Hence p·T=0. Try **all** projective annihilators of W and use an overall sign to take T equal to its normalized representative. This gives the following 55 indexed cases, not necessarily different equivalence classes. V₀ and V₁ are cut out on V by p·T=0 and p·T≠0 respectively.

| W count | V count | V₀ count | V₁ count | [T] in H∩X | Indexed cases |
|---:|---:|---:|---:|:---|---:|
| 8 | 72 | 0 | 72 | no | 24 |
| 8 | 72 | 36 | 36 | yes | 24 |
| 10 | 105 | 0 | 105 | no | 1 |
| 12 | 69 | 15 | 54 | no | 6 |

groups.json maps these 55 cases to 15 representatives. A record consists of [g,mask,T index] and a six by six matrix M from that case to the first of its group. We verify rank, equality on the whole normalized cap, the exact vector M T and the pullback Mᵀ of both normal lists. The map extends by (x,t)↦(Mx,t), so translations and the hypotheses travel together. No minimality claim is made. normals.json records each original case, W,V,V₀, the membership bit and, in the 24 positive cases, the index of a second actual point specified below.

## Quadratic test

Use the two centered mod-nine lifts of bb4c686e98ef462296001ee55142e3e71d99908f. Their polynomial derivation applies with any input normal list; the 54- and 10-row check counts and small-support conclusions for the older three models are **not** imported. The following is the version used here.

The exterior form Q_X(p)=Σ(p·x)² vanishes on W. Translation of every affine label by z preserves T and adds 2(p·T)(p·z) to Q_X. The six translation generators are independent since T≠0. Enumerate all classes of the kernel of the 21-column quadratic matrix on W modulo these six generators. Coefficients of p_i p_j use 0≤j≤i<6, increasing i then j. The complement basis is obtained by adjoining a kernel vector each time it increases the rank. The computation is in the representative chart, after a single translation, not one translation per cut.

For a fixed representative q of a quadratic class, counts at a normal p obey

    n_j ≡ −q(p) − j(p·T)    (mod 3),      Σ n_j=72.

On V₁ all counts are ≤25 by assumption and their residues are distinct. Their unique order is n_j=24+center(−q(p)−j(p·T)), with center lifting to 0,1,−1. On V₀, q(p)=1 would give three counts congruent to 2. Since each is at most 28, at least one must be 26 (otherwise the sum is at most 69). That would give width 44. Reject such a class. At this stage no other restriction on V₀ is used.

Let q_Z denote the integer linear combination of the representative basis quadratics with the chosen coefficient trits. Lift every variable p_i as 0,1,−1 in this integer evaluation. On W and V₁ the two vectors

    b_E = (n₁+n₂−q_Z(p))/3,       b_O = (n₁−n₂−center(p·T))/3

must lie modulo three in the evaluation spaces of reduced monomials of degrees 2,4 and 1,3 respectively. Indeed 2u²−u⁴ represents the nonmultiple-of-three indicator modulo nine and u³ represents center(u mod 3). Sum these polynomials on the exterior labels and subtract respectively q_Z and (p·T)³. Reduce the centered variables by p_i³=p_i. The reduced polynomials vanish identically modulo three, so every coefficient is divisible by three by interpolation. Divide and reduce modulo three to get the two claims. All divisibilities are checked before the quotients. These necessary checks use independent coefficient vectors for the two parities.

Compute full left kernels by ternary elimination, first on W∪V₁. For each surviving class we then exhibit a consistent choice of all rows on W∪V. On V₀ use counts (24,24,24) when q=0 at p and (22,25,25) when q=2 at p. This is a **choice for a relaxation**, not a claimed forced order. The checks are repeated on the joint lists, including the new rows. In every case the tested classes survive this stronger local width limit of 43.

| g | Mask | T index | Cases covered | Free dimensions | Classes passing both checks |
|---:|---:|---:|---:|---:|---:|
| 0 | 21201328 | 55 | 8 | 7 | 2 |
| 0 | 575668885 | 178 | 8 | 7 | 2 |
| 0 | 21201328 | 190 | 8 | 7 | 243 |
| 0 | 575668885 | 1 | 8 | 7 | 243 |
| 0 | 311430466 | 103 | 2 | 7 | 249 |
| 0 | 880840756 | 76 | 2 | 7 | 249 |
| 0 | 311430466 | 229 | 2 | 7 | 2 |
| 0 | 880840756 | 34 | 1 | 7 | 2 |
| 0 | 880840756 | 64 | 1 | 7 | 2 |
| 0 | 327159106 | 316 | 6 | 4 | 8 |
| 0 | 4836499489 | 22 | 2 | 7 | 249 |
| 0 | 5371273249 | 22 | 2 | 7 | 249 |
| 0 | 4836499489 | 292 | 2 | 7 | 2 |
| 0 | 5371273249 | 301 | 2 | 7 | 2 |
| 1 | 4601685028 | 28 | 1 | 5 | 3 |

forms.json contains [case, complement basis, passing trit strings, string representing −Q_H modulo translations]. For [T] in the actual cap the two strings give 0 and −Q_H, distinct classes. A concrete positive control for 0 is n_j=24+center(−j(p·T)) on every row in W∪V. It gives width 43 on W, widths 41,42,43 on V₁, and width 42 on V₀. Testing only these lifts cannot eliminate the case.

## Ambient restrictions in the 24 actual-point cases

Write a=T. In every case the intersection in H of the kernels of W is a projective line ℓ containing exactly two actual points, a and b in the chosen representatives. The six-dimensional Gram matrix of the section is directly verified to be aaᵀ+bbᵀ. Among the 40 cuts through ℓ the sizes are 19 eight times, 16 thirty times and 10 twice. Work in ambient vectors and append zero to a,b. Let e be the last unit vector (affine origin). The ambient Gram matrix S is the sum of outer products of normalized cap representatives; signs do not change it. After translating Q_X to the indicated form its off-diagonal six by one block is a and its last diagonal entry is zero. For any ambient normal n, nᵀSn is congruent to 118 minus the width, since each nonzero trit squares to 1.

* For Q_X=−Q_H, S=aeᵀ+eaᵀ. Every width-46 or width-43 hyperplane contains a or e. If all four hyperplanes on a 19-cut are balanced (46,43,43,43), that cut must itself contain a or e, since a point off the cut lies on just one pencil member. For the 19-cuts in H the first possibility is already built in.
* For Q_X=0, S=aaᵀ+bbᵀ+aeᵀ+eaᵀ has rank three. Its image is the vector space of the projective **plane** Π=〈a,b,e〉. At every balanced 19-cut the entire two-dimensional normal space is totally singular: all four projective directions have zero Gram value, and polarization works in characteristic three. Its image in the nondegenerate three-dimensional quotient by the radical lies in its own orthogonal complement and therefore has dimension at most one. Thus at least one pencil hyperplane contains Π. We do **not** claim that the cut itself contains Π. A nonradical zero normal has image under S on one of four projective points a,e−a,e+b,e−b, by substituting n·a,n·b,n·e in the displayed formula. The last two cannot both be cap points because their line contains the actual point b.

## A projected control, not an ambient cap

The program projection.py shows a limit to counting through ℓ in the rank-three alternative. Project the 72 exterior labels modulo ℓ to a four-dimensional vector space via four independent normals of W. For each of the 24 cases it supplies an explicit two-dimensional subspace with all four nonzero projective annihilator directions among the thirty 16-cuts. Take the 72 distinct labels outside that subspace. Their first and second moments vanish in the quotient. These labels are recorded in project.json along with the four projection rows and two equations of the deleted subspace.

The exterior counts are 24,24,24 except on those four directions where they are 18,27,27. Among the 40 hyperplanes containing Π the widths of the projected data are 43 eight times, 40 twenty-six times and 34 six times; the sum is 40·2+13·116=1588. Every one of the eight known 19-cuts of H has exactly one such member of width 43. Among all 120 hyperplanes other than H containing ℓ, the widths are 43 thirty-two times, 40 seventy-eight times and 34 ten times. Including H, their sum is 121·2+40·116. A four-space through ℓ but not in H has at most eight points on its solid at infinity and at most nine exterior labels in its affine two-flat in the quotient. Thus no further 19-cut through ℓ is forced by this control.

This exercise keeps the projected data only. It does not establish compatible lifts to the original fibers, full affine moments, cap conditions, or the required pencil counts away from ℓ. In particular the quotiented labels are not a 118-cap.

## Independent verification

The original `low55public.tar.gz` has SHA-256 `c0fffe20b822362df23e1f0ac68fa3aa282c885678c8d2e4b55aaeb6b0da33a1`. Both checkers were independently rerun; their output matched the stored mathematical receipts byte for byte, except for the separate command and process-status markers. See `independent-replay.log`. No previously published large enumeration was rerun.

## Replay

From a clean directory with CPython 3.10+ and assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u projection.py

The input low.log is the unchanged 22-row recovery log of the rank census (n46-rank118.tar.gz SHA256 88a31617aae8a69e77de01030291c5c0be257ecf246bcb17b2cdd3605f37faeb). Completeness of that prior large search is cited; these commands do not repeat it. The three omitted rows are not recomputed.
