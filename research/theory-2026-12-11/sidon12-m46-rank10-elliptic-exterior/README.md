# A restricted exterior-rank theorem for 77 binary Sidon points

Author: Zhang, Yongxian.

**Theorem.** Let S be a binary Sidon subset of F₂¹² of size 77, with XOR(S)=0 and maximum affine eleven-section m=46. Let q_S(u)=#{x in S : u·x=1}/2 mod 2 have polar rank 10, and assume its restriction to the two-dimensional radical is nonzero. There is then a unique radical normal w with a true 45-side. Its opposite 32-side B, in the common eleven-dimensional coordinates, has polar rank at least 4. This is a restriction on the exterior, not a contradiction to all S of size 77 or all ambient rank-10 cases.

## 1. Real H46 pairing

Use the local results recorded at [upper77 fixed proof](https://github.com/mxym/math/blob/ed7ebf7559e0a82f72ade9a0060c30b506f4cb60/research/theory-2026-12-11/sidon12-upper-77/proof.md): the standalone H46 has an actual A30 under cap10≤30 (the geometric setup, including earlier local 29 elimination); Q22, T20, K9, and K8-low are local under their respective guards. No full ordinary rank-10 search is assumed. Cap10≤30 follows here from 77≤3·46−2a for an actual ten-section of size a. Cap9≤22 follows from 77≤t+7(30−t). A true 22-section would have six exterior banks of size 8 and one of size 7. A plane through zero in the three-dimensional quotient avoiding the size-7 label then gives a forbidden actual Q22 H46, so cap9≤21. Each true A30 in an actual H46 has a true C21 (the lower max9≥20 and T20). With any C21+R9 split of this A30, its opposite B16 in H46 must split as (9,7) or (8,8), since a companion to C21 has size at most9. K9 rules out (9,7). K8-low therefore forces the normals of all true 21-halves of this A30 to span its ten-dimensional dual. For each such normal the B16 splits (8,8), so that normal annihilates XOR(B16). Thus XOR(B16)=0 for every actual H46/A30 incidence.

The four parallel ten-banks through such an A30 have sizes 30,16,16,15: each companion is at most16 and the three sum47. The two actual H46 through the A30 have equal XOR (both equal XOR(A30)). If their frequency normals are u and v, XOR(S)=0 gives XOR(H46)=M u=M v, where M=Σ_{x in S}xxᵀ is the polar matrix. Their sum w=u+v is radical and is the normal of a true 45-side, the third member of the same pencil. Every signed ambient coefficient is 1 modulo 4; in particular the 45-side has W_S(w)=+13 and thus q_S(w)=0. The kernel of q_S in the radical has dimension one, so w is unique, and **every** actual 46-normal has a 46-normal mate differing by w. In signed Walsh coordinates every such coefficient is −15; the signs agree even if the larger affine side is the other side of the coordinate hyperplane.

Choose linear coordinates with last coordinate w·x. Since W_S(w)=+13, the true 45-side A is already at last coordinate zero; B is the opposite 32-side. No physical translation is performed. Both actual side XORs are zero because w is radical. For every nonprincipal base frequency let a=W_A and b=|W_B|. The two ambient lifts give W_A±W_B; they have absolute value≤15 and every −15 occurs either in both or neither. With a≡1 mod4 and b≡0 mod4 this gives exactly the following necessary cells (not an existence claim):
```
b=0   a∈{-15,-11,-7,-3,1,5,9,13}
b=4   a∈{-7,-3,1,5,9}
b=8   a∈{-3,1,5}
b=12  a=1
```
In particular B affinely spans the full eleven-space; otherwise some nonprincipal |W_B| would be 32. The single base principal is (45,32) and is kept separate throughout.

## 2. Shape of any rank-0 or rank-2 exterior

Put q_B(z)=k_B(z)/2 mod 2, where k_B counts ones of the actual frequency word. It is quadratic because k_B is always even and k_B/2≡binom(k_B,2) mod 2. Let U in the physical direction space be the annihilator of the linear subspace of frequencies t satisfying q_B(z+t)=q_B(z) for all z. Let hats denote the unnormalized Walsh transform on U. Define η(x) as the flag of an actual unordered distinct pair of B points summing to x, and T(x) as the number of actual unordered four-distinct subsets summing to x. Both vanish at zero. Sidon gives η≤1. Orthogonality shows the averages over each U-character class are
```
F₂=32+2 η̂,
F₄=3008+368 η̂+24 T̂.
```
The principal four-tuple count is 3·32²−2·32; at a nonzero site repeated tuples contribute 12(32−2)+8 per true pair, and distinct tuples contribute 24. At q_B=0 the ordinary values are 0,±8, so W⁴−64W²=0; its unique exceptional principal value is 983040=2048·480. At q_B=1 the values are ±4,±12, where W⁴−160W²+2304=0. Inverting these exact identities gives T(x)=20−24δ₀(x)−16K(x)−6η(x)−4(K*η)(x), with K the normalized inverse transform of (−1)^q_B. In particular
```
Σ_{x∈U} K(x)η(x) = −1−4K(0).
```
Rank zero is impossible: for identically zero q_B, K=δ₀ and the equation is 0=−5; for nonzero linear q_B, K is a positive delta at a nonzero site, while the RHS is −1. In rank two with nonzero radical restriction, K(0)=0 and the support has four sites of amplitude ±1/2, exactly one negative because ΣK=1; the left side is ≥−1/2, not −1. For rank two vanishing on the radical, a hyperbolic form has K(0)=+1/2 and the same lower bound, while RHS is −3. The only possible rank-two form is consequently elliptic, K=(−1/2,+1/2,+1/2,+1/2) in its true two-dimensional U. Exactly two nonzero η flags are one; take these two distinct physical directions as basis. Number tags and directions 0,1,2,3 with 3=1 XOR 2. Then η_B=(0,1,1,0), q_B is zero exactly on tag0, and F₂ by tag is (36,32,32,28). Each tag has 512 frequencies. Taking out the true W_B(0)=32 gives exact ordinary B marginals:
```
tag     b : count
0        0 : 239, 8 : 272
1,2      4 : 448, 12 : 64
3        4 : 464, 12 : 48
```

## 3. Twelve actual A patterns and exact per-tag balance

Let a₀(x)=1_A(x) for physical x in U, η_A be the actual pair flag, and τ_A, T_A count distinct unordered triples and quadruples at a prescribed XOR in U. All are nonnegative. Two directions already belong to ΔB, so ΔA disjoint from ΔB gives η_A=(0,0,0,flag). If two points of A∩U exist they must differ by 3 and have flag1; no three points of A∩U can comply. This yields exactly twelve possibilities for (membership bitmask,flag): empty or one of four singleton masks with either flag, or mask 6 or 9 with flag1. These are exhaustive necessary patterns; some may also fail other constraints not used.

The A tag moments are exactly the following normalized averages, with all transforms on U and with the true principal value 45 initially included:
```
F₁=â₀
F₂=45+2η̂_A
F₃=133â₀+6τ̂_A
F₄=5985+524η̂_A+24T̂_A
```
They follow by ordered tuple expansion; e.g. triple repeat count is 3·45−2 on an actual singleton, and fourth-moment repeats at a nonzero true pair direction contribute 12(45−2)+8. This uses neither a general moment bound nor an estimate for the counts of high tuples.

Write L_z for the number of q_A=1 in tag z: it counts precisely the signed a≡1 mod8 (the base principal has q_A=0). The quotient of ambient frequency by w is eleven-dimensional, with q_S descending because w is radical and q_S(w)=0. On this quotient its polar rank is 10 and its remaining radical restriction is nonzero. Translation by a radical frequency on which q_S=1 toggles q_S, so q_S has exactly 1024 ones. Using the lift with restriction q_S=q_A+q_B, this is equivalently L₁+L₂+L₃−L₀=512. The translation space of one fixed tag has codimension 2 in the eleven-dimensional quotient, so its restricted polar rank is at least 10−2·2=6 (bordering a bilinear matrix by one row and column increases rank by at most two). On each such tag q_A differs from q_S by a constant. The sum of the quadratic signs on a 9-dimensional affine space, after squaring and summing first over one variable, is either zero or has magnitude 2^(9−rank/2)≤64. Thus |512−2 L_z|≤64, i.e. 224≤L_z≤288, for every tag individually.

## 4. Integer certificates

A variable n(z,b,a) is the nonnegative number of ordinary frequencies in each actual allowed cell. Add the eight nonnegative count variables τ_A(x),T_A(x) for x in U; integrality of any of these variables is not needed. The B margins, degree-1 through degree-4 A equations, per-tag bounds for L, and signed total for L are the only inequalities used. The A equations multiply the displayed normalized averages by 512, move the triple/quadruple terms to the left, and subtract the single 45^j from the right only on tag zero. The principal in the L equation needs no subtraction. Every equality is supplied with both signs, in ≤ orientation. For each of the twelve patterns the certificate is a positive integer combination of these rows producing componentwise nonnegative coefficients and strictly negative RHS. These checks contradict even the real nonnegative relaxation. There are no floating-point inputs or numerical optimizers in the verifier.

Run `sha256sum -c SHA256SUMS` and `python3 verify.py` (Python 3.10+ standard library, without optimizer mode); stdout must match [verification.txt](verification.txt) byte for byte. The smallest strict integer gap is 10,320. This rules out the only remaining rank-two exterior form under the precise paired ambient assumptions above. Other exterior ranks and the remaining general size-77 problem are not addressed. See the [independent audit](AUDIT.md).
