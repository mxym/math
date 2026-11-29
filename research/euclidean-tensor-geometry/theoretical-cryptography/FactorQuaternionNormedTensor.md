# Four-real-dimensional norm tensors: a quadratic-query exact and stable evaluator

This restricted constructive criterion concerns deterministic simulation of a logical qubit. It does **not** give a compilation of arbitrary BQP circuits, or decide P versus BQP. In particular, the full norm identity below is a hypothesis, not something certified by the quadratic list of queries.

## 1. Norm rigidity

Let \(F:(\mathbb R^2)^n\to\mathbb R^4\) be real multilinear and identify its output, by any fixed real isometry, with a quaternion. Write \(v_i=(a_i,b_i)\) and assume
\[
          |F(v_1,\ldots,v_n)|^2=\prod_i(a_i^2+b_i^2)
\tag{1}
\]
for all real inputs. There are a unit quaternion \(Q_0\), unit pure imaginary quaternions \(U_i\), and a permutation \(\pi\) such that
\[
       F(v_1,\ldots,v_n)
       =Q_0(a_{\pi(1)}+b_{\pi(1)}U_{\pi(1)})\cdots
               (a_{\pi(n)}+b_{\pi(n)}U_{\pi(n)}).
\tag{2}
\]
The converse is quaternion norm multiplicativity. In particular, (2) uses every variable exactly once, including when the factors commute or coincide.

