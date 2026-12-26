# Two or more simultaneous 28-site lines and a 39-spectrum envelope on the two last 35-site levels

Zhang, Yongxian

Use the selected determinant-49 rank-42 no-Fano N333=412 (M,S)=(0,1) station face E=C=212,u=34,m=1, rank K=7, with 35 exceptional sites S and (e(S), triangles(S)) equal to (117,0) or (118,1). Let b be the multiplicity of 49 in the native frame. Then **b=20 is excluded** and the following are necessary, jointly on either level:

| b | real transfer nullity r | possible determinant of the norm-divided-by-seven kernel lattice, and number of candidate spectra |
|---|---:|---|
| 19 | 4 | 165 (one spectrum) |
| 21 | 3 | 50 (one), 56 (one) |
| 22 | 2 or 3 | r=2: 15 (19), 16 (9); r=3: 50 (6), 54 (1), 60 (1) |

The kernel contains **r independent actual signed-unit 028 lines**, simultaneously on the same set of 35 sites. For every pair, after orientation their intersection size / dot product is one of **21/7, 22/0, 23/7, 24/0**. Equivalently their seven-point zero subsets meet in respectively 0,1,2,3 sites. The 39 rows are spectra consistent with these necessary tests, not graph realizations. Neither whole edge level is excluded.

## Exact six-root reduction

Use the [whole seven-mode lower endpoint](../2026-12-27-rank42-seven-eighteen-excluded/), [ordinary spectrum upper bound](../2026-12-27-rank42-seven-ordinary-odd-modes/) and [actual transfer kernel](../2026-12-27-rank42-seven-transfer-kernel-028/). We may initially take b=19,…,22, h=tr B=14b−303 and tr B²=555. At 35 sites the inertia of LG=B²−49I is two positive and five negative, det L=−33614 and D=det G≥221352767. There is a zero root, so put char B=x f(x) with
```
f(x)=x⁶−h x⁵+p x⁴+c x³+d x²+e x+t,    2p=h²−555 .
```
Two roots of f have absolute magnitude above seven; the other four have total squared norm σ<105/4. Bounds for its jth coefficient follow by convolution of the absolute elementary symmetric bounds binom(n,j)(s/n)^(j/2) for (n,s)=(2,555) and (4,105/4); round each term **up**. The coefficient bounds for degrees three through six are 4486,13476,20400,12232. Rank B=2 mod seven implies multiples 7,49,343,2401 for c,d,e,t. The rank-five B+I reduction gives 1+h+p−c=0 mod 49. The alternating-product characteristic parity from the transfer setup gives c=p, d=e, t=0 modulo two. The preceding kernel proof gives t=0 or ±9604; if t=0 the next e is zero or ±5145 or ±5488 (binary kernel determinant 15 or 16, with minor gcd exactly 343 by its product bound). We never assume a simple zero.

Define X=f(7)/2401 and Y=f(−7)/2401. Then
```
X,Y = (49+p+d/49+t/2401) ± (−7h+c/7+e/343),
D = 16807XY/2 .
```
Retain D in its proven interval up to floor(49⁵·457²/(4·33614)) by the two-positive product bound. D is a multiple of 2·7⁵, so XY=0 modulo four. If s_j are the six power sums, 2s₄≥(555−105/4)², and (6s₂−s₁²)(6s₄−s₂²)≥(6s₃−s₁s₂)². For each true real-rooted polynomial, Newton's signed coefficient inequalities hold also after any real shift (no positivity assumption on the roots is needed: apply Rolle to derivatives and reciprocals for the coefficient discriminant). The program checks them at nine integer shifts, with an explicit 64-bit product envelope. For the remaining rows the two extreme real-root counts are exactly the Descartes variations of f(x+7) and f(−x−7) when all roots are real; neither endpoint can itself be a root. Finally the full Newton–Hermite matrix is checked positive semidefinite by arbitrary-precision integer congruence, with a zero pivot allowed only for a zero remaining row. This is an exact real-root criterion, including multiplicities. Outward coefficient bounds and all spectral tests are arithmetic, not a floating root sweep.

