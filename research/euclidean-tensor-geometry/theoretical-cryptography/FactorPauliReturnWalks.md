# A weighted nonbacktracking criterion for ordered Pauli-rotation amplitudes

Consider an explicitly ordered product of Hermitian Pauli rotations on \(n\) qubits,
\[
             V(\tau)=\prod_{e\in E}^{\rm in\ order}
              \frac{I+i\tau_e P_e}{\sqrt{1+\tau_e^2}},
       \qquad A=\langle 0^n|V(\tau)|0^n\rangle .
\]
The product order specifies the matrix product, rather than a commutativity assumption. The \(\tau_e\) are real rationals (or elements of a single fixed real algebraic number field with a specified real embedding); \(P_e=i^{u_e}X^{x_e}Z^{z_e}\) is a signed Hermitian Pauli described by binary \(x_e,z_e\) and \(u_e\) modulo four. Let each \(x_e\) have weight two and let the two positions be the endpoints of the edge \(e\) in a loopless multigraph \(G\). Distinct gates on the same pair are distinct edges. This graph describes bit flips, not necessarily the support of the full Pauli including \(Z\)-factors.

Fix a maximum graph degree \(\Delta\), rational constants \(R>1\), and \(0<\alpha<1\). The following conditions are checkable in deterministic polynomial bit time.

* **Phase condition.** Either Paulis on vertex-disjoint edges commute, or their ordered binary phase matrix is local modulo the incidence matrix as in Section 1.
* **Return-walk condition.** Choose nonnegative rational upper bounds \(w_e\ge|\tau_e|\) (use equality for rational angles). On the directed arcs of \(G\), define the nonnegative transition matrix
  \[
       T_{a,b}=\frac{R}{1-\alpha}\,w_b
          {\bf1}_{\operatorname{head}(a)=\operatorname{tail}(b)}
          {\bf1}_{b\ne\overline a},                            \tag{1}
  \]
  where \(w_b\) is the weight of the undirected edge underlying \(b\). The bar reverses the **same edge**, not another edge parallel to it. Require \(I-T\) invertible with \((I-T)^{-1}\mathbf1>0\) componentwise. For every vertex \(v\) require
  \[
       \frac{1-\alpha}{2}
       \sum_{a:\operatorname{tail}(a)=v}
         \left((I-T)^{-1}_{a,a}-1\right)
       \le \alpha .                                            \tag{2}
  \]
  The upper bounds may be supplied and verified along with the circuit description. No unknown output amplitude enters the checks.

Under these conditions \(A\ne0\) and there is a deterministic fully polynomial-time relative approximation scheme for the complex number \(A\), in the sense \(|\widehat A-A|\le\varepsilon |A|\). This includes boundary stabilizer states \(\langle\psi|V|\psi\rangle\) when a Clifford preparation of \(\psi\) is given and the *transported* Pauli labels satisfy the tests. The theorem does not give full-state simulation, arbitrary output amplitudes, or a classical simulation of all BQP circuits.

The criterion applies beyond a norm-wise small-angle regime: all rotations may have \(|\theta_e|=\pi/8\) on simple subcubic graphs of girth at least 60, for \(\tau_e=\tan\theta_e\). It also allows \(|\tau_e|=2\) on every edge of a nominated matching, with the remaining \(|\tau_e|\le1/20\), on subcubic graphs of girth at least 10. Both statements allow actual noncommuting Paulis.

## 1. Ordered phases and even supports

