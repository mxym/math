# Positive bias at polar rank eight: the three-bit fiber sum has rank at most two for even parts

Author: Zhang, Yongxian.

**Theorem.** Suppose S is a 76-point Sidon set in binary twelve-space, with all affine hyperplane sections of size at most 45 and nonzero point sum g. Take q(v)=k(v)/2 modulo two on H=g⊥, where k(v) counts the evaluations equal to one on S. Assume q has polar rank eight and mean sign +1/16. Write H=X × R where R is its three-dimensional polar radical. Assume that the eight parts of S indexed by their values on R all have even sizes.

The sum of zero labels

    ℓ(y)=∑_{u∈R: W(y,u)=0} u,      Q(y)=1,

where W=76−2k and q(y,u)=Q(y), extends to an affine map on X with **zero in its image and rank at most two**.

This is a necessary condition only. It does not rule out the remaining ranks of ℓ, odd parts, polar rank ten, or 76 points in general. The argument below excludes rank three; [necessary-zero.md](necessary-zero.md) contains the proof that the image must contain zero, and the elementary input identities.

## Reproduction

In this directory run:

    sha256sum -c SHA256SUMS
    g++ -O3 -std=c++17 search.cpp -o search
    ./search
    python3 -BS check.py tables.txt

No optimization solver is used. The C++ program runs the enumeration and inverse test. The independent Python arithmetic cross-check constructs all 680 matrices, checks each full matrix square and replays the final tests on the supplied intermediate tables. For independent regeneration of tables use `-DWRITE_TABLES` and run the executable in a **new empty working directory**. It writes `tables.txt` and refuses to overwrite an existing copy. Enumeration order within ties can depend on the C++ standard library, so compare the regenerated and supplied text tables as multisets, e.g. sort both with `LC_ALL=C sort` before comparing.

## 1. Gram constraints and the minimum support

Use Ω={y:Q(y)=1} of size 120. Put h=⌊k/4⌋ modulo two, the zero indicator on Ω×R. Write B for the polar matrix of Q. We use the zero budget Z≤240 and, for every affine r:X→R, the binary moment equations for E={y∈Ω:h(y,r(y))=1}:

    |E| even,       ∑_E y=0,       ∑_E yyᵀ=B⁻¹.                  (1)

See [the input note](necessary-zero.md): for arbitrary r the proof of (1) is unchanged, since W(y,r(y)) is the Walsh transform of an integral signed list. Its square has even normalized inverse everywhere. The listed equations are unchanged by translating the coordinates of y, by the first two equations. Under a linear coordinate change the matrix on the right transforms by the same congruence as the matrix on the left.

In this positive-bias case, any subset of Ω satisfying (1) has at least **twelve** points. Indeed the rows of its matrix of columns lie in the even-weight subspace, where the dot product has rank |E|−2. Thus at least ten points are needed. For ten, translate one to zero and choose eight independent columns as basis; existence follows from full matrix rank. The last column is the all-ones vector by zero sum. The moment matrix is I+11ᵀ, its own inverse in eight dimensions. In these coordinates the quadratic must therefore be

    1+∑_{i<j} y_i y_j,

since it equals one at zero and each basis vector. This has mean sign −1/16 by summing over Hamming weights, contrary to positive bias.

## 2. Five charts for a surjective ℓ

Assume ℓ has rank three. Use affine frequency coordinates (t,z) with t on five bits, z=ℓ on three. Changes of basis on the three labels use the same linear change on z and on u. Let h₀ denote the polar rank of Q on the common five-dimensional direction space W₀=ker(linear part of ℓ). It is two or four since restriction costs at most twice the codimension and rank is even.

Choose a symplectic basis on the nonsingular part of W₀, take a basis of its radical and pair each of the latter vectors with a partner outside W₀, and complete by symplectic pairs. This gives the indicated exchange blocks below. Such pairs can be formed successively: a radical vector of W₀ is nonzero in the remaining nonsingular ambient space, so has a partner, and the other radical vectors can be made orthogonal to this partner by adding multiples of the chosen one. The linear part of Q in these coordinates is removed by one translation by nonsingularity. The constant remaining is zero since a sum of four pair-products has positive bias.

