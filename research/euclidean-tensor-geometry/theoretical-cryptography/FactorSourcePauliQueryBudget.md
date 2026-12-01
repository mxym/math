# Source-aware Pauli query budgets and exact readout intervals

The exact nonflat [two-bank source contraction](FactorNonflatPrefixAutocorrelation.md) can answer an arbitrary Pauli query. To use it at the **same early cut** for a longer physical observable, we would need both a finite pullback representation and a justified error bar for querying only some of its terms. This gives a source-specific signed quotient of Pauli queries, an **absolute physical bias** certificate for any affordable subset, and a gate-only budget test. The simple explicit long-suffix pipeline still refuses on both actual words.

## Exact query identities from the input

In the full X chart at the true two-bank cut, denote the known all-plus prefix state by
\[
 \psi(x)=(-1)^{f_B(x)}\prod_{G\in A}\phi(x_G),
 \qquad \phi(0)=3/4,\quad |\phi(z\ne0)|=1/4.
\]
Here $\phi(z)=(-1)^{1+|z|}(1-4\mathbf1_{z=0})/4$. Let $m(a,b)=\langle\psi|X^a Z^b|\psi\rangle$. Fix $a$ and put $q_a(x)=f_B(x)+f_B(x+a)$, which is quadratic. The signed product of the source factors in $\psi(x)\psi(x+a)$ is a constant $(-1)^{|a|}$ times a real weight invariant under any translation $s$ with $s_G=0$ or $a_G$ independently for each source triple $G$. Let $S_a$ be this binary subspace.

Write $L_a$ for the polar bilinear matrix of $q_a$, so that $q_a(x+s)+q_a(x)=q_a(s)+q_a(0)+x\cdot L_a s$. Changing variables gives the exact **signed phase orbit** identity
\[
 m(a,b)=(-1)^{q_a(s)+q_a(0)+b\cdot s}\,m(a,b+L_a s),\qquad s\in S_a .
\]
This is specific to the actual nonflat source, not an operator identity for every input. Every $s\in S_a\cap\ker L_a$ forces a zero unless $b\cdot s=q_a(s)+q_a(0)$. Check those linear conditions on a kernel basis. On the surviving rows, use binary elimination on $L_aS_a$, keeping a preimage vector for each pivot, to get a canonical representative for $b$ and its exact sign. The kernel conditions make that sign independent of the choice of preimage. This test requires no amplitude queries. Observables already represented by Pauli coefficients can therefore delete forced zeros and combine signed coefficients for equal representatives before calling the source oracle. The identities are at this specific cut; there is no license to apply them before further noncommuting backward propagation.

## Exact remaining source energy and a physical $.05$ criterion

In a fixed shift row, Parseval gives
\[
 E_a=\sum_b m(a,b)^2=2^n\sum_x|\psi(x)|^2|\psi(x+a)|^2
      =(11/4)^{m_0}(3/4)^{m_1},
\]
where $m_0,m_1$ count zero- and nonzero-shift source triples. The phase of the second bank does not enter this identity. The two local dot products of the squared source probabilities are $88/256$ and $24/256$, respectively, and the factor of eight per triple comes from Parseval. Surviving frequency orbits have size $2^{r_a}$ with $r_a=\dim L_a S_a$, so the exact squared source energy over **representatives** is $E'_a=E_a/2^{r_a}$. This includes representatives with zero observable coefficient.

Suppose a pullback is given by the exactly merged coefficients $c'_{a,b}$, with representatives $b$. Query a subset $Q$ to compute the partial actual bias $z=\sum_{(a,b)\in Q}c'_{a,b}m(a,b)$. The unqueried physical error is bounded by
\[
 |b_{\rm phys}-z|
 \le\sum_a\sqrt{\left(\sum_{b:(a,b)\notin Q}|c'_{a,b}|^2\right)
                  \left(E'_a-\sum_{b:(a,b)\in Q}m(a,b)^2\right)}.
\]
This is rowwise Cauchy–Schwarz with **actual source energy**, not a uniform operator norm or pure-state distance budget. Comparisons to $.05$ are certified by rational outward square-root intervals. The diagonal row $a=0$ is freely evaluable: a queried moment is a product of $1/2$ for each nonzero source-triple phase, because the nonflat diagonal distribution is the mixture of half the point mass at zero and half uniform per triple.

## Finite budget preflights on the actual gate tables

Set a work proxy budget of $2^{n-2}$ source pin leaves; a paid query in shift row $a$ costs $2^{m_0}3^{m_1}$ leaves of the exact fixed oracle. This is not a hardware timing estimate. To reject the certificate under that budget, **optimistically** allow one query of any row to remove the entire row's uncertainty, including all of its other unqueried coefficients, and even allow fractional purchase of rows. The unqueried row weight is $\sqrt{E'_a\sum_b |c'_{a,b}|^2}$; a fractional-knapsack upper bound on removable weight (rounded outward) subtracted from the total lower-bounds the best possible radius of this particular formula. This tests possible query choices without repeatedly increasing $Q$.

| Width | Actual short prefix | Raw Pauli terms | After exact source phase-orbit merge | Full paid source leaves | Budget | Optimistic lower bound on the row-certificate radius |
|---|---:|---:|---:|---:|---:|---:|
| 15 | 4 banks | 25 | 25 | 2,298 | 8,192 | 0 (exactly covers) |
| 15 | 5 banks | 452 | 412 | 49,191 | 8,192 | $>.679$ |
| 18 | 4 banks | 25 | 25 | 4,596 | 65,536 | 0 (exactly covers) |
| 18 | 5 banks | 1,144 | 1,088 | 420,714 | 65,536 | $>1.031$ |

The five-bank numbers show loss of the conservative certificate, **not** that the true readout error is that large or that other query strategies need that many evaluations. A certificate radius may exceed the trivial physical bias radius. There is no analogous claim based on truncating the actual long word to five banks.

For the original depth 16 and depth 10 endpoints, use a single fixed terminal-four-bank checkpoint, before attempting the entire pullback. The literal exact Pauli pipeline has **159,137 / 210,985** nonzero coefficient records there, already over explicit-table caps $2^{n-2}=8,192/65,536$ that would permit lower storage than a state array. Those are actual sparse adjoints, not predicted support sizes. The source quotient cannot be applied at this intermediate cut without a new propagation argument, so the tested complete pipeline stops and never reaches the exact early source by its full long suffix. This does not imply that the end-cut quotient would remain large after true signed cancellations, or that all memory-bounded simulators fail. In particular no full endpoint or benchmark ran.

Run **python3 verify_factor_source_pauli_query_budget.py** next to the earlier verified **verify_factor_nonflat_prefix_autocorrelation.py**. It checks 768 exact dense small shift rows against all phase-orbit signs, zero tests and representative energies, independently verifies partial physical brackets and full short readouts, and rebuilds both true tables for the fixed finite diagnostic. The research result supplies a reusable $.05$ source-specific certificate and its tested boundary, not a solution of P vs BQP.