Put \(X=(x_e)_e\), the binary vertex-edge incidence matrix. For \(S\subseteq E\), let \(s\) be its incidence selector. Pauli multiplication in the given order gives
\[
 \left\langle0\left|\prod_{e\in S}^{\rm in\ order}P_e\right|0\right\rangle
  =
 \begin{cases}
 i^{\sum_{e\in S}u_e}(-1)^{\sum_{e<f,\ e,f\in S}z_e^T x_f},
                         &Xs=0,\\
 0,                     &Xs\ne0 .
 \end{cases}
\]
Indeed \(Z^{z_e}X^{x_f}=(-1)^{z_e^T x_f}X^{x_f}Z^{z_e}\), and a nonzero \(X\)-mask moves the zero basis vector to an orthogonal one. The condition \(Xs=0\) says that every selected graph degree is even. Define
\[
 \Xi(\zeta)=\sum_{S\text{ even}}\zeta^{|S|}
      \left(\prod_{e\in S}i\tau_e\right)
      \left\langle0\left|\prod_{e\in S}P_e\right|0\right\rangle .
                                                                 \tag{3}
\]
Then \(A=\Xi(1)\prod_e(1+\tau_e^2)^{-1/2}\), and \(\Xi(0)=1\).

We need the ordered phase in (3) to multiply across graph-connected components of the selected edges, which are themselves even. If Pauli pairs on disjoint edges commute, one can group components without changing the matrix product. The product within each component is diagonal in the zero basis because its flip mask is zero, so the zero-state eigenvalues multiply. No assumption is made about Paulis on adjacent edges.

There is a second sufficient test which also allows some noncommuting **disjoint** edge pairs. Use the binary symmetric \(m\times m\) matrix \(J\) with zero diagonal and \(J_{ef}=z_e^Tx_f\) for \(e<f\). Solve the linear system over \(\mathbb F_2\)
\[
             J=J_{\mathrm{loc}}+X^TL+L^TX,                     \tag{4}
\]
where \(J_{\mathrm{loc}}\) is symmetric with zero diagonal and has zero entries on disjoint-edge pairs, and \(L\) is an \(n\times m\) unknown. For any two vertex-disjoint even selectors \(s,t\), the quadratic cross phase is \(s^TJt=0\), because \(Xs=Xt=0\) and their local incidences do not meet. The one-edge phases already factor. Thus (4) also proves the required multiplicativity. For example, one earliest edge may have a \(Z\) label on remote flip sites while all later Paulis have zero \(Z\) labels. In that case \(L\) has only one column, the earliest \(Z\) label, and \(J_{\rm loc}=0\), even if that earliest Pauli anticommutes with remote disjoint-edge Paulis. This does not assert either test is necessary.

Both tests pass to edge and vertex restrictions, keeping the order; one can use the original vertex coordinates and zero rows instead of renaming them in (4). If desired, graph bridges and edges with \(\tau_e=0\) can be removed before the tests on \(\Xi\), because no nonzero-weight even subset uses them. This is still true for nonlocal \(Z\) labels. Their factors \((1+\tau_e^2)^{-1/2}\) are retained in \(A\).

## 2. From return walks to zero-freeness

By Section 1, (3) is exactly the hard-core polymer sum with polymers the nonempty, connected even edge sets \(C\). Two polymers are compatible if their vertex supports \(V(C)\) are disjoint. The polymer activity has modulus at most \(\prod_{e\in C}(w_e|\zeta|)\).

The positive-inverse certificate in the statement ensures \(\rho(T)<1\). In detail, if \(h=(I-T)^{-1}\mathbf1>0\) then \(Th=h-\mathbf1\ge0\). After scaling each coordinate by \(h_a\), every row sum of \(T\) is \(1-1/h_a<1\); the empty matrix is vacuous. Therefore the inverse is the convergent series \(\sum_{j\ge0}T^j\). Conversely \(\rho(T)<1\) yields this positive certificate. All of the tests are exact rational linear algebra, not a numerical eigenvalue query.