Consequently the new coordinates can be taken as (t,z+d) for some three-bit vector d and a linear rebasing of the target of ℓ. With subscripts starting at zero, the expressions in the search are

    h₀=2:   Q=t₃t₄+∑_{i=0}² t_i(z_i+d_i),
    h₀=4:   Q=t₀t₁+t₂t₃+t₄(z₀+d₀)+(z₁+d₁)(z₂+d₂).

These are expressions in an affine chart; the physical zero frequency need not be its coordinate zero.

* For h₀=2, a simultaneous basis change on z and the inverse transpose on the first three t bits leaves just d=0,1, encoding d as ∑2ⁱd_i.
* For h₀=4, use coordinates (t,w) with w=z+d, writing Q⁰ for the homogeneous sum of pair-products. The plane z=0 is w=d. The affine isometry
  `x ↦ x + (B(x,v)+Q⁰(v)+1)v` preserves Q⁰ by substitution and preserves W₀ as a direction space when v∈W₀^⊥. Its linear part is invertible since B(v,v)=0. For d₀=1, take v with w=(0,d₁,d₂), all t zero except t₄=d₁d₂. Then B(x,v)+Q⁰(v)+1 on w=d is one, so the image is w=(1,0,0). For d₀=0 and d₁d₂=0 take v with w=(0,d₁,d₂), t=0, sending w=d to zero. The remaining d is 6. Since the map sends W₀ directions to W₀, the induced change on z after recentering the zero slice is linear, as required.

Thus (h₀,d) runs over (4,0),(4,1),(4,6),(2,0),(2,1), with s=|Ω∩{z=0}| respectively 12,16,20,8,16. In code t uses the five low bits of a point, z the three high bits.

## 3. Which functions are enumerated

The quadratic-in-u coefficients of h are the three components of z, by the input note. The sum of the two point indicators in (2) below has precisely these coefficients and its linear-in-u terms are quadratic in z. Thus, on Ω,

    h(y,u)=1_{u=0}+1_{u=z}+G(t,z)·u+c(t,z),                    (2)

where G is a vector of three quadratic functions and c is unrestricted. The proof imposes no higher restrictions on c except the moment equations and the zero budget. Translating u by any affine r(y) changes G to G+z×r, with a possible change of c. Here × is the three-coordinate cross product in characteristic two. This follows by expanding the u-quadratic terms. Since (1) holds for every affine selector, **one representative modulo z×r suffices**.

The quantities controlling the budget are

    m = #{y∈Ω:z=0, G(y)≠0},
    w = #{y∈Ω:z≠0, z·G(y)=1}.

On z=0, the weight of h in the eight u labels is four for G≠0, and zero or eight otherwise. On z≠0, the two toggled points have opposite linear values if z·G=1, giving weight four, and otherwise weight two or six. Let b count weight-six fibers and e₈ count weight-eight fibers. Then

    Z=2(120−s)+4m+2w+4b+8e₈,
    2m+w≤s,           b+2e₈ ≤ (s−2m−w)/2.                       (3)

### 3.1. Top parts and affine residues

We describe the complete finite parametrization implemented by `build`, `start`, `dfs` and `item`.

1. The homogeneous quadratic part in t of each G_i is unchanged by the z slice chosen. Add a constant vector times 1+Q to G, with no effect on Ω, to remove t₀t₁ when h₀=4 or t₃t₄ when h₀=2. The remaining nine independent coefficients per component are the entries of `top`. All 512³ triples are tried for each chart.
2. For each triple, take the three affine residues on z=0, determining G(t,0). On each of the seven nonzero z take the affine residue in t of the scalar z·G(t,z), whose quadratic part is prescribed by the triple. Lists `vec` use all 64 choices of an affine function in five bits. The five linear coefficients of these seven residues must XOR to zero: as functions of z they have degree at most two and vanish at z=0. Thus once six residues are chosen the last has a prescribed linear part, and both constants are tried.
3. Conversely, these data admit a representative as follows. Subtract z·G(t,0) from the prescribed scalar for each z; denote the seven affine remainders by C_z(t), with C₀=0. Use

       G(t,z) = G(t,0)+M(t)z+e₀ c₃ z₁z₂.

   The upper triangular matrix M has diagonal entries C_{e_i}, and above the diagonal entries C_{e_i+e_j}+C_{e_i}+C_{e_j}. The remaining cubic coefficient c₃ is the sum over z of C_z, a constant by the linear XOR test. The identity z·G is checked on the full 32-bit slice masks.
