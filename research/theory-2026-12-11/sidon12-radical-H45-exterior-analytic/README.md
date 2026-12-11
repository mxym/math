# A mixed-moment restriction on the exterior of a radical 45-section

**Zhang, Yongxian.** Research note, 2026-12-11.

**Theorem.** Let S⊆F₂¹² be binary Sidon, |S|=77, with maximum affine eleven-section at most 46. Translate XOR(S) to 0. Suppose a true 45-section has a normal w≠0 radical for the polar form of q_S(u)=#{x∈S:u·x=1}/2 mod2. Its opposite actual 32-point section B has polar rank at least 4. If the rank is 4, q_B is nonzero on its radical. No ambient polar-rank restriction, uniqueness of w, or matching of other 46-normals is used. This is not a new upper bound on |S|.

## 1. Physical signed cells and normalized transforms

Every Fourier coefficient W_S(u)≡77≡1 mod4 because XOR(S)=0. Since the actual 45-side gives |W_S(w)|=13, W_S(w)=+13, so it is the linear side through 0. Fix linear coordinates e: V⊕⟨e⟩ with V=ker w and w(e)=1; A is the true 45-side in V, and identify the opposite B32 by subtracting e. Both sizes and their actual pair sets are thereby preserved. The XOR of the outside side is M_S w=0 by radicality, and the total XOR is zero, so XOR(A)=XOR(B)=0. Translating B by e does not change its XOR because it is even. No translation of the odd A is made after the ambient total is centered.

A base frequency u∈V* has lifts with coefficients W_A(u)+W_B(u) and W_A(u)−W_B(u). Off the base principal u=0, both are nonprincipal ambient frequencies. Therefore both lie in the signed set {−15,−11,−7,−3,1,5,9,13}, which yields |W_A(u)|+|W_B(u)|≤15. Here W_A is odd, ≡1 mod4; W_B≡0 mod4. Thus |W_B|≤12 off principal, and its only value of absolute width32 is its genuine principal. We do **not** require that −15 occur at both lifts; for example the unpaired box permits signed A=−11 at |W_B|=4 and A=−3 at |W_B|=12. If m=45 one can remove −15 everywhere, but no part of the theorem uses that sharper box.

In V of size N=2048, write η_A(x),η_B(x) for the indicators of actual unordered distinct-pair XORs (zero at x=0). They only take 0 or 1 because of Sidon and have disjoint supports (otherwise two A points and two B points would give four distinct ambient points of sum0). Let T_B(x) be the number of unordered four-distinct subsets of B summing to x; T_B(0)=0. Write K(x)=N⁻¹Σ_{u∈V*}(−1)^{q_B(u)+u·x} for the normalized inverse. In particular Σ_x K(x)=1. Restricting to its actual support below does not change that normalization.

## 2. Two exact necessary inequalities

