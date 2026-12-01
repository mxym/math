# Boundary Green function and deterministic rounding of comparison-positive clocks

This note concerns explicit real quantum circuit lists, not an oracle problem. A single diagonal Green function of a positive open-clock matrix encodes the physical bounded-error decision with a constant **additive** gap. The structural question is whether one can remove the absolute-walk obstruction in a time-dependent work basis while preserving the distinguished input and the output bit.

**Result.** For the anchored, one-end-marked clock below, comparison positivity is strong enough to give a *deterministic* algorithm given accessible moving-frame columns: follow only the unique largest-magnitude entry of one column per time. Some ordinary bounded-error instances rule out comparison positivity in **every** allowed frame, even without any efficiency requirement. After standard amplification such frames always exist abstractly, even with a positive spectral margin; producing just an efficiently usable dominant-index rule for a valid frame on every amplified instance is equivalent to deterministic polynomial-time solution of PromiseBQP. This is not a lower bound on arbitrary classical simulation and does not show a class separation.

## 1. A constant-gap positive boundary response

Take a list of real orthogonal work gates \(U_1,\ldots,U_T\), with \(V=U_T\cdots U_1\), a computational basis start \(e_b\), and the standard diagonal output-bit projector \(P\). Let \(p=\|PV e_b\|^2\). Pad by identities so \(T=m^2\), \(m\ge 8\), and write
\[
 L=T+1,\qquad a=1/m,\qquad \mu=1/(T-m).
\]
Define \(A_\tau\) by its quadratic form on work vectors \(x_0,\ldots,x_T\):
\[
 x^{\mathsf T}A_\tau x
 = \sum_{t=1}^T\|x_t-U_t x_{t-1}\|^2
    +a\|x_0\|^2+\tau\|P x_T\|^2\qquad(\tau\ge0).
\]
Let \(j=(0,b)\). Conjugation by the cumulative orthogonal work gates removes all internal links from \(A_0\). Its scalar time matrix \(K\) has inverse \(K^{-1}_{st}=m+\min(s,t)\): write the energy as \(a y_0^2+\sum_{t=1}^T(y_t-y_{t-1})^2\) and invert the lower triangular first-difference map by prefix sums. In these coordinates \(A_\tau\) is \(K\) in the sectors \(V^{\mathsf T}PV=0\) and \(K+\tau e_Te_T^{\mathsf T}\) in the sectors \(V^{\mathsf T}PV=1\). A rank-one inverse update gives
\[
  [(A_\tau)^{-1}]_{jj}
    =m-\frac{m^2\tau}{1+(m+T)\tau}\,p,\qquad
  [(A_\mu)^{-1}]_{jj}=m-\tfrac12 p.                 \tag{1}
\]
This is an exact physical probability, not a postselected or rescaled small overlap. The baseline \(m\) is known; the gap relative to threshold \(m-1/4\) is at least \(1/12\) for \(p\le1/3\) or \(p\ge2/3\).