4. Two quadratics with the same data differ by D with D(t,0)=0 and z·D=0. Each coefficient of t_j in D is an alternating linear transformation of z because of the scalar identity, hence z×v_j for some vector v_j. The remaining z-only part is a triple of degree at most two without constant. This space has dimension 18 and the map D↦z·D has rank seven, since every nonconstant squarefree monomial in three variables occurs. The image z×r(z) for affine r lies in the kernel and has dimension eleven: its kernel on the twelve affine coefficients consists of the maps z↦cz. Indeed r(e_i) must be a multiple of e_i, and testing e_i+e_j forces the remaining component of r(0) to be zero for each pair; then all multiples must agree. This proves the stated representative coverage.

### 3.2. Budget pruning

For each slice and prescribed top part the code records the minimum weight among its 64 affine adjustments, always counting only the slice within Ω. The seven nonzero combinations on the zero slice have total weight 4m, so summing their seven separate minima, dividing by four and rounding up gives a lower bound on m. The seven active minima add to a lower bound on w. The triple is skipped only if these bounds violate (3). Inside `start`, the support union of already chosen zero-slice components lower-bounds m, as does any one component's weight. In `dfs` the remaining active minima lower-bound the missing weight. All breaks by weight are on lists sorted in nondecreasing weight. None assumes that the separate minima are attained simultaneously.

## 4. Testing all relevant Gram corrections

For the representative from Section 3 take u=0 in (2). At each of the m+w weight-four positions the value h(y,0) is free. At other positions use this baseline:

* at z=0 take h(y,0)=0, reversed for weight eight;
* at z≠0 take h(y,0)=1 exactly if G(y)=0, reversed for weight six.

For the second rule, if G=0 the toggled pair itself has weight two. If G≠0 and z·G=0, the two toggles at 0,z in a balanced affine function can reduce its weight to two only by removing both ones, leaving h(y,0)=0. The optional Python check covers all 128 elementary cases.

Encode (1) by 37 bits, one per monomial of degree at most two in the eight coordinates. XOR the baseline columns into the target (zero in the first nine bits, with a one on each off-diagonal exchange pair). Eliminate the span of the free columns by binary pivots; `red` is a linear quotient map whose kernel is that span. The remaining target must be a sum of at most

    δ=(s−2m−w)/2

additional columns by (3), even if the double price of an inactive reversal is relaxed to one. These are the `avail` columns. If there is no free position, the target before elimination is unchanged and δ≤10, the same equations would hold on a support of at most ten reversals, impossible by Section 1. This is the `small-support` count.

In all other cases the executable asserts that δ is in {0,2,4,6}; this is checked at the actual leaves, not a pruning assumption. For δ≤2 direct tests suffice. For δ=4,6, `possible` lists all sums of up to δ/2 distinct additional columns, including the empty sum, and tests whether two such sums XOR to the target. Overlap cancels and cannot lead to a reversal list longer than δ. Conversely every set of size at most δ splits into two lists of these sizes. The maximum list length is ∑_{i=0}³ binom(120,i)<300000.

Every survivor has δ≤4. The direct check `reduced` tests whether any set of at most δ−1 reversals, still at the relaxed prices, suffices. There are none. Therefore exactly δ reversals are needed, all active: one inactive reversal would cost more than the residual budget. In particular (3) forces Z=240. For each surviving leaf, `deep` enumerates **every** active δ-subset whose column sum gives the target after elimination. There is no need to count the free-column assignments separately because they do not change the fiber weights.

