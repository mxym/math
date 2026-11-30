# A common monomial basis for Pauli cubes, and deterministic simulation at bounded Boolean degree

A basis-free extension of the [common control plane compiler](FactorPauliCubeControlCompiler.md). The new gauge does **not** require common conserved controls. Finding the gauge is exact polynomial-time recognition. Deterministic approximation additionally needs a bounded Boolean-degree certificate for the chosen gauge. Neither statement applies to all real Clifford–CCZ circuits.

## 1. Exact gauge recognition

Use the earlier signed-Pauli flattening: slide the real Clifford gates to the output, retaining the order of the conjugated CCZ occurrences. A cube is \(G_j=I-2\Pi_j\), where \(\Pi_j\) projects onto the simultaneous \(-1\) eigenspace of its three independent commuting signed Pauli axes. Let \(S_j\) be its three-dimensional label space in the real Pauli space \(\mathbb F_2^{2n}\). The bilinear commutator pairing is denoted by \([\, ,\,]\); its quadratic form \(q(a,b)=a\cdot b\) vanishes on every \(S_j\). Include the output Clifford in the specified final Pauli \(O\). We can optionally require that this observable be diagonal in the chosen gauge.

**Proposition 1.** It is decidable in deterministic polynomial time whether there is one real Clifford change of basis taking every listed cube to a signed permutation of the computational basis. A change of basis can be output at the same cost. The same is true if \(O\) must also become diagonal.

First, for one cube in the coordinate basis, let \(r\) be the rank of the X projection of \(S_j\). The cube is monomial if and only if \(r\le1\), or equivalently if at least two label dimensions of the cube are diagonal. To see this, use two subgroups of the Pauli projector: the diagonal kernel of the X projection, and its cosets with distinct X shifts. On a basis word satisfying all the diagonal constraints, each coset gives a nonzero projector entry of magnitude \(2^{-r}\), since the diagonal factors agree with their prescribed eigenvalues. Such words exist: the independent diagonal labels give consistent affine constraints. Outside these words the projector column vanishes. For \(r=0\) the cube is diagonal, and for \(r=1\) a nontrivial active column has one unit-magnitude shifted entry and zero diagonal entry. For \(r\ge2\) every active column has the diagonal entry \(1-2^{1-r}\ne0\) and all \(2^r-1\) nonzero shifted entries. Thus no choice of signs evades the rank test.

Equivalently, select a two-dimensional plane \(K_j\subset S_j\) for each cube, with all selected planes pairwise commuting. If the readout must be diagonal, also require \([O,K_j]=0\). A real Clifford taking the span of the planes, and possibly the label of \(O\), to coordinate Z axes exists and is efficiently constructible as in the previous note: the full span is totally singular. Conversely, the original labels sent to coordinate Z axes by any valid gauge give precisely such planes. In contrast to the previous compiler, there is no requirement that \(K_i\) commute with the **whole** \(S_j\).

In a chosen basis of \(S_i\), describe its two-plane as \(\ker\ell_i\), with \(\ell_i\) one of the seven nonzero linear functionals. Write \(M_{ij}\) for the three-by-three matrix of commutator pairings. Its rank gives the following exhaustive possibilities.

- Rank zero adds no constraint.
- Rank one gives \(M_{ij}=\alpha\beta^{\mathsf T}\) for nonzero binary vectors. The condition is the positive disjunction \((\ell_i=\alpha)\lor(\ell_j=\beta)\).
- Rank two gives a partial bijection on three possible \(\ell_i\)'s and three possible \(\ell_j\)'s. Indeed \(M_{ij}(\ker\ell_j)\) must lie in the line spanned by \(\ell_i\); thus \(\ker\ell_j\) must contain \(\ker M_{ij}\), and the three possible such planes map to the three distinct lines of \(\operatorname{im}M_{ij}\). Each line dictates exactly one \(\ell_i\).
- Rank three is impossible: the image of a two-plane has dimension two and cannot lie in a line.

