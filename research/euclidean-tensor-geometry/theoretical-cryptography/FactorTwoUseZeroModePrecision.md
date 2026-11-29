# A static two-use exact hardness threshold and an additive algorithm

This note separates exact and additive simulation in the shared-angle one-bit zero-mode problem of [FactorBoundedAngleZeroModes](FactorBoundedAngleZeroModes.md). The circuits are nonadaptive, have stabilizer input and one terminal Pauli measurement, and have independent uniform angle labels. Already two occurrences per label suffice for exact counting hardness, even with the two occurrences consecutive among the angle gates. A broad two-stage subfamily containing the reduction has a deterministic additive approximation scheme. Neither result settles bounded-error simulation of arbitrary twice-used phases or P versus BQP.

## 1. A two-use stochastic Pauli shear

For a Hermitian Pauli $P$, write $U_P(\theta)=\exp(i\theta(I-P)/2)$. It uses one single-qubit $T_\theta=\operatorname{diag}(1,e^{i\theta})$ phase gate with fixed Clifford conjugation, by sending a single-qubit $Z$ to $P$. The inverse likewise uses one occurrence, since $XT_\theta X=e^{i\theta}T_\theta^{-1}$. Scalar phases cancel in conjugation.

The encoded Pauli words are $R=X^w$, labelled by bits $w$, with one bit $w_0=1$ always present; initialize the backward Pauli propagation with $X_0$. A fresh output bit $j$ has $w_j=0$. Let $P=Z^u$ be supported on older bits, and put $Q=P X_j$. These two Pauli axes commute. Apply in the circuit the pair $V(\theta)=U_Q(\theta)^{-1}U_P(\theta)$ with one fresh shared angle label. Its backward, averaged channel on the Pauli word is
\[
 \mathbb E_\theta V(\theta)^\dagger R V(\theta)
 =
 \begin{cases}
 R,&u\cdot w=0,\\[2pt]
 (R+X_jR)/2,&u\cdot w=1.
 \end{cases}
\]
Indeed, the two axes both commute or both anticommute with $R$. In the latter case the two conjugations give the cosine–cosine term $\cos^2\theta R$, two mixed terms of zero mean, and the sine–sine term $i(-i)\sin^2\theta\, PQR=\sin^2\theta X_jR$. The formula also holds for the zero affine form, which needs no gate. The use of inverse on one axis is important for the sign.

Consequently arbitrary successive rules
\[
 w_j=b_j\ell_j(w_{<j}),\qquad b_j\text{ independent fair bits}
\]
are implementable in the backward Pauli-label distribution, in reverse gadget order in the circuit. Any affine binary form $\ell_j$ is available by using the anchor bit. All path coefficients are nonnegative and sum to one. This is an exact average identity, not the assertion that every individual-angle Pauli remains X-only. The evolution has no outcome-dependent quantum operations.

For a matrix $D$ and target $e$, the terminal expectation of each Pauli label can be made $\mathbf1[Dw=e]$ where $w$ here excludes the anchor. Use the input state $|K\rangle=|K|^{-1/2}\sum_{x\in K}|x\rangle$ for the binary subspace $K=\ker[e\ \ D]$. This is a stabilizer state preparable by binary elimination using Hadamards and a reversible linear CNOT network. Translation by $X^{(1,w)}$ preserves $K$ or maps it to a disjoint coset. An added fixed input $Z$ Pauli permits a sign $(-1)^{\ell(w)}$ if desired. A final Clifford converts $X_0$ to the required final computational bit. Thus $2p_+-1$ is the expectation of the indicator, or of the signed indicator when specified.

## 2. Exact counting hardness at maximum multiplicity two

First generate $n$ free fair bits $x_i$ with $\ell_i=1$. Then generate test bits
\[
 y_j=b_j(A_jx+c_j)
\]
for the rows of a binary affine map. Ask for every $y_j=0$ by taking $|0\rangle$ on all these wires and $|+\rangle$ on the anchor and the free-bit wires. The resulting measured bias is exactly
\[
 Z(A,c)=2p_+-1 = 2^{-n}\sum_{x\in\mathbb F_2^n}
                              2^{-\operatorname{wt}(Ax+c)}.
\]
It has at most the number of rows plus $n$ binary denominator digits, not an oracle precision beyond polynomial bit length.

For a 3-CNF formula on $n$ variables, add for each clause the seven rows given by all nonempty subset XORs of its three (possibly negated) literal bits. For a triple of all zeroes these rows have weight zero; for every other triple the weight is exactly four (a nonzero binary linear functional on eight subset indicators is one on four of them). Thus the total affine weight for all $m$ clauses is $4s(x)$, where $s(x)$ is the number of satisfied clauses. Repeat every row $R=n+1$ times, with independent labels. Let $u_j$ count the assignments of unreplicated weight $j$ and $t=7m$ be the number of unreplicated rows. Then
\[
 2^{n+Rt}Z(A_\mathrm{rep},c_\mathrm{rep})
       =\sum_{j=0}^{t} u_j\, (2^R)^{t-j}.
\]
All digits are at most $2^n<2^R$. A single exact value recovers $u_{4m}$, the number of satisfying assignments, by integer shifts and masks. Angle axes have support at most five in this reduction (up to three variables, the anchor, and the fresh bit); the pair remains consecutive in the sequence of phase gates. The circuit size, computing its description, and the exact rational postprocessing all have polynomial bit cost. This proves #P-hardness under a one-query polynomial-time metric reduction.