## 5. The saturated physical pair test

At Z=240, equality in the input bound requires M=330, e=0 and D=2 in the notation of [the input note](necessary-zero.md). Thus each nonzero label with Λ=+1 carries exactly two projected pairs, and the principal label none. On the 256 labels annihilating R write m_X for the projected pair counts.

First use the **true linear** y coordinates and put Z_y=#{u:W(y,u)=0} for y∈Ω. Averaging W(y,u)² in u retains only the labels in X* annihilating R:

    76+2 m̂_X(y) = 64−8Z_y,             m̂_X(y)=−6−4Z_y.

By completing the square, the physical labels with Λ=−1 are precisely Bx with x∈Ω, where B is the polar matrix and Q(0)=0 in these coordinates. Use Ω for **both** row and column indices, identifying the column x with physical Bx. Define

    A_{y,x}=(−1)^(yᵀBx).

The unrestricted character sum over x∈Ω is 128δ₀(y)−8(−1)^Q(y), from the transform of (1−(−1)^Q)/2. Thus every row sum of A is +8. At y∈Ω the sum on the 136 complementary labels is −8, so their actual weighted contribution is 2(−8−1)=−18 after removing zero. Writing m₋(x)=m_X(Bx) gives

    A m₋=12−4Z_y.

Also (A²)_{y,x}=128δ_{y,x}−8(−1)^Q(y+x)=128δ_{y,x}−8A_{y,x}. Hence, for d_y=1−Z_y/2,

    m₋=(A+8I)(12−4Z)/128 = 1/2 + (A+8I)d/16.

Here Z in the vector formula denotes the 120 entries Z_y. Every entry of (A+8I)d must be one of **−8,8,24**, since the only allowed m₋ entries are 0,1,2.

The chart origin need not be the true origin. Every affine identification sends the true origin to a chart point o with Q(o)=0, so all 136 such choices are tested, without requiring that each is realizable. In chart coordinates replace the exponent by B(y+o,x+o), which is also Q(y+x+o) for y,x∈Ω. The C++ test applies the length-256 unnormalized transform to d extended by zero, reads at frequency B(y+o), and multiplies by the sign (−1)^B(y+o,o). The Python test instead forms each matrix explicitly from Q(y+x+o), uses exact integer bit counts for every entry of its square, and checks the allowed values without using a transform.

## 6. Counts and scope

| h₀ | d | s | parameter leaves | Gram-feasible leaves | zero-count tables | origin tests | surviving |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0 | 12 | 4,903 | 0 | 0 | 0 | 0 |
| 4 | 1 | 16 | 50,744 | 0 | 0 | 0 | 0 |
| 4 | 6 | 20 | 610,416 | 10,290 | 20,640 | 2,807,040 | 0 |
| 2 | 0 | 8 | 9,024 | 0 | 0 | 0 | 0 |
| 2 | 1 | 16 | 92,010 | 1,152 | 1,152 | 156,672 | 0 |

The 21,792 tables are **all** the Gram-feasible zero-count arrays in the chosen charts and parametrization, not a sample or an extra orbit reduction. They are necessary data, not realizations by Sidon sets. Charts and affine-selector representatives were justified above; the origin tests explicitly reintroduce all 136 possible offsets for each table. The Python check also finds 21,792 distinct (chart,table) pairs. The rows of `tables.txt` are h₀, d, δ, followed by 120 digits for Z_y/2 in increasing packed-coordinate order on Ω. The C++ log lists the parameter counts by (rank of the three nine-bit top parts, 2m+w), followed by the Gram tests indexed by δ. The zero surviving count rules out a surjective ℓ in the stated even-part positive-bias case.

The [reproduction archive](sidon12-size76-rank-eight-positive-even-parts-20261212.zip) has SHA-256 `2fbcc47cb472a81e7570eb2ec9c98f9b6b0e1768565865ebcba3891d49d903c9`. See the [independent replay](INDEPENDENT-REPLAY.txt). The repository copy of the input note links to a publicly readable proof of its affine-section identity; the archived note cites that identity by its original archive member name.
