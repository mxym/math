# Deterministic simulation of a prescribed finite-depth Gaussian measurement branch

**Theorem.** Fix \(b,T,\ell\). Start with a product of arbitrary parity-commuting local density matrices on disjoint blocks of at most \(b\) fermionic modes, including mixed states. Consider a **prescribed branch** of at most \(T\) successive steps, each using a specified active fermionic Gaussian unitary and then a specified successful projective test on the occupations. A test asks that at most \(\ell_j\le\ell\) of any specified set of bit values be violated, and the measurement operation on a successful test is its Lüders projector. The probability of this entire branch can be additively estimated to error \(0<\eta<1\) in deterministic bit time
\[
    (\text{input size}+2)^{\,O_{b,T,\ell}(1+\log(1/\eta))}
            \operatorname{poly}(1+\log(1/\eta)).
\tag{1}
\]
In particular this is polynomial for any fixed accuracy and quasipolynomial for inverse-polynomial accuracy at fixed \(b,T,\ell\). Unitaries can be absolutely arbitrary active Gaussian circuits, with unrestricted Gaussian gate counts between the \(T\) tests. For \(\ell_j=0\), the test is the outcome for one specific occupation pattern on its measured subset; this is also a branch of individually measuring those commuting occupations. For \(\ell_j>0\) the stated operation is the **coherent** success projector for the count, not individual destructive measurements followed by discarding which exact word was obtained.

A fixed number of specified branches can be summed when they are disjoint, and a further conditional test can be estimated by a ratio when its conditioning probability is bounded below by a positive constant. This is not an algorithm for summing exponentially many adaptive paths, conditioning on exponentially small probabilities, or simulating unrestricted adaptive circuits. It also does not approximate a general moving-threshold projector on arbitrary intermediate states. It gives no equality or separation involving P and BQP.

The proof uses the low-excitation operator bounds of [the occupation-marginal Bernstein theorem](FactorOccupationBernsteinAndPrecision.md) to approximate each projector **uniformly on a bounded excitation sector**. This is stronger than a scalar expectation estimate: the successive projectors need not commute.

## 1. Reduce to an ordered list of projectors in the input frame

Write the specified branch, on a pure input \(u\), as
\[
     P_T U_T \cdots P_1 U_1 u
\]
where each \(U_j\) is a Gaussian unitary and \(P_j\) is the selected original occupation projector (or the specified coarse-count projector). The Gaussian list for the branch is known; if the gates would have been chosen by feed-forward, this is the prescribed list for the specified successful path. Let \(V_j=U_j\cdots U_1\), ignoring the insertions for the purpose of this definition. Its squared norm equals
\[
      \|Q_T\cdots Q_1 u\|^2,\qquad Q_j=V_j^\dagger P_j V_j .
\tag{2}
\]
This follows by direct cancellation of the adjacent \(V_j V_{j-1}^\dagger\)'s. Each \(Q_j=1[H_j\le\ell_j]\) with \(H_j\) a positive integer-spectrum quadratic count of output occupation violations conjugated to the **same original input frame**. In particular their individual reference means \(\mu_j=\langle H_j\rangle_u\) can all be computed from the original covariance and the respective orthogonal actions. The counts in (2) may not commute with one another.

For a mixed parity-commuting product use the parity-matched purification of [the occupation-marginal proof](FactorOccupationMarginalConcentration.md), at width at most \(2b+1\), in the analysis. Each data \(Q_j\) can be represented exactly as a polynomial in its integer-valued quadratic for this equality argument (no degree guarantee is needed for the equality). The expectation of every even data Majorana word agrees before and after purification because any local odd count vanishes and otherwise the parity prefixes cancel. Thus every ordered polynomial in the data, in particular the squared branch probability, agrees with the purification. The actual computation will use only the supplied local matrices, not any description of the purified state.

## 2. Uniform filtering on low-defect inputs

Use the input product \(u\) as reference and let \(E_{\le m}\) denote its excitation sectors with at most \(m\) sites orthogonal to their local reference rays. This does not constrain physical occupation number. We require the following lemma for precisely the counts in (2).

**Lemma.** Let \(H\) be any such count and \(\mu=\langle H\rangle_u\), \(Q=1[H\le\ell]\) with \(\ell\) bounded as above. Given \(m\ge0\) and \(0<\delta<1/2\), deterministically choose either the zero polynomial or an explicit real rational polynomial \(p\), of degree
\[
          O_{b,\ell}\big(m+1+\log(1/\delta)\big),
\tag{3}
\]
such that
\[
                    \|(Q-p(H))E_{\le m}\|_{\rm op}\le\delta.
\tag{4}
\]
The polynomial choice uses the reference mean, the fixed parameters and requested error, not a vector within the low-excitation subspace. Applying \(p(H)\) to that subspace increases excitation support count by at most twice its degree.