For any \(v\in V(C)\), the connected even subgraph \(C\) has an Euler tour starting at \(v\). It uses each original edge once, and is nonbacktracking even at its closing step, since distinct edges are used (for length two they are parallel copies). Its reverse gives a second distinct sequence of directed edges beginning at \(v\). Distinct edge sets cannot give the same sequence. Every such sequence using \(|C|\) steps contributes exactly \(\prod_{e\in C}Rw_e/(1-\alpha)\) to the sum of diagonal entries \(\sum_{a:\operatorname{tail}a=v}(T^{|C|})_{aa}\), with a factor for each edge, including the starting edge through the final transition. Since \(|V(C)|\le |C|\) for a nonempty connected even graph, for \(|\zeta|\le R\) the activities satisfy
\[
 \sum_{C\ni v} |w_C(\zeta)|(1-\alpha)^{-(|V(C)|-1)}
 \le \frac{1-\alpha}{2}
       \sum_{a:\operatorname{tail}a=v}
          \left((I-T)^{-1}_{aa}-1\right)\le\alpha .             \tag{5}
\]

For completeness, the zero-free argument is an elementary deletion induction. Let \(\Xi_W\) restrict polymers to a vertex set \(W\). We prove, simultaneously for all \(W\), nonvanishing and
\[
        \left|\frac{\Xi_W}{\Xi_{W\setminus\{v\}}}-1\right|
                  \le\alpha\quad (v\in W).
\]
The empty set has value one. In the recurrence for \(v\in W\), configurations with no polymer containing \(v\) give \(\Xi_{W-v}\); configurations with a specified polymer \(C\ni v\) give \(w_C(\zeta)\Xi_{W-V(C)}\). Divide by the nonzero smaller denominator. The absolute ratio \(|\Xi_{W-V(C)}/\Xi_{W-v}|\) is bounded by \((1-\alpha)^{-(|V(C)|-1)}\) by telescoping the induction hypothesis. Apply (5). The last disk stays away from zero since \(\alpha<1\). This works throughout the closed disk \(|\zeta|\le R\) and for all edge subgraphs as well, using only original absolute polymer bounds.

## 3. A deterministic algorithm with bit complexity

The polynomial \(\Xi\) has degree at most \(m=|E|\), constant term one, and no zeros of modulus at most \(R\). Its log branch with value zero at the origin is well-defined there. Factoring over its complex roots and expanding gives the tail bound at \(\zeta=1\)
\[
 \left|\log\Xi(1)-\sum_{j=1}^k[\zeta^j]\log\Xi\right|
       \le \frac{m R^{-k}}{(k+1)(R-1)} .
\]
Consequently \(k=O_R(\log((m+1)/\varepsilon))\) suffices for a small constant multiple of \(\varepsilon\) log error.

The low-order coefficients can be computed without listing all \(k\)-edge subsets of the original graph. Give each edge its own variable. The formal log coefficient with nonempty support \(S\) vanishes unless \(S\) induces a connected subgraph of the line graph: setting variables outside \(S\) to zero factors (3) over the connected components, and the log then adds. For each connected edge set \(S\) of size at most \(k\), use inclusion–exclusion over \(T\subseteq S\) to get exactly the coefficients supported on all of \(S\) from the truncated univariate logs of \(\Xi_T\). Explicitly it is the alternating sum with signs \((-1)^{|S|-|T|}\). The total over connected \(S\) is the required log. Each \(\Xi_T\) is computed by at most \(2^{|T|}\) selected edge subsets, testing evenness and the exact ordered Pauli phase. Formal log truncated at \(k\) can be computed by division and multiplication of power series with constant term one.

The line graph degree is at most \(2(\Delta-1)\). Connected sets of size at most \(k\) can be enumerated in \(m\,C_\Delta^k\) elementary steps up to polynomial factors, for example by rooted depth-first walks of a spanning tree of length at most \(2k-2\), retaining each vertex set once. Thus the coefficient calculation costs \(\operatorname{poly}(m,1/\varepsilon)\) at fixed \(\Delta,R\). Exact field arithmetic has polynomial bit lengths: in a coefficient of degree at most \(k\) every product uses at most \(k\) weight factors; a common denominator is a bounded power of the product of the input denominators (and of small formal-log denominators). The magnitudes of intermediate numerators have at most polynomially many bits by the same product bound and the count of terms. A fixed field only changes constant degree and polynomial factors.

