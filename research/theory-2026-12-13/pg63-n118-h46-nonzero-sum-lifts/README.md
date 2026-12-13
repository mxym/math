# Three width-46 sections with a nonzero outside sum

Author: Zhang, Yongxian.

## Statement

In a 118-cap of PG(6,3) with maximum hyperplane width at most 46, take H at infinity. Assume:

1. Its actual 46 points are one of the three sections specified below, up to projective change of coordinates.
2. On **every** 19-cut of H, all three other hyperplanes have width 43.
3. Writing the 72 affine points as (x,1), their vector sum T=Σx is nonzero.

For an 18-cut of H call a different hyperplane on its pencil **high** if its width is at least 44. A high cut has at least one such companion. A single-high cut has one, a double-high cut two. Then:

* Either there are at least **six single-high cuts**, or there are no single-high cuts.
* In the latter case there are at least **two double-high cuts**. This option is possible in the linear relaxation only in the five cases marked B below. In particular there are always at least two high cuts and four distinct high companions. Different cuts cannot share a companion H′ since their intersection with H′ would have to be H∩H′ in each case.
* In the four cases marked A there must be at least six single-high cuts and hence at least six distinct high companions.

| Mask | 0 | R | −R |
|---|---|---|---|
| 9196161154 | B | A | A |
| 10813063441 | B | B | B |
| 17735882888 | B | A | A |

Here 0,R,−R are the three classes modulo common translation in the fixed coordinates below. The table does not impose a common rule on all nonzero classes.

No absence of nine-point solids in the other hyperplanes is assumed. These are **necessary conditions**, not an exclusion of a whole section. The calculation does not treat T=0 or all 22 deficient-rank representatives in the earlier rank census. One pair of double-high cuts can pass the tested linear constraints; that does not construct a cap.

## Input, normalization and three genuine classes

Use projective vectors over F₃ with first nonzero coordinate one. Start in six entries with the ten size-three supports in verify.py and the full supports with an even number of entries 1; include all normalized vectors on those supports subject to the parity condition on full supports. In Δ and Γ respectively use normal 000001 or 000111. Drop the first nonzero position of this normal, after scaling nonkernel evaluations to 1; for kernel points normalize projectively after dropping the position. Sort the lists lexicographically, obtaining K of size 20 and A of size 36. Form the Hill list B of (k,0) and (a,1). Delete K[0] with final coordinate zero and the nine affine labels indicated by the mask, bit 0 meaning A[0]. The three actual sections are precisely these remaining sets, checked for the cap property.

Write W and V for the lists of all normalized normals of H with cuts of 19 and 18 points respectively. All three sections have |W|=20, |V|=90 and no larger cut. Let p·x denote the standard pairing. The program checks that W spans dimension five with the indicated unique projective annihilator. Since the exterior counts n_j(p)=#{x:p·x=j} at p∈W are 24,24,24, W annihilates T. By reversing all affine labels if needed we can take T to be the indicated vector. The program directly evaluates p·T on **all** V and verifies all 90 values nonzero for each section. The strings Wproj,Vproj in the certificate retain the evaluations.

| Chart, mask | T | Complement R in quadratic coefficient order |
|---|---|---|
| Δ 9196161154 | 001120 | 221001000200000001100 |
| Γ 10813063441 | 001200 | 202001000000002001010 |
| Γ 17735882888 | 001200 | 221001000000100001010 |

Write Q(p)=Σ(p·x)². Its homogeneous quadratic coefficients use p_i p_j for 0≤j≤i<6 in increasing i and then j order. Vanishing on W places Q in a kernel of dimension 21−14=7. A common translation x↦x+z preserves T because 72=0 in F₃, and changes Q by 2(p·T)(p·z). Thus **six independent dimensions** of the kernel are normalization freedom. The script checks all six products (p·T)p_i, their rank, and rank seven on adjoining R. We may therefore assume, in a single translated coordinate system for all normals, that Q=lR for one l∈{0,1,2}. These are the three genuine classes. In contrast Q_L(p)=Σ_{u∈B∖H}(p·u)² lies in the six-dimensional translation subspace in all three examples: testing just multiples of Q_L would miss two classes.

## The only possible local changes

Modulo three the counts have sum zero, difference n₁−n₂=p·T, and n₁+n₂=Q. Thus

    n_j(p) ≡ −Q(p)−j(p·T).

On V, since p·T≠0, these are all different. For each fixed l and p there is a unique ordered reference n* taking the values 23,24,25 and having the prescribed residues. It is the only possibility without a high companion: each n_j≤25 then, as width=18+n_j. The references on W are the fixed 24,24,24 and are never varied.

For p∈V write n=n*+3d. We have Σd_j=0 and n_j≤28, so every d_j≤1 and therefore ≥−2. The complete table is:

| d | High companions | Even change e=−d₀ | Odd change o=d₁−d₂ |
|---|---:|---:|---:|
| (0,0,0) | 0 | 0 | 0 |
| (1,−1,0) | 1 | −1 | −1 |
| (1,0,−1) | 1 | −1 | 1 |
| (−1,1,0) | 1 | 1 | 1 |
| (−1,0,1) | 1 | 1 | −1 |
| (0,1,−1) | 1 | 0 | −1 |
| (0,−1,1) | 1 | 0 | 1 |
| (−2,1,1), (1,−2,1), (1,1,−2) | 2 | −1 | 0 |