To prove this, the transfer bound (5) of the Bernstein paper, or (5) of the variance-sensitive paper combined with the mean variance bound, gives
\[
  \|(H-\mu)E_{\le j}\|\le C_b\big(\sqrt{(j+1)\mu}+j+1\big).
\tag{5}
\]
Its proof uses the occupation structure \(H=\sum d_\alpha^\dagger d_\alpha\) and the reference product, and applies to **all** vectors in sector range \(E_{\le j}\). The same estimate holds for the conceptual pure width-\(2b+1\) purification. A quadratic moves the count by at most two. Iterating (5), for integer \(s\ge1\),
\[
 \|(H-\mu)^s E_{\le m}\|
       \le
   \big[C_b'(\sqrt{(m+2s+1)\mu}+m+2s+1)\big]^s .
\tag{6}
\]
The spectral projector estimate
\[
  \|1[|H-\mu|\ge x]E_{\le m}\|
        \le x^{-s}\|(H-\mu)^s E_{\le m}\|
\tag{7}
\]
holds by applying the scalar spectral inequality to each vector in the range. In particular this is an operator bound on the subspace, not the tail of a mixture over reference configurations.

If \(\mu\) exceeds a sufficiently large constant times \(m+\ell+1+\log(1/\delta)\), use \(p=0\). Indeed \(\mu-\ell\ge\mu/2\). With \(s=\lfloor\varepsilon_b\mu\rfloor\), take the constant in the premise large enough that \(m+1\le\varepsilon_b\mu\) and \(s\ge\varepsilon_b\mu/2\). For a sufficiently small fixed \(\varepsilon_b\), the bracket in (6) is at most \(\mu/4\), since \(m+2s+1\le3\varepsilon_b\mu\). Equation (7) then bounds \(\|Q E_{\le m}\|\) by \(2^{-s}\le\delta\). This argument does not assume that previous tests were unselective, so it remains valid in (2).

Otherwise \(\mu=O_{b,\ell}(m+1+\log(1/\delta))\). First note a uniform exponential spectral moment on \(E_{\le m}\), with dependence only in its prefactor:
\[
   \sup_{\xi\in E_{\le m},\,\|\xi\|=1}
        \langle \xi|e^{a_b H}|\xi\rangle
       \le C_b''\exp(C_b''(m+\mu+1)).
\tag{8}
\]
Indeed in (6)–(7), for a tail distance \(x\ge K_b(m+\mu+1)\), choose \(s=\lfloor\varepsilon_b x\rfloor\). With \(K_b\) large and \(\varepsilon_b\) small the bracket is at most \(x/2\), giving an exponential tail in \(x\) for all such vectors (square the projection norm for probability). For the upper tail of \(H\) itself, if its value is at least a sufficiently large \(K_b'(m+\mu+1)\), then its distance from \(\mu\) is at least half that value. Integrating the resulting exponential tail at a smaller fixed \(a_b>0\) yields (8); below that level one simply bounds \(e^{a_b H}\) by its value at the level. The constants are constructive from (5).

Use the integer-spectrum polynomial of §3 of the Bernstein paper, with at least \(r=\lceil C(m+1+\log(1/\delta))\rceil\) exact rejected zeros after the accepted integers \(0,\ldots,\ell\). For clarity the recipe is the fixed-size sum over \(q=0,\ldots,\ell\) of the accepted-value Lagrange factor, the roots \(\ell+1,\ldots,\ell+r\) normalized at \(q\), and a Chebyshev filter normalized at \(q\) for the interval \([\ell+r+1,R]\) with \(R=K(\ell+r+1)\). Choose \(r\ge\ell+1\). With \(K\) a sufficiently large fixed constant, choose Chebyshev degree \(O(\sqrt K(1+\log K)r)\) with a large fixed leading constant. This makes the filter exponentially small in \(r\) on the rejected interval, despite the \(r\) explicit roots and the fixed Lagrange factors; the separation of the accepted arguments from the Chebyshev interval gives a denominator growing as \(e^{c d/\sqrt K}\). Outside \(R\), the numerator growth has logarithm \(O(\sqrt K(1+\log K)r)+(r+d+\ell)\log(x/R)\). Both coefficients are sublinear in \(K\) times \(r\); as in the preceding paper, enlarge \(K\) to have
\[
    |p(x)|\le e^{a_b x/4}\quad(x>R),
\]
using the stricter factor \(a_b/4\) here because a squared error is needed. There is no conflict between this tail choice and the Chebyshev suppression. The polynomial has rational coefficients of polynomial bit length in \(r\) and degree \(O_{b,\ell}(r)\).

Its error is zero at the accepted and first \(r\) rejected integers, and exponentially small in \(r\) at the remaining integers through \(R\). For every unit vector in \(E_{\le m}\), the squared error in the tail satisfies
\[
 \mathbb E_\xi |p(H)|^2\,1_{H>R}
    \le e^{-a_b R/2}\,\mathbb E_\xi e^{a_b H}.
\]
Choose \(K,C\) sufficiently large relative to (8) and the passing \(\mu\) cutoff. This, together with the bounded-interval error, makes the total squared spectral error at most \(\delta^2\). Because the argument was uniform on \(E_{\le m}\), it proves (4). The support statement follows because each term in \(H\) moves at most two sites and a scalar none. This completes the lemma.

## 3. Sequential use without a full-operator approximation

Take \(\delta=\eta/(32(T+1))\). Start with \(\widetilde u_0=u\) in sector count \(m_0=0\). At step \(j\) apply the lemma to \(H_j,\ell_j\) and \(E_{\le m_{j-1}}\), and set
\[
          \widetilde u_j=p_j(H_j)\widetilde u_{j-1},\qquad
          m_j=m_{j-1}+2\deg p_j
\]
unless a zero polynomial already makes the approximate branch vanish. The vectors are **not** explicitly stored or queried. They describe the algebraic evaluation. Each step has \(\|\widetilde u_j\|\le(1+\delta)\|\widetilde u_{j-1}\|\), since \(\|Q_j\|\le1\) and (4) applies on the incoming low-defect sector. Hence the approximate norms are uniformly bounded by \((1+\delta)^T\).

A telescoping identity with exact projectors on the left gives
\[
 (Q_T\cdots Q_1-p_T(H_T)\cdots p_1(H_1))u
  =\sum_{j=1}^T Q_T\cdots Q_{j+1}
           (Q_j-p_j(H_j))\,\widetilde u_{j-1}.
\tag{9}
\]
Every term here is bounded by \(\delta(1+\delta)^{j-1}\), including after returning a zero branch, because the preceding approximate support lies in sector \(m_{j-1}\). Thus the vector error is at most \((1+\delta)^T-1\), and the squared norm error is below the target with slack. This scheme never applies a large-norm polynomial to a previous approximation error; the exact later projectors are contractions. It is why the uniform **sector** error (4), rather than a scalar probability estimate, suffices despite noncommutation and postselection.

For fixed \(b,T,\ell\), (3) implies \(m_T=O_{b,T,\ell}(1+\log(1/\eta))\), by a constant-factor affine recurrence at each of the at most \(T\) steps. The squared norm of \(\widetilde u_T\) is the expectation on the original product of the ordered word of polynomials and their adjoints:
\[
 \langle u|\,p_1(H_1)^\dagger\cdots p_T(H_T)^\dagger
                       p_T(H_T)\cdots p_1(H_1)|u\rangle .
\]
Expand it into products of the scalar and quadratic terms of the counts. One need not commute any pair of different \(H_j\)'s. The total Majorana length is \(O_{b,T,\ell}(1+\log(1/\eta))\). The number of choices is \((\text{input size}+2)^{O_{b,T,\ell}(1+\log(1/\eta))}\); each Pauli word expectation is a product of the original fixed-size local traces. Rational matrix/action data and the Chebyshev coefficients have polynomial bit complexity within this count. For effectively approximable entries request enough precision to control the sum of bounded-length term errors and use slack in the early mean test. The required bit length is polynomial in the input size and \(\log(1/\eta)\), since the degrees and coefficients have the stated bounds. This proves (1). It is unnecessary to recover the postselected state itself.

For a specified known conditioning branch of probability \(p\ge\beta>0\) fixed, attach another specified successful test and compute the two unnormalized branch probabilities with absolute errors \(O(\beta\eta)\). Their ratio estimates the conditional probability by the standard denominator lower bound with slack. This does not control exponentially rare branches. If the bound is only inverse-polynomial, (1) permits quasipolynomial-time inverse-polynomial accuracy for such a ratio at fixed \(T,b,\ell\), not a fixed-degree polynomial-time claim.

## Comparison and checks

[Dias and König, arXiv:2307.12912v3](https://arxiv.org/pdf/2307.12912) simulate non-Gaussian inputs in Gaussian circuits by tracking or decomposing Gaussian states, with costs depending on a non-Gaussian resource measure. [Hebenstreit et al., *Computational power of matchgates with supplementary resources*](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.102.052604) analyze broader adaptive and output regimes. Arbitrary input magic and unrestricted adaptivity can make matchgates universal; the present algorithm is only for a prescribed, bounded number of occupied-pattern/count projections with additive branch precision. [Heo et al., arXiv:2609.40187v1](https://arxiv.org/html/2609.40187v1) study randomized active occupation simulators including instrument-based sampling at different arithmetic costs; this proof neither implements that sampler nor requires a rank-one Gaussian reference at any conditioned endpoint. Its distinct point is a deterministic, sector-local polynomial approximation propagated through a product of noncommuting effects.

Run `python3 verify_factor_ordered_gaussian_branches.py` in normal Python, not with -O. It checks rational noncommuting projection branches, ordered polynomial telescoping, and the relation between word degree and reference excitation count. Finite examples do not certify the asymptotic cutoff, which follows from (5)–(8).
