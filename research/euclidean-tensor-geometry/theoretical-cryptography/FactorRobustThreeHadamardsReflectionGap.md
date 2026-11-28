# Robust gap checking for the three-H reflection circuits

The [exact three-H lower bound](./FactorThreeHadamardsEigenstateGap.md) used a particular format: two explicitly addressed coordinate Hadamard reflections A,B, and their equal-weight selector circuit. Keep this entire format (not merely the hard clock family), but require a robust margin for the violating eigenvalue. The same format then has a **coNP-complete promise test** at every fixed rational margin 0<δ≤1/4. Membership also holds for inverse-polynomial δ under the corresponding size promise. This does not give a coNP upper bound for arbitrary three-H circuits.

Here the input is supplied as two reversible permutations of the register, each conjugating the same single direction H. This structurally specifies each coordinate matching and the order of its labeled pairs. The acceptance operator is M=((A+B)/2)² as before. The two promises are
```
VALID:  the spectrum is contained in [0,1/4] ∪ [3/4,1];
BAD:    some eigenvalue belongs to [1/4+δ,3/4−δ].
```
The exact task was PSPACE-complete on this same two-reflection format. These are different predicates; no unconditional separation of complexity classes follows. In particular this does not decide general BQP.

## 1. Why the two-reflection format reduces to cycles

A and B are signed-entry Hadamard involutions on pairs, with the order in each pair chosen by its addressing permutation. Their positive eigenvectors have two positive entries sqrt(h), sqrt(l), with h,l=(2±sqrt(2))/4, in the specified order. The two matchings on the raw labels form alternating even cycles, including an isolated doubly matched edge when the two pairings coincide. Walk along a cycle alternately applying the A and B partner operations; it visits an ordered cycle of A tiles. A tile is specified with one starting raw label and the orientation induced by that walk.

In the A and B positive-eigenvector bases the overlap C has two possible entries in a row, from its two raw labels. For an isolated doubly matched edge these are summed. A column likewise has at most two entries. Hence J=C Cᵀ acts by a real symmetric nearest-neighbor operator on each A-tile cycle, with 0≤J≤I. The one- and two-tile cases have the corresponding small matrices and can be read directly. The interior eigenvalues of M and J coincide as sets, by the two-projection identity in the exact theorem. All local entries of J can be listed and computed on request, in Q(sqrt(2)): the products of positive-eigenvector amplitudes are h,l, or sqrt(hl)=sqrt(2)/4. To enumerate any row, list its one or two B neighbors from its raw coordinates, then the one or two A neighbors of those B tiles and their overlaps. No enumeration of an entire long cycle is needed.

## 2. A certificate of length proportional to inverse margin