A nonzero form \([\,\cdot\,,O]|_{S_i}\) specifies a forced single \(\ell_i\). A zero form imposes nothing.

Make the graph of rank-two constraints and contract its connected components **at the level of decisions**. For each component, choose a root and try its seven labels. Propagate each along every rank-two edge; reject an absent image or contradictory propagated labels. If the component is nonempty and every root label fails, report no. For a surviving component the list of assignments is small, and at any fixed vertex, the label determines at most one listed assignment (the partial maps on any path are injective). A rank-one clause therefore translates to a positive disjunction of two component-assignment variables or a unit clause or an immediate contradiction. The readout conditions translate to units or immediate contradictions.

Add pairwise negative clauses enforcing *at most one* assignment per component. **Do not add a long at-least-one clause.** Every translated positive clause is already satisfied in any solution to this 2-SAT system. If some component has no variable set true, choose any one of its surviving assignments, setting just that variable true. This cannot spoil a positive clause, nor violate at-most-one within that component. Thus the completed assignments give precisely the desired common gauge. There are at most seven variables per component, and the recognition plus real Clifford synthesis takes polynomial time in the explicit gate count and width. The argument also covers an empty retained list.

## 2. Ordered Boolean-degree certificate

Use the chosen common gauge. In it each retained cube takes the form
\[
|y\rangle\longmapsto(-1)^{w_j(y)(c_j+b_j\cdot y)}\,|y+a_j w_j(y)\rangle,\qquad
w_j(y)=(u_j\cdot y+e_j)(v_j\cdot y+f_j).
\]
This follows by using the first two selected axes as diagonal tests; when both pass the gate is the signed third Pauli with the appropriate sign for reflection. Commutation of the original axes gives \(u_j\cdot a_j=v_j\cdot a_j=0\), so the two tests do not change when the enabled translation is reversed. The case \(a_j=0\) is an ordinary conditional sign. Coefficients and observable signs are computed with real \(X^aZ^b\) labels.

One may supply \(B\) specified exceptional occurrences not subject to Proposition 1. As before, expand each of them into its eight signed Pauli terms, with total coefficient mass \(5/2\). In any branch these gates give constant translations and affine signs, and stay in their original positions. We do not claim that the optimal set of exceptions can itself be found in polynomial time by this proposition.

To certify algebraic degree, process the retained gates in forward order, and separately in reverse order. For any parity \(c\cdot y\), maintain its valid degree majorant
\[
L(c)=\max\bigl(1,\{d_i:i\text{ previously processed},\ a_i\ne0,\ c\cdot a_i=1\}\bigr).
\]
Set \(d_j=L(u_j)+L(v_j)\), the degree bound on the current enable after composition with the preceding gates. A nonzero \(a_j\) enters the history with this grade. The sign degree bound for this cube is \(d_j+L(b_j)\); for each exceptional Pauli use its current sign parity's \(L(b)\). A branch's total signed-permutation map \(M_r\) thus has degree \(D_+\) for the coordinates of its permutation and \(P_+\) for its sign, using the maxima of these bounds; reversing gives \(D_-,P_-\) for \(M_r^\dagger\). The inverse signs may have different constants but not higher degree. Why this tracks the map: a current parity equals its original parity plus the constant shifts and exactly those prior enable polynomials whose translations have odd pairing with it. It is not an assumption that the current nonlinear images are affine. These grades may be conservative; for certification they can be capped at the desired fixed bound. They can be checked without expanding any resulting Boolean polynomial.

This certificate is insensitive to the physical circuit depth per se. For example, if the ordered enable-dependency graph, with an edge \(i\to j\) whenever an earlier translation pairs with either of the two later controls, has depth bounded independently of circuit size, all these bounds are constant. The reverse-order condition must in general be separately checked. We make no claim of optimizing the degree across all valid bases, or of certifying degree whenever cancellations happen to lower it.

## 3. Unamplified physical readout, including non-diagonal observables