The prefix log has magnitude \(O_R(m)\) by the root expansion. Exponentiating a sufficiently accurate complex log gives relative error since \(|e^u-1|\le e^{|u|}-1\). All required real elementary functions can be approximated by rational bisection, power series and range reduction in polynomial bit time at the needed precision. The remaining positive normalization factor is a product of explicitly described square roots; approximate each to relative error \(O(\varepsilon/(m+1))\), then multiply. Its log magnitude is at most polynomial in the bit input length, and the final relative approximation admits a polynomial-length dyadic representation. Constants can be chosen to make the combined error at most the given \(\varepsilon\). This is a uniform deterministic computation of the return amplitude, not an appeal to sampling.

## 4. Two explicit regimes

For a simple graph of maximum degree \(\Delta\ge3\) and girth \(g\), the number of length-\(\ell\) closed nonbacktracking walks starting at a given vertex is at most \(\Delta(\Delta-1)^{\ell-2}\); the first choice has \(\Delta\) options, the next \(\ell-2\) choices at most \(\Delta-1\), and the final return edge is forced. Any such closed walk includes a simple cycle and therefore needs \(\ell\ge g\). For uniform upper bound \(w_e\le r\), write \(q=(\Delta-1)Rr/(1-\alpha)\). If \(q<1\), the row sums of \(T\) are at most \(q\), and the full sum in (2) is bounded by
\[
      \frac{1-\alpha}{2}\,
      \frac{\Delta}{(\Delta-1)^2}\frac{q^g}{1-q}.                \tag{6}
\]
In particular for any fixed \(r<1/(\Delta-1)\) one can choose fixed positive slack \(\alpha,R-1\) and fixed girth threshold to obtain the theorem. This is a sufficient regime, not an assertion about the precise boundary for general ordered Pauli phases.

For \(\Delta=3\) use \(\sqrt2-1<5/12\) as a rational upper bound on \(\tan(\pi/8)\), \(R=21/20,\alpha=1/20\); then \(q\le35/38\). At \(g=60\), (6) is strictly less than \(1/20\) by exact rational arithmetic.

For the strong matching example take \(R=21/20,\alpha=1/10\), and give matching edges bound \(2\) and other edges bound \(1/20\). In a cyclically nonbacktracking walk of length \(\ell\), no two consecutive edges can both lie in the matching, including across the wrap, so the unscaled weight is at most \((1/\sqrt{10})^\ell\). Similarly every two successive transitions have weight at most \((7/6)^2/10\). The row sums of \(T^2\) are at most \(4(7/6)^2/10<1\), and (6) with \(q=2(7/6)/\sqrt{10}<3/4\) bounds (2). At \(g=10\) the bound is at most \((27/20)(3/4)^{10}<1/10\). In particular the norm distance of a strong gate from identity is not small. Arbitrarily large treewidth can occur in both regimes: split degree-four grid vertices into adjacent degree-three vertices and subdivide all edges a fixed number of times to impose the specified girth; the original grid is a minor. Choose Pauli axes \(X,Y\) on adjacent edges at their common endpoint to exhibit noncommutation.

## 5. Why bit-flip sparsity alone is insufficient

The return-walk test without a phase condition does not guarantee nonvanishing, even at arbitrarily small rational angle parameters and arbitrarily high girth, with each Pauli supported on at most **three physical qubits**. Fix \(R>1\) and \(0<\alpha<1\), and choose a cycle length \(g\ge4\) divisible by four. Take a central \(g\)-cycle \(C_0\) and \(k\) other disjoint \(g\)-cycles \(C_1,\ldots,C_k\). Let \(v\) be a vertex of \(C_0\) with two incident edges \(f,h\). Choose one edge \(e_j\) in each \(C_j\), \(j\ge1\). Order \(f\) before all \(e_j\), and \(h\) after all \(e_j\); the other edges can appear in the remaining positions. Each gate flips the two endpoints of its edge. Give \(e_j\) the single additional \(Z\)-bit at \(v\) and all other gates zero \(Z\)-mask. Thus \(e_j\) has Pauli support three, and no gate has a within-edge \(X\)-\(Z\) intersection.