**Proof.** Use the quaternion matrix model
\[
 Q(u,v)=
 \begin{pmatrix}u&-\bar v\\ v&\bar u\end{pmatrix},\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
These matrices are fixed by \(X\mapsto J\bar XJ^{-1}\) and have determinant \(|u|^2+|v|^2\). Set \(z_i=a_i+\mathrm i b_i,\ w_i=a_i-\mathrm i b_i\) and regard them as independent polynomial variables. In this ring the bar conjugates coefficients **and** interchanges \(z_j,w_j\) for every \(j\). Equality on all real inputs is a polynomial identity because \((a,b)\mapsto(z,w)\) is a nonsingular complex linear change. The matrix \(Q=Q(F)\) has separate homogeneous degree one in each pair, is fixed under the indicated involution, and satisfies \(\det Q=\prod_j z_jw_j\).

For \(n>0\), fix any \(i\) and expand \(Q=z_iA+w_iB\), with \(B=J\bar AJ^{-1}\). Setting \(w_i=0\) or \(z_i=0\) gives \(\det A=\det B=0\); neither matrix vanishes, since the determinant contains \(z_iw_i\). Over the complex polynomial ring in the other pairs, \(A=pq^\top\) with polynomial two-vectors \(p,q\). Indeed, divide a nonzero column by the greatest common divisor of its entries, giving a primitive column \(p\); every column is a rational scalar times \(p\) by rank one over the fraction field, and a reduced denominator would divide all entries of \(p\), so each scalar is a polynomial.

For any nonzero product of polynomials, the minimum and maximum degree in a chosen pair of variables are the sums of the respective degrees, since products of extremal homogeneous parts do not vanish. Thus, if the product is homogeneous, both factors are homogeneous in that pair. Every nonzero entry \(p_rq_s\) has degree one in every remaining pair; fixing a nonzero component of \(q\), or of \(p\), gives the same respective pair-degrees for all surviving components. In every pair the split is \((1,0)\) or \((0,1)\). Hence \(p\) and \(q\) depend on disjoint sets \(P,S\) partitioning the variables other than \(i\). This is the key use of **separate degree one**, not merely total degree or a separated determinant.

There is now an exact matrix identity
\[
  Q=[\,p,J\bar p\,]\,
       \begin{pmatrix}z_i&0\\0&w_i\end{pmatrix}
       \begin{bmatrix}q^\top\\ \bar q^\top J^{-1}\end{bmatrix}.
\tag{3}
\]
Both outside factors are quaternion matrices for real inputs; the second row on the right is \((-\bar q_2,\bar q_1)\). Their determinants are, respectively, \(\|p\|_2^2\) and \(\|q\|_2^2\). The determinant identity divided by \(z_iw_i\), and the disjoint variable sets, show that each outside determinant is a positive constant times the product of the square norms on its own set. More explicitly, evaluating all their variables at \(e_0=(1,0)\) forces both determinants positive and their product one; fixing one factor's variables at \(e_0\) gives the formula for the other. Scale the two outside factors by reciprocal positive constants to give each identity (1), preserving (3). Each is again a normed multilinear quaternion map, now with fewer variables. Induct, using a constant unit quaternion for the empty set and \(\mathrm{diag}(z_i,w_i)\) for \(a_i+b_i I\), where \(I\) is a fixed quaternion imaginary unit. Collect constants at the far left by conjugations of the intervening imaginary units, which preserve their length and pure imaginary form. This proves (2). The factorization argument is an existence proof; the evaluator does not expand or factor a polynomial.

## 2. Uniform extraction from radius two

For a subset \(T\), write \(F_T\) for the value with \(e_1=(0,1)\) at sites of \(T\) and \(e_0\) elsewhere. From (2),
\[
             Q_0=F_\varnothing,\qquad U_i=\overline{Q_0}F_{\{i\}}.
\]
For each pair whose products \(U_iU_j,U_jU_i\) differ, match \(\overline{Q_0}F_{\{i,j\}}\) to the two products to learn which precedes which. Ignore commuting pairs. The directed constraints are acyclic by (2). Any topological order works: change one linear extension to another by moving the desired first available vertex leftwards across incomparable vertices, then induct. Incomparable vertices must commute, so every adjacent swap is an identity. Evaluation after reconstruction takes \(n\) quaternion factors.

The cost is exactly \(1+n+\binom n2\) queries, \(O(n^2)\) constant-dimensional arithmetic operations and graph work, and \(O(n)\) quaternion operations for each evaluation. If the entries and input are in a fixed-degree explicitly represented algebraic field with polynomial bit length, the total bit cost is polynomial when each requested entry is polynomial-time computable in the same uniform model. In a fixed basis take common denominators with the multiplication table once per factor; their bit lengths add across a product, and the bounded-dimensional integer coefficient sizes grow at most exponentially in the summed bit lengths, hence have polynomial bit length. There is no need to discover the factors of a complex polynomial, choose a nonuniform order, or exactly compare an unspecified real oracle.

### Robust extraction for noisy entries of an exactly normed tensor

Suppose each queried quaternion \(\widehat F_T\) differs from \(F_T\) by at most \(\epsilon\) in Euclidean norm, including the empty coefficient, and \(0<\epsilon\le 1/(6n+2)\) and \(\epsilon\le 1/8\). Set \(\widehat U_i=\overline{\widehat F_\varnothing}\widehat F_{\{i\}}\), and similarly \(\widehat V_{ij}=\overline{\widehat F_\varnothing}\widehat F_{\{i,j\}}\). Since true basis values are unit, the errors of these estimates are at most \((2+\epsilon)\epsilon\le3\epsilon\). Each predicted product \(\widehat U_i\widehat U_j\) or its reverse has at most \(6\epsilon+9\epsilon^2\le8\epsilon\) error. Insert an edge only if exactly one ordered prediction is within \(12\epsilon\) of \(\widehat V_{ij}\). The true order always meets this test, so no inserted edge is incorrect. If no edge is inserted, both distances are at most \(12\epsilon\), and the true commutator has norm at most \(11\epsilon+12\epsilon=23\epsilon\) by applying the reverse residual bound to the actual pair coefficient.

Compare the extracted order with a true order by at most \(\binom n2\) adjacent swaps of incomparable variables (the leftward moves described above swap each pair at most once). With normalized real inputs all *true* factors have unit norm; a swap changes their product by at most \(|b_i b_j|\,|U_iU_j-U_jU_i|\le23\epsilon\). In the extracted order replace the true factors by the approximate factors and \(Q_0\) by \(\widehat F_\varnothing\). The factors change by at most \(3\epsilon\) each, and replacing them and the leading constant telescopes to at most
\((1+\epsilon)(1+3\epsilon)^n-1\le2(3n+1)\epsilon\). Thus the output error, uniformly over all unit-circle input pairs, is at most
\[
                  \big(23\binom n2+6n+2\big)\epsilon .
\tag{4}
\]
Use squared distances to insert edges with rational estimates; no numerical equality or axis normalization is required. With normalized angles approximated separately to precision \(\delta_i\), replacing the true inputs by nearby unit inputs costs at most \(\sum_i\delta_i\) by norm multiplicativity and telescoping. One may use rational unit-circle approximants (for example, the rational stereographic formula on an appropriate half-circle). This result concerns noisy **queries of a truly normed tensor**, or data promised close to one; it does not infer the norm identity from noisy probes. For \(n\ge3\), adding \(c\,b_1b_2b_3\prod_{j>3}a_j\) to any normed tensor leaves the entire query list unchanged, and a suitable quaternion \(c\) changes the norm at \(T=\{1,2,3\}\).

## 3. One logical qubit: exact uniform stabilized branches

For a concrete circuit application, let \(\Pi\) be any specified signed stabilizer code projector on \(n\) physical qubits with \(n-1\) independent checks, and let \(D:\mathbb C^2\to\mathrm{im}(\Pi)\) be a Clifford code isometry with a fixed global phase. Supply an explicit check tableau and a Clifford decoder (or synthesize the latter by binary symplectic elimination). Suppose every nonidentity unsigned check word has at least one \(X\) site. At inputs \(\psi_i=a_i|0\rangle+\mathrm i b_i|1\rangle\) with \(a_i,b_i\) real, \(\langle\psi_i|X|\psi_i\rangle=0\). Expanding the projector into its signed check words gives
\[
        \big\|\Pi\bigotimes_i\psi_i\big\|^2
        =2^{-(n-1)}\prod_i(a_i^2+b_i^2).
\tag{5}
\]
Consequently \(F=2^{(n-1)/2}D^\dagger\bigotimes_i\psi_i\) satisfies (1), with real output dimension four. This conclusion holds for *each* signed syndrome. Conversely, for a fixed product whose local \(Y,Z\) moments are both nonzero and whose \(X\) moments vanish, exact uniformity of the entire syndrome implies the hypothesis by binary Fourier inversion and product moment factorization. The evaluator here only requires the promised property; the linked Pauli-specific result also gives polynomial-time recognition for these tableaux.

For a basis query the physical state is \(\mathrm i^{|T|}|T\rangle\). The two requested coordinates are specified computational amplitudes of the Clifford decoder, with the common phase kept; they are evaluated by binary stabilizer quadratic-form sums in polynomial time, not by preparing or postselecting a quantum state. For example, for a Clifford synthesis using \(H,S,\mathrm{CNOT}\), introduce a bit at each Hadamard and propagate basis labels as affine functions. Fix the output string by affine linear equations and sum \(\mathrm i^{q(t)}\) over the solution space with a known power of \(2^{-1/2}\), where \(q\) is a quadratic form modulo four with even cross coefficients. In a triangular elimination, an odd linear coefficient on a selected variable sums to \(1\pm \mathrm i\) times another allowed phase (depending on the parity of its adjacent variables); an even coefficient imposes a linear parity equation times \(2\). Substitution preserves the quadratic form with even cross coefficients, so no exponential enumeration is needed. Scaling by \(2^{(n-1)/2}\) and adjoining fixed magic angles still uses a fixed-degree algebraic field. For polynomially specified measurement basis or effect \(0\le E\le I\) on the logical qubit, contract the two amplitudes with \(E\). For a unit logical vector estimated to norm error \(\eta\), the effect probability error is at most \(2\eta+\eta^2\), plus any effect approximation error times the approximate vector's squared norm. Hence the error can be made smaller than a given inverse-polynomial gap in deterministic polynomial bit time when angle/entry/effect approximations are efficiently available.

The exact uniform one-logical-qubit application overlaps the existing [cut-rank result](FactorOneLogicalMagic.md) in the Pauli setting. The algebraic criterion and stable coefficient reconstruction do not require a graph, stabilizer tensor, or a Pauli circuit: any uniformly coefficient-accessible map in (1) qualifies. There is no demonstrated uniform compiler from arbitrary BQP to such a norm identity with tractable entries and preserved readout gap. Real dimension four is used in (3) via the rank-one specialization of a \(2\)-by-\(2\) matrix; the proof does not extend to arbitrary dimension.

## Relation to primary sources

* Grzegorzewski, [Factorization of multivariate quaternionic polynomials](https://doi.org/10.1016/j.jsc.2026.102579), develops general multivariate factoring methods and discusses fixed-axis factors; its public abstract is not an exclusion of possible overlap with the restricted factorization (2). Lercher, Scharler, Schröcker and Siegele, [Factorization of quaternionic polynomials of bi-degree (n,1)](https://doi.org/10.1007/s13366-022-00629-z), study the bivariate setting with one arbitrary degree; [the multiplication-technique paper](https://arxiv.org/abs/2105.08500) describes the obstruction to deducing arbitrary bivariate factorization from separated norms alone. The scope here is separate degree one in **all** binary homogeneous inputs; the focus is the low-query evaluator and its stability, not a priority claim about quaternionic factorization.
* Laneve and Wolf, [On multivariate polynomials achievable with quantum signal processing](https://arxiv.org/abs/2407.20823), analyze protocols with potentially repeated variable powers and related decomposition criteria. Equation (2) is a homogeneous once-per-input result with a variable-specific rotation axis, not an assertion about those higher-degree protocols.
* Dehaene and De Moor, [Clifford group, stabilizer states, and linear and quadratic operations over GF(2)](https://arxiv.org/abs/quant-ph/0304125), give quadratic-form descriptions for stabilizer and Clifford coefficients. The amplitude extraction uses that classical calculation, not an assumption that arbitrary BQP amplitudes are efficiently readable.

### Exact replay

Run `python3 verify_factor_quaternion_normed_tensor.py` in ordinary mode. The replay checks quaternion identities through an independent Gaussian-rational matrix representation, substantial exact/noisy reconstruction examples, and the low-coefficient non-certification example. The proof, not the finite samples, gives the universal statements.