**Theorem.** If \(D_+,D_-,P_+,P_-\) are bounded by constants, and \(B=O(\log(n+m))\) exceptional occurrences are supplied, the single specified signed readout has a uniform deterministic additive-\(\epsilon\) estimator polynomial in \(n,m,1/\epsilon\). If there are no exceptions and the readout is diagonal in the gauge, a bound just on \(D_+\) suffices. Recognition of the gauge is independent of these degree conditions.

The gauge-transformed input is a real stabilizer packet, with affine support \(A\) and sign given by a quadratic \(p(x)\). In particular its entries have magnitude \(1/\sqrt{|A|}\) on \(A\), with the same support in the bra and ket. Let \(M_r\) and \(c_r\) be the signed permutation and coefficient of branch \(r\). Rather than summing independent output words, follow the **single** signed permutation
\[
M_s^\dagger O M_r|x\rangle=(-1)^{g_{rs}(x)}|F_{rs}(x)\rangle .
\]
It contains the forward branch, the single Pauli, and the reverse second branch. Its relative map satisfies \(\deg F_{rs}\le D_+D_-\); its phase has degree at most \(\max(P_+,D_+,D_+P_-)\). The normalized paired moment is exactly
\[
\mathbb E_{x\in A}
  (-1)^{p(x)+p(F_{rs}(x))+g_{rs}(x)}
  \mathbf 1\{F_{rs}(x)\in A\}.
\]
There is no second free support variable and no support normalization factor greater than one. This is essential when the transformed input is entangled.

Write \(A=\{y:L y=b\}\) with independent affine constraint rows. The indicator, which can now involve nonlinear equations of bounded degree, satisfies
\[
\mathbf 1\{F_{rs}(x)\in A\}
=\mathbb E_{\lambda\in\mathbb F_2^{\operatorname{rows}(L)}}
(-1)^{\lambda\cdot (L F_{rs}(x)+b)}.
\]
Choose \(x\) as an affine image of uniform free coordinates. The resulting single ordinary Boolean bias in the input and multiplier variables has degree at most
\(\max(2,2D_+ D_-,P_+,D_+P_-)\). Evaluating a sign at a generator output needs only evaluating the two signed-permutation paths, the packet sign, and the linear constraints, not computing a potentially large ANF. For a diagonal readout and one branch, the map \(M^\dagger O M\) is diagonal: the branch phase cancels and the bias is just an output parity composed with the forward map, of degree at most \(D_+\).