Changes are shown in F₃. The designation is exact: raising any one reference by three gives 26,27 or 28. No other position becomes high. There are at most two high companions on the same cut.

## Two lifts

Use integer trit representatives. For any integer u the indicator of 3∤u is congruent to 2u²−u⁴ modulo nine. If u is a unit, use 1−(u²−1)²; otherwise both powers are multiples of nine. Also u³ is congruent modulo nine to the centered representative 0,1 or −1 of u modulo three.

At all p take q(p) to be the integer quadratic formed with coefficients lR (before reduction) and with ordinary integer monomial products. The even polynomial

    Σ_x [2(p·x)²−(p·x)⁴] − q(p)

vanishes identically as a function modulo three. Reduce the powers of the **variables p** via p_i³=p_i, using representatives 0,1,−1 when making this reduction modulo nine. In particular, in the integer q(p) used for the quotient, **every variable** p_i is lifted as 0,1,−1, even though indices and computations modulo three use 0,1,2. The reduced polynomial has coordinate exponents ≤2; its coefficients are divisible by three since these monomials are linearly independent as functions on F₃⁶, by interpolation one variable at a time. Dividing by three and reducing modulo three gives an unknown polynomial in 111 monomials of total degrees 2,4. Its values are (n₁+n₂−q(p))/3.

For the odd polynomial use

    Σ_x (p·x)³ − (p·T)³.

It vanishes modulo three; the same reduction and division gives 56 monomials of degrees 1,3. The values are (n₁−n₂−center(p·T))/3 modulo three. These two lifts can be relaxed to have independent coefficients. Rows of their evaluation matrices E,O use the 110 normals W then V. The reference right sides b_E,b_O are obtained from n*; their changes on V are precisely e,o in the table above.

## Check matrices, signs, and short supports

For each matrix M=E or O, compute a full basis of its left kernel by ordinary ternary row reduction and stack it as H_M. A change z on V must satisfy

    H_M[:,V] z = −H_M b_M.

The sign matters. The even matrix has rank 100, augmented rank 101 on every reference. Its ten check rows give the following test. No zero or signed single column equals the target. Among all pairs of distinct positions and nonzero coefficients, in **every** class there are exactly 45 matches, all with coefficients (−1,−1), forming a perfect matching of the 90 indices. The absence of zero- and one-position solutions alone gives at least two high cuts in every class.

The odd matrix has rank 56. The reference augmented ranks for l=0,1,2 are 56,57,57 in the first and third section and 56,56,56 in the second. Its 54 check rows have the following properties, independently checked:

* For target zero there is no nonzero word of support one to four in the check kernel. The 180 signed single columns and the 16,020 signed sums on two **distinct** positions are all distinct and nonzero, with the two lists disjoint. In particular a dependence on four distinct positions would equate two different pair sums.
* For **each nonzero target actually needed**, take A to be zero together with these single and pair lists. The program checks A∩(target+A)=∅. As A is closed under sign, this excludes all representations on at most four positions. The zero-target test alone would not suffice here.
* For every target, including zero, the program tests all 939,840 signed triple sums on distinct positions against the target plus any two-position sum. There is no intersection. Every support-five representation would give such a split. The program checks addition of all signed pairs against coordinatewise arithmetic before using the same two-lane addition on triples.

The odd change is nonzero exactly on single-high cuts. Thus it has weight zero or at least six, giving the claimed counts when combined with the even check. In particular if the odd target is nonzero, the zero-weight option is also impossible.

### A limitation and a sign diagnostic

In each case B (zero odd target) the certificate supplies a pair of positions among the 45. At both choose d=(−2,1,1); for example in the zero translation class this gives counts 18,26,28 in some order and hence widths 36,44,46. The direct augmented ranks on the altered data are 100 and 56, consistent in both lifts. Testing two double-high columns against **+H_E b_E** instead of **−H_E b_E** would falsely give no pair at all in this class. Both the correct and reversed-sign lists are recorded. None of this says that an exterior set realizing the relaxed data exists.

The verifier also builds a control from 72 actual affine labels: take entries (17i+2) mod 364, i=0,…,71, of the normalized six-vector list, numbering from zero. This is not asserted to be cap data. For these labels compute the coefficient representatives of Q in 0,1,2 and use the actual counts at all 364 normals. The centered-variable even and odd augmented ranks are 111 and 56, exactly as required. Replacing only the **integer variables** in the quadratic correction q by noncentered 0,1,2 instead gives augmented rank 112. This is a counterexample to that shortcut, not a contradiction in the input data. The script explicitly checks divisibility before dividing the actual centered quantities by three, and also for all nine ordered references.

## Replay

Use CPython 3.10+ with assertions enabled. No external files or libraries are needed.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

certificate.json gives all three masks, W and V (lexicographic zero-based indices of normalized six-vectors), the normalized T and evaluations, translation bases, complements, full left kernels, references, targets, even pair lists, double-high witnesses, odd checks and the ten possible change rows. Indices in the even pair lists are zero-based positions in V; the witness uses original projective indices instead.

## Original archive and independent replay

[Original archive](lift14public.tar.gz), SHA-256 `1c164bf784ecd0e3ca168667c6367999b1b28e2b62573550cce4df9561248a7b`. Extract it to run the verifier. The [separate full replay](root-replay.log) independently regenerated the three domains, all nine lift systems and their witnesses.