The numerator $2\cdot4^d\,p_+$ for $d$ independent labels is in #P for all circuits of multiplicity at most three: guess the four Clifford grid values independently and one extra fair bit. For any fixed grid tuple, stabilizer simulation gives the Pauli outcome probability as $0$, $1/2$, or $1$, so the extra bit implements it exactly. Thus the corresponding exact numerator problem is #P-complete already at maximum multiplicity two, while multiplicity at most one is in FP by the direct dephasing rule. Exactness here is not standard bounded-error one-bit decision.

Even constant relative accuracy of the **bias** above is NP-hard. Complement the seven rows in each clause so that the affine weight is $3m+4(m-s(x))$ and repeat $R=n+1$ times. A satisfiable instance has $Z\ge 2^{-3mR-n}$; an unsatisfiable instance has $Z\le 2^{-3mR-4R}$. A value with relative error at most $1/3$ distinguishes these. This is not relative hardness of $p_+=(1+Z)/2$ and does not establish a constant additive gap.

## 3. Deterministic additive scheme for arbitrary terminal affine tests after two stages

For the same two stages $x$ uniform, $y_j=b_j(A_jx+c_j)$ with independent fresh $b_j$, now take an arbitrary terminal test
\[
 B x+C y=e.
\]
Let $C_j$ be column $j$ of $C$. For a fixed $x$, the random vector $Cy$ is uniform on
\[
 S(x)=\operatorname{span}\{C_j:A_jx+c_j=1\}.
\]
Every affine condition on $x$ is handled by binary Gaussian elimination. Keep a node consisting of a nonempty affine subspace $\mathcal U$ of possible $x$, its probability mass $2^{\dim\mathcal U-n}$, and a subspace $L$ of columns known to be active throughout $\mathcal U$. First enlarge $L$ by all $C_j$ whose affine forms are identically one on $\mathcal U$. Then:

- If every column outside $L$ has its form identically zero on $\mathcal U$, $S(x)=L$ throughout the node. Calculate the mass of $x\in\mathcal U$ with $e-Bx\in L$ by linear elimination, and multiply by $2^{-\dim L}$. This is the **exact** contribution of the node.
- Otherwise choose an outside column whose form is nonconstant on $\mathcal U$, and split on that form. Each child has half the mass. The zero child keeps $L$ and the one child gains at least one dimension. Both children are affine, with uniform conditional $x$.

A node of mass $a$ contributes at most $a\,2^{-\dim L}$, since the conditional probability at any $x$ is at most $2^{-\dim S(x)}$. The total of this bound on both children of any split node is at most $(3/4)a\,2^{-\dim L}$; automatic additions can only decrease it further. Dropping unresolved nodes after $D$ splits on any branch therefore loses at most $(3/4)^D$ globally. Summing closed nodes gives a certified lower estimate and the tail bound gives an upper estimate. Take the least $D$ with $3^D\le\epsilon\,4^D$, using exact integer arithmetic for rational requested tolerance. The deterministic time is
\[
 \operatorname{poly}(\text{input bit length},\log(1/\epsilon))\,
 O\!\left(\epsilon^{-\log 2/\log(4/3)}\right).
\]
All contributions are dyadic with polynomial bit length. For a signed affine test, split into its positive and negative affine cases, approximate each with tolerance $\epsilon/2$, and subtract. This proves a fully polynomial additive scheme for the bias and hence also for the final probability.

As a quick special case, for the all-zero test $y=0$ with $r=\operatorname{rank} A$, the independent affine row forms give $Z(A,c)\le(3/4)^r$. Enumeration of the $2^r$ affine image points below the same cutoff is also sufficient. The column-span algorithm is more general: it tolerates arbitrary affine endpoint, repeated row forms, and cancellation via a signed terminal character.

## References and scope

- Valiant, [The Complexity of Enumeration and Reliability Problems](https://doi.org/10.1137/0208032), for counting complexity; Creignou and Hermann, [Complexity of Generalized Satisfiability Counting Problems](https://www.lix.polytechnique.fr/~hermann/publications/sat-abs.html), for generalized counting satisfiability.
- Vyalyi, [Hardness of approximating the weight enumerator of a binary linear code](https://arxiv.org/abs/cs/0304044), gives related classical weight enumerator hardness. Here the reduction embeds an affine enumerator into a normalized single-bit probability of a strictly two-use model, alongside its deterministic additive scheme. The proofs do not require a weight enumerator hardness theorem.
- Aaronson and Gottesman, [Improved Simulation of Stabilizer Circuits](https://arxiv.org/abs/quant-ph/0406196), supply the exact polynomial-time stabilizer simulation on the Clifford grid.
- No general multiplicity-two additive algorithm is inferred: later fresh controlled bits may depend on previous generated (nonuniform) bits, where conditioning on affine half-spaces need not halve the mass. General two-use circuits can additionally have interleaved labels and signed non-X Pauli paths. In particular #P-hard exact arithmetic and NP-hard relative bias do not contradict ordinary bounded-error deterministic simulation.

The companion `verify_factor_two_use_zero_mode.py` independently replays the two-use grid identity with Pauli matrices, checks exact counting and digit recovery, and checks small affine-span estimates on a fixed set of instances by exhaustively summing all outcomes.