Accumulate the signed branch-pair moments with coefficients \(c_rc_s\). Their total absolute mass is bounded by \((25/4)^B\); there are at most \(64^B\) of them. Apply [Viola's explicit fixed-degree generator, Theorem 2](https://www.cs.columbia.edu/~viola/papers/d.pdf) at additive bias precision \(\epsilon(4/25)^B\), and enumerate all its seeds deterministically. For fixed certificate degrees the seed length is \(O(\log(n+1)+B+\log(1/\epsilon))\); this is a complexity bound, not a claim about practical constants or speed. Numeric weights are dyadic with bit lengths polynomial in the input and precision. The physical readout error is at most \(\epsilon\), with half that error in the corresponding computational-basis acceptance probability. No exponential path normalization is omitted.

**Why recognition alone is not the desired simulation.** Without a degree condition, a common monomial interior includes arbitrary reversible Boolean circuits: use Toffoli, NOT, CNOT, and Clifford preparation of independent uniform bits in \(|+\rangle\), followed by a diagonal decision output. A uniformly polynomial deterministic bounded-error readout estimator for all those circuits would already imply \(\mathrm{P}=\mathrm{BPP}\) (indeed it would solve the corresponding promise problem of distinguishing two acceptance thresholds). Conversely, with a gauge and no degree condition, the paired-path expression is efficiently sampled: choose one affine input word uniformly and evaluate its signed contribution in \(\{-1,0,1\}\) for the one branch. This is the randomized rather than deterministic distinction. The low-degree condition is what enables the particular explicit derandomization above.

## 4. Exact controls and limitations

The normal checker validates the pair constraint table on all 512 binary three-by-three matrices. Across 720 recognition trials, including forced output diagonality and actual multi-cube symplectic embeddings, independent exhaustive seven-label search agrees (386 feasible, 334 infeasible). For a small rank-two triangle it verifies that individual compatibility is insufficient: propagating around the triangle can fail. Tests on 100 original physical circuits agree exactly with independent integer state-vector sums, with 31 non-diagonal readouts in the resulting gauges and 2,242 branch pairs. Truth-table Möbius differences also check the four degree bounds independently on those small circuits.

Two physical families test different requested scopes:

- **Strict separation from conserved controls.** For each \(i\), interpose consecutive Toffolis \(a_i,b_i\to c_i\) and \(c_i,f\to a_i\), with one common flag \(f\). Within each pair the flattened three-spaces have commutator rank two, independently of the initial Clifford. Across pairs they commute at the level of labels. The earlier conserved-plane deletion budget is exactly the number of pairs: each pair forces one deletion and keeping just one type succeeds. The new compiler uses no exception, recognizes a diagonal readout of the parity of all final \(a_i\)'s, and grades both map directions by 3 on the checked fixtures. Warm up each \(a_i=1,c_i=0\), make \(f,b_i\) independent fair bits, and take an even number of pairs. The measured parity is \(f\cdot\bigoplus_i b_i\), giving physical bias \(1/2\), even for 128 pairs on 385 wires. This is an analytic calibration, not a random state-vector approximation.
- **Long noncommuting order.** Alternate \(a_i,b_i\to y\) Toffoli and cubic sign \(y f d_i\) on a shared \(y\). Each consecutive pair fails to commute; with both enables active the operations on \(y\) are X and Z. Every variable is initially plus. The output \(X_y\) derivative of the accumulated sign is \(f\cdot\bigoplus_i d_i\): toggling the initial \(y\) preserves the final coordinate difference and contributes exactly that sign. The physical bias stays \(1/2\), including the 128 gate, 194 wire version. The certificate does not rely on the entire ordered list being short.

There is genuine forward/inverse asymmetry: a Toffoli chain updating \(x_i\leftarrow x_i+s_i x_{i-1}\) in increasing \(i\) has a degree-nine coordinate after eight links when \(x_1,\ldots,x_8=0\), but the inverse coordinate functions have degree at most two. A degree condition for one order does not generally certify the other.

Finally, the frozen repeated-matching 15-wire, depth-16 and 18-wire, depth-10 inputs each have opposite-axis instances of an identical cube support. Every such pair has rank-three pairing, so they are not covered by a zero-exception common monomial gauge. The disjoint repeated-mask count still forces at least 35 and 24 exceptions respectively in this *particular presentation*. This is not a complexity lower bound, and the theorem neither supplies a speedup on those inputs nor settles arbitrary BQP.

## 5. Prior art and replay

[Van den Nest, Simulating quantum computers with probabilistic methods](https://arxiv.org/abs/0911.1624) gives randomized expectation reductions for computationally tractable states and efficiently computable monomial circuits. [His monomial matrix formalism](https://arxiv.org/abs/1108.0531) treats broader monomial unitary state descriptions. Thus neither representing a real stabilizer by an affine signed packet nor following a basis word through monomial gates is new. The use of small bias for fixed-degree polynomials is due to Viola as cited above. This note contributes the explicit simultaneous gauge recognition by the three-by-three local ranks and 2-SAT, the ordered degree certificate including inverse and non-diagonal overlap, and checked separation from the prior conserved-plane criterion. No priority assertion is made.

Run in normal (not optimized) Python mode from this directory:
\[
\texttt{python3 verify\_factor\_pauli\_cube\_monomial\_compiler.py}.
\]
It imports the sibling control compiler checker and earlier signed-Pauli and affine guard helpers. The checks evaluate the exact finite identities and degree majorants; they do not enumerate the generator at the worst theoretical seed bound.