Finite residual tests of this kind are a special case of spectral inclusion by rectangular sections, as in [Chandler-Wilde–Chonchaiya–Lindner](https://arxiv.org/abs/2306.11138). The following elementary cutoff gives the particular uniform bound and shows why the boundary rows must be retained.

For any eigenvector v of J at λ on an N-cycle longer than 2L, with integer L≥8, take all translated tent multipliers F_a. The tent has values min(j+1,L−j) at j=0,…,L−1, and is zero elsewhere cyclically. Write
```
A_0 = Σ_j f(j)² ≥ L³/64,
B_0 = Σ_j |f(j+1)−f(j)|² ≤ L+1 ≤ 2L.
```
The first bound holds because at least L/4 sites have height at least L/4. The second follows from unit slopes and the L+1 possible nonzero differences. Translation gives exactly Σ_a ||F_a v||²=A_0||v||². Diagonal terms commute with each F_a; each row in the commutator has two possible contributions. Squaring with |u+w|²≤2(|u|²+|w|²), summing over all shifts, and using |J_(i,i+1)|≤1 yields
```
Σ_a ||(J−λ I)F_a v||² = Σ_a ||[J,F_a]v||² ≤ 4 B_0 ||v||² .
```
Thus one nonzero F_a v is supported on an interval of L tiles and has residual at most 23/L times its norm. When N≤2L we may instead use the full cycle, with zero residual. This proof only uses a bound on the neighbor entries, not on the diagonals.

To certify BAD, set L=ceil(512/δ). Guess a starting raw label; walk up to 2L sites to determine if its cycle is short, in which case choose the entire cycle, or else choose the first L sites of its oriented interval. Retain the interval and the two neighboring **output rows**. At a rational grid point t in [1/4+δ/2,3/4−δ/2], test whether the rectangular restriction of J−tI to the chosen columns (and all their nonzero rows) has least singular value ≤δ/4. A grid with mesh at most δ/8 suffices. Given a true λ in the central BAD interval, choose the interval from the cutoff: its residual at λ is at most δ/16, and evaluating at the closest grid point adds at most δ/8, passing the test. Conversely, under VALID the distance of every such t from the full spectrum is at least δ/2, so no restriction can produce this residual. Dropping the exterior output rows would fail this converse by admitting spurious boundary eigenvalues.

The verifier forms the small exact Gram matrix of the restriction and tests whether it has an eigenvalue ≤(δ/4)². This is a polynomial bit computation in the addressed input length and 1/δ, via exact inertia or positive-definiteness using leading principal minors in the fixed quadratic field. For instance the entries have polynomial bit length after clearing their rational denominators, exact determinant denominators and numerators have polynomial bit length by the product/sum determinant bounds, and Gaussian elimination or division-free determinants suffice. The only nondeterministic information is the starting label and the grid point. This proves the promise-coNP upper bound.

For hardness, given a classical formula F(x), take the same addressed pairs labeled by its Boolean input x for both matchings. Let A=H in a fixed order on each pair. For B keep that order when F(x)=0 and swap it when F(x)=1. The address permutation chooses the direction with one reversible classical computation of F(x). Equal order gives J eigenvalue one; opposite order gives (2 sqrt(hl))²=1/2, a robust BAD eigenvalue at any δ≤1/4. Thus unsatisfiability reduces to VALID, satisfiability to BAD, using exactly the same one-physical-H selector format.

The O(1/δ) support scale cannot in general be replaced by o(1/δ) for this particular interval-residual method. Take a long alternating matching cycle with p_i=h, q_i=l throughout in the notation of the exact theorem. Then J=I/4+(S+S⁻¹)/8 for the cyclic shift S; on a cycle of length divisible by four, λ=1/4 is an eigenvalue. For a vector supported on a short interval, rotate to avoid the wrap and extend by zero. On each parity subsequence, alternating signs turn the nearest-neighbor sum into a first difference of a sequence of length at most L. Cauchy–Schwarz applied to the telescoping reconstruction from a boundary zero gives ||w||≤(L+1)||Δw||. Thus every vector on L consecutive sites has residual at least ||v||/[8(L+1)] at λ. This is a sharp-order statement about local residual witnesses at a known target, not a running-time lower bound or a bound on algorithms reading the input descriptions.

## 3. How close the exact-hard circuit gets to the threshold

For completeness one can quantify the difference between this robust promise and the earlier exact reduction. Use the marked cycle and its transfer T,D from the exact theorem. Let a,b count the forward ordinary periods between the two marks. For the clock reduction, these counts differ by a constant and both are of order the history length. The unique J eigenvalue λ in (1/4,3/4) on the two-mark spine satisfies, for large enough min(a,b),
```
6^(−4(a+b)−3)/8  ≤  λ−1/4  ≤  C (5−2 sqrt(6))^floor((min(a,b)−4)/3)
```
with a universal C. Hence the excess is exponentially small in the addressed history length in these instances. Since that history length may itself be exponential in the work-configuration bit count, a threshold check at only inverse-exponential accuracy in those bits would not certify them.

For the upper bound, take the infinite ordinary periodic chain with one inserted D. At t=1/4 the two boundary-state eigenvalues of T are −ρ and −ρ⁻¹ where ρ=5−2 sqrt(6)∈(0,1). Select a nonzero boundary state on the growing-forward line just before the D. To the left it decays by ρ per period; D swaps it to the decaying-forward line for the right side, since DTD⁻¹=T⁻¹. The local formulas converting boundaries to the x variables are fixed finite linear maps, so this gives a nonzero square-summable solution of (J−I/4)x=0 decaying at that rate on both sides. It is nonzero because the coupled singular equations at λ=1/2 force y=0 if x=0. Its norm on some fixed neighborhood of D is strictly positive.

In a two-mark cycle fit one truncated copy around each mark, retaining R=floor((min(a,b)−4)/3) periods on each adjacent side. They have disjoint supports for positive R, and agree with the infinite one-mark operator there. Outside a fixed number of rows at the truncation edges the residual vanishes. The norms of the residuals of the normalized truncated copies are O(ρ^R), since both the last retained and first omitted amplitudes are of that order. Their two-dimensional span has residual norm at most sqrt(2) times this bound. If the spectral projection onto the closed O(ρ^R) window about 1/4 had rank less than two, some vector of this span would be orthogonal to it, contradicting the residual bound (take a slightly larger universal constant). The ordinary principal matrix deleting both D's has no eigenvalues in (l,h), by its opposite-sign H/L diagonal Schur argument at every t∈(l,h). Interlacing or the two-dimensional inertia correction gives at most two eigenvalues of the full J in (l,h). For large R the small window is contained there, and therefore contains the unique violation found by the exact theorem.

For the lower bound, restrict the actual three-H acceptance matrix M to the physical labels of this one spine, dimension d=4(a+b)+4. The matrix 8M−2I is an integer matrix, as every accepted amplitude is an integer divided by sqrt(8). It is nonsingular: the overlap count excludes eigenvalue 1/4 and the unmatched projection endpoints cannot contribute it. All its eigenvalues have absolute value ≤6. Their product is a nonzero integer, so each has absolute value at least 6^(−d+1). One of them is 8(λ−1/4); the result follows.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_reflection_gap_robust.py
```
The finite companion checks the cutoff and residual inequalities and the matching-orientation hardness blocks. The earlier exact checker handles the nontrivial lower-inertia transfers.