The only even selections are unions of complete cycles. If \(s_j\in\{0,1\}\) indicate them, the ordered Pauli phase is \((-1)^{s_0\sum_{j\ge1}s_j}\): the \(Z\)-bit at \(v\) in \(e_j\) crosses the later flip \(h\) but not the earlier flip \(f\). The factor \(i^g\) is one. Let \(x_j\) denote the product of the real signed rotation parameters around \(C_j\). Set \(x_j=-x\) for all \(j\ge1\) and \(x_0=-y\), with \(0<x<1\). Equation (3) reduces exactly to
\[
                       \Xi(1)=(1-x)^k-y(1+x)^k.              \tag{7}
\]
Choose any small positive rational \(q\) with \((Rq/(1-\alpha))^g<\alpha\), put \(x=q^g\), and take \(y=((1-x)/(1+x))^k\). This is positive rational, and \(y\le x\) for sufficiently large \(k\). Each leaf product is realized by magnitude \(q\) on all its edges with one negative sign. The center product uses \(q\) except for a single parameter \(-y/q^{g-1}\). All parameters have magnitude at most \(q\), yet \(A=0\).

Nonetheless the return-walk tests hold strictly. On a cycle each directed nonbacktracking trajectory follows that orientation, with \(g\)-step return weight \(u_C\le(Rq/(1-\alpha))^g<\alpha\). Thus \(\rho(T)<1\) and the diagonal of \((I-T)^{-1}\) is \(1/(1-u_C)\) on its arcs. The left side of (2) is \((1-\alpha)u_C/(1-u_C)<\alpha\). These examples can even have a **connected** simple flip graph of maximum degree three: join consecutive cycles by graph bridges using two different attachment vertices at each interior cycle, with ordinary two-qubit Paulis and sufficiently small nonzero rational parameters on the bridges. No even selection uses a bridge, so the numerator in (7) is unchanged. At zero bridge weights, the new arc columns of \(T\) vanish; the inverse has diagonal 1 on those arcs and its old diagonal entries are unchanged. The conditions are strict and persist for sufficiently small positive bridge weights by continuity. The girth is unchanged. The obstruction is the ordered \(Z\) phase; bounded flip degree and even the resolvent test are not sufficient without it. In this example the central site sees many remote \(Z\) labels, so it does not contradict small-norm bounds that also require bounded occurrence of the full physical gate support.

## Scope and comparison

[Mann–Minko, *Algorithmic Cluster Expansions for Quantum Problems*, Theorem 11 and Lemma 12](https://doi.org/10.1103/PRXQuantum.5.010305) already derive a connected-polymer expansion and an FPTAS for general near-identity local gates, based on a norm bound. The separation here comes from the exact vanishing of all noneven Pauli supports, the testable local-modulo-incidence phase certificate for ordered nonlocal Pauli strings, and the per-vertex weighted nonbacktracking resolvent rather than a norm condition on each gate. [Patel et al., *A near-optimal zero-free disk for the Ising model*](https://escholarship.org/uc/item/2q5853zz) use even-subgraph and unweighted nonbacktracking bounds for classical Ising, obtaining a high-girth regime near \(1/(\Delta-1)\). We use their same walk-counting principle, but apply it to arbitrary order-dependent connected Pauli phases with a nonuniform, exactly computable resolvent test. The classical bound alone does not give this for noncommuting circuits. [Patel–Regts](https://arxiv.org/abs/1607.01167) provide the connected-support coefficient method used in the algorithm; we do not claim that method. No conclusion about the complexity classes P versus BQP follows without a separate general reduction.

Run the companion ordinary-mode verifier with `python3 verify_factor_pauli_return_walks.py`. It checks 94 ordered amplitudes or explicit boundaries, compares 31 connected-support logs with direct formal logs, and verifies weighted transfer inequalities, parallel edges, a failed cutoff, nonlocal phase order, and exact zero amplitudes without phase locality. It does not replace the analytic proof.