**Fourier-box zero-target identity.** Let U be the annihilator of the frequency subspace of all translations t with q_B(u+t)=q_B(u) identically in u. K is supported in U. The averages on any one of its true frequency tags are
```
F₂=32+2η̂_B,
F₄=3008+368η̂_B+24T̂_B,
```
where the hats are the unnormalized transform on U and η_B,T_B are restricted to U. The ordered repeated-four contributions are 3·32²−2·32 at target0 and 12(32−2)+8 times η_B at each nonzero physical target; the remaining 24T_B are all-distinct. At q_B=0 the ordinary |W_B| values are 0,8, so W_B⁴−64W_B² is zero; the actual principal contributes 983040=N·480. At q_B=1 the values are ±4,±12, and W_B⁴−160W_B²+2304=0. Inverting separately and recombining gives
```
T_B(x)=20−24δ₀(x)−16K(x)−6η_B(x)−4(K*η_B)(x).
```
In particular Σ_x K(x)η_B(x)=−1−4K(0). The same expression, already used in the [earlier fixed paired maximum-46 work](https://github.com/mxym/math/commit/c6966bb5525cb927e1e72e36761c6651f9ed4ecd), is a standalone exterior identity: the separate A/B signed cells are not needed to derive it.

**New mixed lower bound.** For each nonprincipal base frequency, writing a=W_A(u), b=W_B(u), we have a²≥1 and b²≥16 whenever q_B=1 because b/4 is odd then. When q_B=0 obviously b²≥0. Therefore
```
Σ_{u≠0} (a²−1)(b²−16·1_{q_B=1}) ≥ 0.
```
This is a sum over **all** nonprincipal base frequencies, signed or zero where possible, not just frequencies with positive Walsh value. Expand W_A²=45+2·hat(η_A), W_B²=32+2·hat(η_B). Pair-set disjointness gives Σ_u W_A²W_B²=N·45·32, and Σ_u W_B²=N·32. The principal term of (a²−1)b² is exactly (45²−1)32²; q_B(0)=0 so there is no principal in the q_B-selected term. If p=|{u:q_B(u)=1}| then direct inversion gives
```
Σ_{q_B=1}(a²−1)=44p−N·Σ_x K(x)η_A(x),
p=N(1−K(0))/2.
```
Thus the displayed nonnegative sum is exactly
```
44·32·2048 − (45²−1)·32² − 16·44·p + 16·2048·Σ Kη_A
= 811008 − 704p + 32768·Σ Kη_A.
```
Equivalently **Σ Kη_A ≥ −11/4 −22K(0)**. Only the actual disjoint-pair structure, q_B parity, and the true principal are needed here; the lower bound itself does not use any upper Walsh cap.

## 3. Excluding low ranks

For polar rank r=2s, the normalized Walsh of (−1)^q_B has support of size 2^(2s), amplitudes ±2^(−s), and is supported on a coset of the annihilator of the polar radical. This follows by squaring the corresponding character sum and summing first over any one frequency: only radical translation differences survive, and summing their character gives either zero or the asserted magnitude. The support is shifted away from 0 precisely when q_B restricts nontrivially to its radical. Otherwise K(0)=±2^(−s), the hyperbolic (+) or elliptic (−) sign. Since Σ K=1, this fixes the number of positive and negative slots. The pairing flags, not arbitrary multiplicities, give positive/negative mass bounds.

- Polar rank0: K is a positive delta. If K=δ₀, the zero-target identity reads 0=−5. If the delta is at a nonzero physical site, its left side is nonnegative and the RHS is −1.
- Polar rank2 with nonzero radical restriction: K(0)=0, with one negative slot of mass −1/2. The zero-target identity would require −1. Hyperbolic rank2 instead has K(0)=+1/2, and requires −3 with the same negative-mass bound.
- Elliptic rank2 would give K(0)=−1/2 and total positive mass 3/2. The new mixed inequality requires Σ Kη_A ≥33/4, impossible.
- Hyperbolic rank4 has K(0)=+1/4 and total negative mass −6/4. The zero-target identity requires −2, impossible.
- Elliptic rank4 would give K(0)=−1/4 and positive mass 10/4; the new mixed inequality requires Σ Kη_A ≥11/4, impossible.

The only rank-four form not ruled out is the shifted transform with q_B nonzero on the radical.

## 4. Separate conditional consequence for the remaining maximum-45 case

This paragraph uses the independently verified [local maximum-45 calculation](https://github.com/mxym/math/commit/795d3701d2476372b5045210da5c19eaa5d85efb) and the [earlier ambient m45 polar-rank floor r≥8](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md); it is not a premise of the exterior theorem. Suppose, in addition to m=45, that every true H45 containing some true C21 is radical. There is a genuine C21 by the fixed m45/t20 exclusion; all seven containing H45s are true because the seven companion width-8 banks exhaust 77−21. Thus ambient r=8. All nonradical H45s have intrinsic cap9≤20, and intrinsically cap8≤15 (a width 16 and seven companions of at most4 total at most44). There are at least 368 real H45 normals (the signed polynomial w⁴−102w²+200w−99 yields this count), and at most15 radical normals, hence at least353 nonradical ones.

Any A29 inside a nonradical H45 has a genuine local 20+9 split. The local native first phase guarantees the opposite 16-bank splits 8+8 at every true 20 peak, since a split 9+7 would form the forbidden local 20+9+9+7 chart. The local second phase then guarantees full ten-dimensional peak rank, so the opposite mate has XOR0. Hence XOR(A29) is the nonzero H45 XOR h. In the three actual H45 through this A29, each nonradical one is local t20 and has mate-XOR0, while each radical one has mate-XOR h. The three width16 siblings sum in XOR to h, so exactly one host is radical and the other two are nonradical (an odd number of radical hosts and at least one nonradical are known).

For a fixed radical normal w, each unordered paired nonradical pair {u,u+w} from these pencils gives a genuine balanced 16+16 split of the same exterior B32, with both XORs zero. Its base frequency is a nonzero member of ker(M_B)∩ker(q_B), and distinct unordered pairs for this w give distinct base frequencies. If all such exteriors had rank≥8, each allowed at most 2^(11−8)−1=7 actual pairs. This would cover at most 2·15·7=210 nonradical normals, below 353. Therefore a real radical exterior of rank4 or6 must exist (at rank4 its radical restriction is nonzero by the main theorem). If ambient q_S restricts nontrivially to its own radical, every actual radical width45 normal lies in its q-kernel, hence there are at most7. If each exterior were rank≥6 with each rank-six restriction nontrivial, it could supply at most 2^(11−6−1)−1=15 pairs, again at most210 overall. Thus in that further subcase a rank-four exterior exists or a rank-six exterior has trivial radical restriction. No existence of S77 or broader exclusion follows.

[Scoped independent audit](AUDIT.md) and [exact verifier output](verification.txt).
