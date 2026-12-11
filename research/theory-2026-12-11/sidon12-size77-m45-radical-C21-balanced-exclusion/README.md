# Excluding the maximum-45, all-C21-radical, balanced-ambient case at size 77

**Zhang, Yongxian.** Research note, 2026-12-11.

Let S⊆F₂¹² be binary Sidon of size 77, centered by XOR(S)=0, and with maximum affine eleven-section m=45. Let q_S(u)=#{x∈S:u·x=1}/2 mod2. If q_S is nonzero on its polar radical, then **some real H45 containing a real C21 has nonradical normal**. Equivalently, the all-C21-radical subcase with nonzero ambient radical restriction is impossible. This does not exclude maximum45 or size77 in general. “Balanced” refers to q_S, not the point set or all its sections.

## 1. Reduce the conditional geometry to a true exterior

Use the independently verified [maximum-45 local exclusion](https://github.com/mxym/math/commit/795d3701d2476372b5045210da5c19eaa5d85efb) and the [general radical exterior theorem](https://github.com/mxym/math/commit/44f86fd5bb93ddf0ae3337339759db30bcb6697c). Their stated scope and the analytically verified pairing count imply: if every actual H45 containing any true C21 is radical, and the ambient q_S has nontrivial radical restriction, then at least one true radical H45 has an actual exterior B32 of **polar rank six and trivial restriction to its own radical**. Recall the argument. A true C21 exists and its seven companions are all width8, hence its whole three-dimensional annihilator consists of radical normals. Ambient rank is therefore 8 by the m45 rank floor. There are ≥368 real H45 normals, at most15 radical; any nonradical H45 has intrinsic max9=20 and any real A29 in it has opposite width16 XOR0 by the verified local geometry. The three same-size H45s through that A29 include exactly one radical host and two nonradical hosts: their three width16 companions' XORs sum to the original nonzero H45 XOR, and a mate XOR is zero at a nonradical host and the original XOR at a radical host. The two nonradical hosts share their actual A29 with a unique radical H45. At fixed radical w, distinct pairs u,u+w give distinct nonzero balanced-normal frequencies in ker(M_B)∩ker(q_B) for that same exterior, since they split it 16+16 with both XORs zero. Because q_S is nontrivial on its radical, at most7 nonzero radical normals have q=0, and all true radical H45 normals are among them (their signed W=13). If every exterior had rank≥8 or rank6 with nonzero radical restriction, each would allow ≤15 pairs. The covered nonradical normals ≤2·7·15=210 contradict ≥353. The earlier rank≥6 theorem leaves exactly the indicated rank-six exterior with trivial radical restriction.

The rest of this note rules out that actual exterior. No computational run on the seven physical width-8 companions is used.

## 2. Exact typed tableau

Put N=2048, A=the actual 45-side, B=its actual opposite 32-side, with common linear eleven-coordinates. Their XORs are both zero by radicality, A lies on side zero (W_S(w)=+13), and ΔA∩ΔB is empty. The two signed lifts W_A±W_B lie in {−11,−7,−3,1,5,9,13} off the genuine base principal. With a=W_A, b=|W_B| the possible ordinary cells therefore have:
```
b=0 : −11,−7,−3,1,5,9,13
b=4 : −7,−3,1,5,9
b=8 : −3,1,5
b=12: 1
```
This table is only necessary. The base principal (45,32) is not a variable. Let U be the six-dimensional physical space annihilating the radical of q_B. There are 64 true frequency tags z on U, each of n=32 frequencies. Rank-six q_B with trivial radical restriction has exactly the elliptic and hyperbolic normal forms on those six coordinates, namely q_H=z₀z₁+z₂z₃+z₄z₅ and q_E=q_H+z₄+z₅. For B in a q_B=0 tag the possible b are 0 and 8, and in a q_B=1 tag 4 and12. K_B on U is the normalized inverse `2^−6 Σ_z (−1)^(q_B(z)+x·z)`, of absolute amplitude1/8 at every slot. Let η variables be true distinct-pair flags and τ/T variables true unordered distinct triple/quadruple counts at physical x. Put a₀=actual A point flag. We need only reality/nonnegativity and upper bounds on indicators, not integrality.

Form variables n(z,b,a) at ordinary frequencies. The exact tag size, B second-moment row `32+2η̂_B`, and A degree-1 to degree-4 rows
```
â₀ ; 45+2η̂_A ; 133â₀+6τ̂_A ; 5985+524η̂_A+24T̂_A
```
are the ordered-tuple identities (normalize by32; subtract the true principal powers only at z=0). Pair flags vanish at x=0; T_A(0)=0 by Sidon; η_A+η_B≤1. Include the B four-target identity
```
T_B(x)=20−24δ₀(x)−16K_B(x)−6η_B(x)−4(K_B*η_B)(x).
```
The row at zero sets T_B(0)=0, other rows only use T_B(x)≥0. All rows can be multiplied by 2 to avoid denominators after storing 8K_B as ±1.

On the base frequency quotient by w, q_S=q_A+q_B and is balanced: its remaining radical has a frequency t with q_S(t)=1, which pairs opposite sign values by translation. Hence the exact number of q_S=1 base frequencies is1024, not an interval. The principal contributes zero. The code expresses this as a signed sum of q_A=1 counts among ordinary frequencies, with constant n times the number of q_B=1 tags.

The remaining physical rows are mixed. P=A+B has 1440 true distinct sums by ΔA∩ΔB=∅, so W_P=W_AW_B. The inverse unnormalized sum of W_A²W_B² at x, divided by N, is |P∩(P+x)|, exactly1440 at x=0 and between832=2·1440−2048 and1440 otherwise. The inverse sum of W_AW_B² at x, divided by N, is |P∩(x+B)|, between 32a₀(x) and32. The lower bound holds since each x∈A gives the full translate x+B⊂P. Use every x∈U and subtract the true principal 45²·32² or45·32² in these ordinary-frequency rows.

## 3. Proven averaging and the exact finite equality/inequality proof

This step does not assert that A, B, or S is symmetric. The above **necessary real-variable** system is invariant when an isometry of q_B permutes frequency tags z and its dual simultaneously permutes physical indices x. It relabels each legal cell n(z,b,a) without changing b,a, pairs, τ/T or flag bounds, and permutes the moment/target constraints because the Fourier pairing is preserved. The global q_S weight is unchanged because q_B values are preserved, and the principal at zero is fixed. The mixed rows are invariant by the same paired Fourier relabeling (their constants depend only on x=0 or on the actual variable a₀(x) at the transformed x). The generator preserves K_B and group convolution, so those rows also move to other identical requirements. Thus an actual feasible vector yields, by averaging its images under the finite group, a feasible **real** vector that is equal on each orbit. Integrality is unnecessary and not assumed for the averaged vector.

Explicitly, on the six physical coordinates identify the standard polar pairing by swapping the paired bits, written Jx. For each anisotropic x (whose physical sign quadratic has value1), use the orthogonal transvection on physical t given by t↦t+[(Jx)·t]x, and on tags z by z↦z+[x·z]Jx. The verifier checks pairing preservation, exact q_B/sign preservation and bijectivity on all 64 points for every generator; it then computes the orbits, which are {0} and the two nonzero q_B types on tags, and {0} plus the two nonzero K_B signs on physical targets, separately for E and H. Ordinary variables with common (tag-orbit,b,a) are identified; physical variables with common (role,physical-orbit) are identified. This leaves exactly41 nonnegative real variables and67 different signed rows after literal duplicate deletion.

For each of the two types the included list of **20 positive integer row multipliers** produces nonnegative coefficients on every variable and strictly negative RHS, gap1,210,368 for elliptic and46,465,024 for hyperbolic. Run `python3 verify.py` (standard library only) and `sha256sum -c SHA256SUMS`. The calculator reconstructs all rows, verifies the orbit relabeling, and does integer arithmetic on the displayed certificates. It does not need SciPy, an LP solver, source catalogues or a native exhaustive search. Thus neither true rank-six exterior in the required ambient balanced subcase exists, proving the theorem.

See the [scoped independent audit](AUDIT.md).