In particular \(A_\mu\) is positive definite, its norm is at most 4 by the quadratic form and \(a,\mu\le1\), and \(\lambda_{\min}(A_\mu)\ge 1/[L(m+T)]\) by the inverse of \(K\). On a scalar test vector \(y_t=\min(t,T-t)\) with endpoints zero the energy is \(O(T)\) and the squared norm \(\Omega(T^3)\), so the condition number is \(\Theta(T^2)\). Native real Hadamard, Toffoli, NOT, and identity give at most five entries per row, with polynomial-bit exact entries in \(\mathbb Q(\sqrt2)\). Each row is generated from the two adjacent entries of the given gate list and the final flag test. By [real gate universality](https://arxiv.org/abs/quant-ph/0301040) and bounded-error amplification, the promise threshold on this explicit family is PromiseBQP-complete; membership follows from (1) and directly running the given circuit.

The standard matrix-function results of [Janzing and Wocjan](https://theoryofcomputing.org/articles/v003a004/) and [Cifuentes et al.](https://arxiv.org/abs/2410.13937) already show general matrix-function hardness. Related [signed open-clock inverses](./FactorSignedSparsePositiveInverse.md) use endpoint mixing and show failure of absolute-walk scaling in a fixed basis. Our different point is the deterministic rounding and existence/construction distinction for *arbitrary* time-dependent work bases with fixed physical endpoints; (1) supplies a convenient positive, one-boundary-marker testbed. [McClean and Aspuru-Guzik](https://arxiv.org/abs/1410.1877) use time-dependent rotations to mitigate the clock Monte Carlo sign problem. The comparison condition below concerns a particular absolute matrix, not all forms of mitigation.

## 2. A comparison-energy lemma

Allow any real orthogonal \(Q_t\) on the full work space, with \(Q_0 e_b=e_b\) and \(Q_T^{\mathsf T}P Q_T=P\). The transformed propagation links are \(W_t=Q_t^{\mathsf T}U_tQ_{t-1}\). Let \(M\) be the comparison matrix of the transformed \(A_\mu\): keep the diagonal; replace every off-diagonal entry by the negative of its modulus. The link blocks are now \(-B_t\), \(B_t=|W_t|\) entrywise. The endpoints are still \(aI\) and \(\mu P\), added to the usual time Laplacian diagonal. Positive diagonal scaling of \(M\) by congruence to a diagonally dominant matrix implies \(M\succeq0\). More generally assume \(M\succeq-\delta I\), \(\delta\ge0\).

For each nonnegative unit vector \(v\), \(\|B_t v\|\ge1\) and \(\|B_t^{\mathsf T}v\|\ge1\), by componentwise triangle inequality and orthogonality of \(W_t\). On any time interval, start from an arbitrary nonnegative unit vector and propagate forward by \(v_t=B_t v_{t-1}/s_t\), \(s_t=\|B_t v_{t-1}\|\ge1\). Extend this normalized history forward after the interval and **backward** before it using the transposed links. The link pairing on each edge is its respective factor \(s_t\ge1\), including backward edges. Since the history has squared norm \(L\), the comparison energy is
\[
 a+\mu\|P v_T\|^2 +2\sum_{t=1}^T(1-s_t)\ \ge\ -L\delta.
\]
Thus all interval products obey
\[
 \|B_t\cdots B_s\|_2 \ \le\ \exp\big((a+\mu+L\delta)/2\big).
                                                        \tag{2}
\]
Indeed the right product norm is attained over a nonnegative input, and \(\prod s_t\le \exp(\sum(s_t-1))\). Also \(|W_t\cdots W_s|\le B_t\cdots B_s\) entrywise. The induced Euclidean norm is monotone for nonnegative entry matrices, by replacing any test vector by its entrywise modulus. Write \(\eta=\exp(a+\mu+L\delta)-1\).

**Column rigidity.** If \(O\) is orthogonal and \(\||O|\|_2^2\le1+\eta\), every column has a squared entry at least \(1-\eta\). In fact take any column \(w\) of \(B=|O|\). The diagonal of \(BB^{\mathsf T}\) is 1, and its off-diagonal entries dominate \(w_iw_j\). Therefore
\[
  1+\eta\ \ge\ w^{\mathsf T}BB^{\mathsf T}w
  \ \ge\ 2-\sum_i w_i^4
  \ \ge\ 2-\max_i w_i^2.
\]
This applies to every link and prefix here.

**Greedy rounding.** Suppose \(a+\mu+L\delta\le1/5\), hence \(\eta<1/4\) (use \(\exp(x)<1/(1-x)\) for \(0<x<1\)). Let \(i_0=b\). At time \(t\) let \(i_t\) be the largest-modulus entry of column \(i_{t-1}\) of \(W_t\). This is always the dominant coordinate of the true state \(\psi_t=W_t\cdots W_1 e_b\). To see it inductively, the previous dominant amplitude and the new dominant matrix entry both have modulus at least \(\sqrt{1-\eta}\). The remaining input has norm at most \(\sqrt\eta\), and the remaining part of the new dominant row has norm at most \(\sqrt\eta\) by row orthogonality. So \(|\psi_t(i_t)|\ge1-2\eta\). The true state is rigid by (2); all coordinates outside its unique dominant index have squared modulus at most \(\eta\). Since \((1-2\eta)^2>\eta\), these two indices must coincide. The final bit of \(i_T\) is therefore the correct gap decision, as the other outcome has probability at most \(\eta<1/4\).

This requires one dominant-index evaluation per link and no sampling, inverse solve, or knowledge of the concentration amplitude. The index can, for example, be read from a polynomial-size explicit list of candidate nonzeros for the requested column, with entry magnitudes evaluated to error \(1/10\): the maximum exceeds \(\sqrt{3/4}\) and every other entry is below \(1/2\). Matrix comparison positivity is a sufficient promise/theorem about the representation; it is not a claim that checking positive semidefiniteness of an arbitrary succinct matrix is easy.

## 3. An unconditional obstruction, including arbitrary frames

For the column \(w=|Q_T^{\mathsf T}V e_b|\), its total squared weights inside and outside the marked subspace are \(p\) and \(1-p\). Thus \(\sum_i w_i^4\le p^2+(1-p)^2\). The same column argument and (2) give the necessary condition
\[
 a+\mu+L\delta\ \ge\ \log\big(1+2p(1-p)\big).        \tag{3}
\]
For example, prepare two independent Hadamard bits and write their AND by Toffoli into a zero flag. This is a valid NO-instance with \(p=1/4\), even after arbitrarily much identity padding. In every allowed frame,
\[
 \max(0,-\lambda_{\min}(M))
    \ \ge\ [\log(11/8)-a-\mu]/L
    \ =\ \Omega(T^{-1}) .
\]
This contradicts a universal comparison-positive frame conjecture *before* amplification, with no restriction on spatial locality, computational power, or product structure of each \(Q_t\). It is not a lower bound on the cost of deciding this example or on arbitrary sign-free representations.

## 4. Amplification restores existence but not access

Let \(d\) be the correct flag and put \(\varepsilon=\min(p,1-p)\). Whenever
\[
          \varepsilon\le 1/[16L^2(m+T)^2],            \tag{4}
\]
a comparison-positive frame always exists. Let \(j_0=b\) if \(b\) is in the flag-0 sector, and otherwise use the word obtained by toggling its flag; let \(j_1\) be the flag-1 member of that pair. Choose a flag-preserving \(Q_T\) sending \(e_{j_d}\) to the normalized correct flag component of \(V e_b\) and \(e_{j_{1-d}}\) to the normalized other component. If the latter vanishes, choose any unit vector in its sector. Extend to orthonormal bases within the two sectors. Let \(\Pi\) be identity or the swap of \(j_0,j_1\), chosen so \(\Pi e_b=e_{j_d}\). In the plane of those two coordinates choose the real rotation \(R\) taking \(e_{j_d}\) to \(\sqrt{1-\varepsilon}\,e_{j_d}+\sqrt{\varepsilon}\,e_{j_{1-d}}\). Then \(Q_0=V^{\mathsf T}Q_T R\Pi\) fixes \(e_b\). For \(t<T\) take \(Q_t=U_t\cdots U_1Q_0\) (the empty product is identity). Thus all internal links are \(I\) and the last link is \(R\Pi\).

In the comparison matrix with last link \(\Pi\) alone, a terminal permutation gauges the links to identity; it changes only which positive semidefinite terminal potential is added. Its lower eigenvalue is at least \(1/[L(m+T)]\). Replacing \(\Pi\) by \(|R|\Pi\) in its two transpose blocks changes the norm by exactly \(\||R|-I\|_2\le 2\sqrt{\varepsilon}\). Condition (4) gives \(M\succeq I/[2L(m+T)]\). If desired, \(M\) also has a positive exact scaling to strict row diagonal dominance: for \(s\) at least its largest diagonal, \(sI-M\) is nonnegative with spectral radius \(s-\lambda_{\min}(M)<s\) by the nonnegative Perron theorem. The Neumann series shows \(y=M^{-1}\mathbf1>0\); scale by \(\operatorname{diag}(y)\) by congruence. No efficient access to \(Q_t\) or to \(y\) follows.

To enforce (4) uniformly, repeat the source circuit on fresh registers, compute a reversible majority, and pad to the next square \(T\). With an odd number \(r\) of repetitions the error is at most \(e^{-r/18}\le(18/19)^r\) on either promised side. Doubling the number of repetitions up to the first odd \(r\) whose **rational** bound satisfies (4) terminates with polynomial gate overhead, since the actual length \(T\) is polynomial in the source length and \(r\). This amplification depends on neither \(p\) nor the answer.

A precise remaining structural question is this: **is there a deterministic polynomial-time compiler, from this explicit amplified native gate list, to a rule \((t,i)\mapsto\arg\max_k |(W_t)_{ki}|\) realized by some endpoint-preserving frame with \(M\succeq0\)?** If yes, greedy rounding puts all PromiseBQP in deterministic polynomial time. Conversely, assuming deterministic polynomial-time solution of this promise problem, compute its answer \(d\); the identity indices on the first \(T-1\) links and the known \(\Pi\)-indices on the last are exactly such a rule by the construction, since \(\sqrt{1-\varepsilon}>\sqrt{\varepsilon}\). This converse concerns only dominant-index access, not provision of full coefficients or a basis-change circuit. Thus the promise version is equivalent, whereas for total languages the forward implication gives \(P=BQP\) and no converse from that equality alone is claimed.

In particular, moving all propagation into an arbitrary nonlocal orthogonal frame is not by itself a derandomization: the decision can reside entirely in the maximizing index of the last link. A different approach would have to evaluate the scalar boundary response without needing this resolving coordinate, or change the clock model and prove a different notion of positivity retains the gap. None of these results rules out those possibilities.

## Reproduction

Run [verify_clock_comparison_rigidity.py](./verify_clock_comparison_rigidity.py) with Python 3. The checks use exact fractions (and exact \(\mathbb Q(\sqrt2)\) arithmetic on the native witness), solve the scalar Green equations independently by elimination, verify a positive comparison with an explicit positive scaling witness, and test the dominant index against the signed physical evolution. The general statements are proved above, not inferred from the finite checks.