For h=−37,−23,−9,5 the determinant and first moment tests yield 21102,158389,264328,321451 rows; the Newton-shift test leaves 35,5,582,1131. After the real/inertia check the nullity counts (r=2,3,4) are (0,11,1), (0,0,0), (0,199,13), and (28,459,21). There is no row of any other nullity.

## The physical small kernels cut the 732 real/inertia rows to 39

For each row let δ be its last nonzero characteristic coefficient in absolute value divided by 7^(5−r). The [primitive right/left-kernel compound formula](../2026-12-27-rank42-seven-transfer-kernel-028/) makes the physical determinant d₀ of G₀ divide δ. At r=3 all rows have δ≤60; at r=4 all have δ≤173. The even lattice G₀ has minimum four. Its norm-four vectors give actual norm-28 signed-unit graph fields by the extra s. Two distinct such lines have scalar product at most one in absolute value after division by seven. Indeed products of absolute three or greater violate the minimum on a signed difference (or coincide). If the product is two the aligned difference has norm four and is also signed-unit in the graph. Its two parents cannot have opposite signs on an overlap, as that would double their difference; their overlap would have to be 14, whereas any two 28-subsets of 35 meet in at least 21.

At rank 3 there are at least two independent norm-four vectors: if not, projection along a shortest vector has minimum at least five (reduce the scalar product to absolute ≤2 and use square ≥6 for a lift). The binary Hermite bound would give d₀≥4·5²·3/4=75>60. At rank 4 the analogous one-short case gives 4·5³/2=250>173. If only two norm-four directions span the minimal vectors in rank four, their binary span is primitive: its determinant is at most 16, and index ≥2 would violate the binary determinant lower bound 12. The covering radius squared in this plane is at most two via nearest-plane reduction in its two norm-four basis vectors. The projected binary minimum would be at least 6−2=4, yielding d₀≥15·4²·3/4=180>173. Thus there are three independent norm-four vectors at rank four.

Take these r−1 short basis vectors. Their products are 0 or ±1 and the binary/ternary prefix is primitive (a ternary index ≥2 would have determinant at most 64/4<32). The ternary determinant is at least 50 by direct evaluation of its three off-diagonals. Lift the final primitive projected generator by a shortest representative. The squared norm of this last vector is at most 60/15+2=6 or 173/50+3<7, using nearest plane on the prefix; it is four or six, and each of its products with a short prefix basis vector is at most two in absolute value by minimality. Exhaust these tiny integer boxes. Even if checking only the signed vectors with coefficients in {−1,0,1}, the complete possible determinants are 50,54,56,60 at r=3 and 125,160,165 at r=4. In **every surviving Gram** the displayed short vectors already have full real rank (an exact nonzero minor witnesses this). This is a covering enumeration, not a claim that all the forms are physical. Combining divisibility d₀|δ with the six-root rows gives exactly the table. At r=2 the earlier binary proof already supplies two independent norm-four lines.

For two such lines, equal sign supports modulo two are impossible: their half-sum and half-difference would both be integral nonzero neutral fields, but their squared norms together sum to 28, less than twice the true minimum 22. For distinct parity words, their symmetric difference has weight at least eight. Indeed a nonzero parity support U of an integral minus-four vector has all neighbor counts even; at x∈U each of its 14 neighbors sees at least two of U, so (A²1_U)(x)=12+2|U|−d_U(x)≥28. The intersection of two 28-supports is therefore at most 24 and at least 21. Its parity is the parity of their graph dot product, which is zero or ±7 by the kernel geometry above, giving the four stated possibilities.

Run `OPENBLAS_NUM_THREADS=1 python3 -I -B verify.py` (Python and NumPy). The checker emits all surviving residual sextics and their determinant factors.
