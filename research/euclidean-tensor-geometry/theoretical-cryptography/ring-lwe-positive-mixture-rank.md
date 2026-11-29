# A Shannon boundary for positive product rank of supplied ring forward laws

Exact coordinate indecomposability does not say whether products, or a short mixture of products, approximate the known law at a useful error tolerance. Across any split of whole output rows, we show a boundary: the usual same-phase product works above the smoothing threshold, whereas below it even a small constant total-variation error requires exponentially many positive product components. The cut argument works with continuous phases and does not discard their information.

## 1. Model and results

Fix an odd prime \(q\), fixed \(k,\ell\ge1\) with \(k<\ell\), and \(t>0\) fixed, or varying over a fixed compact subset of \((0,\infty)\). For dyadic \(n\), let \(R=\mathbb F_q[X]/(X^n+1)\) and draw \(A\in R^{\ell\times k}\) with independent uniform entries. The **given forward law conditional on \(A\)** is that of
\[
                      Y=(AS)/q+E\pmod 1
\]
on the coefficient torus, with a stipulated uniform grid input \(S\in R^k\) and independent scalar wrapped heat noise of density \(f_t(z)=\sum_{h\in\mathbb Z}e^{-t h^2}e^{2\pi i h z}\). All probabilities about \(A\) below refer only to the stated ensemble, not to a chosen cryptographic target.

For a scalar error write \(\Phi=qE\bmod1\) and \(J=\lfloor qE\rfloor\bmod q\). The conditional digit law is
\[
            p_\phi(j)=\frac{f_t((\phi+j)/q)}{q f_{q^2t}(\phi)}.
\]
Let \(H=H(J\mid\Phi)\), \(C=\log q-H\), and \(b=k\log q\). Entropies in this note use natural logarithms. The same-phase product reference \(G_t\) has density \(\prod_i f_{q^2t}(q y_i)\).

For a split of complete output rows into sizes \(a,c>0\), \(a+c=\ell\), let
\[
 {\cal I}_{a,c}
   =\min(a C,b)+\min(c C,b)-\min(\ell C,b).
\]
Write \(r_\delta(A)\) for the least number of terms of a probability mixture of arbitrary product laws across this split that is within TV \(\delta\) of the true forward law conditional on \(A\). Its product components need not belong to any Gaussian or ring family. Then:

* The exact continuous mutual information across the split, divided by \(n\), converges to \({\cal I}_{a,c}\) in \(L^1(A)\), with error \(O(n^{-1/3})\).
* For \(0\le\delta\le1/2\), each fixed \(A\) satisfies
\[
     \log r_\delta(A)\ \ge\
          I_A(Y_{\rm left};Y_{\rm right})
                   -2\delta\ell n\log q-3h_2(\delta),             \tag{1}
\]
where \(h_2\) is the binary entropy in nats. Thus, whenever \(\ell C>b\) by a fixed positive margin, each such cut has a strictly positive \({\cal I}_{a,c}\) bounded away from zero, and sufficiently small constant \(\delta>0\) still forces \(r_\delta(A)=\exp(\Omega(n))\) with probability tending to one.
* If \(\ell C<b\) by a fixed positive margin, \(G_t\) itself is a product approximation with exponentially small TV error in mean over \(A\), hence also with exponentially high probability after decreasing the exponent. Its calculation uses only the scalar phase heat. This is a positive approximation to the same noise and same given source law, not a claim of a worst-point relative density bound.

The criterion concerns positive separated representations of a fully specified output law. Arbitrary numerical algorithms, signed representations, and search/decision Ring-LWE are not restricted by (1).

## 2. A deterministic cut bound, including continuous phase variables

For any fixed \(A\), use the digit \(D=\lfloor qY\rfloor\bmod q\) and phase \(\Phi=qY\bmod1\) coordinatewise. On the given law \(D=AS+J\) in the residue grid, \(\Phi\) has the independent noise-phase law and is independent of the uniform input, and \(J\) is independent across its coordinates conditional on \(\Phi\). In particular each side's phase is independent of the other side's phase and digit conditioned on its own phase. The chain rule gives
\[
              I_A(Y_L;Y_R)=I_A(D_L;D_R\mid\Phi_L,\Phi_R).       \tag{2}
\]
It is legitimate to condition on the real phases: all terms on the right are finite-alphabet conditional entropies.

For an arbitrary competing law \(P'\) on these same tori, the right side of (2), using its law, is at most \(I_{P'}(Y_L;Y_R)\). The omitted chain-rule terms are the nonnegative mutual information of the phases and the two opposite phase–digit conditional informations. If \(P'\) is an \(r\)-component positive product mixture, the two outputs are independent conditional on the finite component label, so their mutual information is at most \(\log r\).

Whenever two laws of a finite symbol \(B\) and arbitrary standard Borel side information \(U\) have TV at most \(\delta\le1/2\),
\[
              |H_P(B\mid U)-H_{P'}(B\mid U)|
                                   \le\delta\log|{\cal B}|+h_2(\delta). \tag{3}
\]
Indeed at their actual TV \(d\) decompose each into their common \((1-d)\)-part and a \(d\)-residual; adding the binary mixture label changes conditional entropy by between zero and \(h_2(d)\). Their residual entropies lie in \([0,\log|{\cal B}|]\). This proof does not require discretizing \(U\). Apply (3) to the three conditional entropies in (2): the log alphabet sizes are \(an\log q,cn\log q,\ell n\log q\). Data processing preserves the TV bound when forming digits and phases, giving (1).

An exact upper bound for a particular finite grid \(C_A=\operatorname{im}A\), even under arbitrary independent coordinate noise, is worth distinguishing. Condition its uniform input image on the coset modulo the product of its two subgroups supported on one side alone. Its restrictions to the sides then become independent. This represents the forward law as a positive mixture with
\[
   \frac{|\operatorname{pr}_L C_A|\,|\operatorname{pr}_R C_A|}{|C_A|}
\]
components, and does not assume a generic finite-bit approximator needs this exact count. The use of mutual information for positive rank is classical; compare [Braun–Jain–Lee–Pokutta](https://eccc.weizmann.ac.il/report/2013/158/). The contribution here is its application with phase-sensitive Shannon rates and a matching threshold for existence of a small product approximation in this supplied forward ensemble, not a general identity for approximate nonnegative rank.

## 3. Digit entropy of a whole-row marginal

Consider any \(s\) complete rows with \(1\le s\le\ell\), and let \(K_\phi\) denote the conditional error law on \(R^s\) at phases \(\phi\). For every design,
\[
                 H_A(D_s\mid\Phi_s)
                      \le n\min(s\log q,k\log q+s H).            \tag{4}
\]
Use the size of the digit alphabet and the entropy bound by the stipulated independent source and noise. We prove the reverse within \(O(n^{2/3})\) on average over \(A\).

Since \(q\) is fixed odd and \(n\) dyadic, the polynomial \(X^n+1\) is squarefree and its irreducible factors all have degree \(\operatorname{ord}_{2n}(q)=\Theta_q(n)\). Indeed the roots have order \(2n\); for large \(j\), \(v_2(q^{2^j}-1)=v_2(q-1)+v_2(q+1)+j-1\) by repeated squaring. Thus there are only a fixed number of ideals \(I\) to consider, and every proper ideal has quotient dimension \(d_I=\dim_{\mathbb F_q}(R/I)\ge c_q n\).

Write \(K_{\phi,I}\) for projection to \((R/I)^s\). The random true conditional error digit satisfies, for fixed \(\xi>0\) or for \(\xi=n^{-1/3}\), simultaneously for all \(I\),
\[
        K_{\Phi_s,I}(J_s+I^s)\le e^{-s d_I H+\xi n}
                 \quad\text{with probability }1-O(e^{-c\xi^2 n}). \tag{5}
\]
For any quotient choose \(d_I\) input coordinate pivots whose basis images form a quotient basis, in each row. A conditional draw of the \(s d_I\) pivot digits has self-information a sum of iid scalar variables \(-\log p_\Phi(J)\), bounded at fixed \(q,t\), with mean \(s d_I H\). By elementary concentration its conditional atom evaluated at the draw is at most \(e^{-s d_I H+\xi n/2}\) apart from probability \(O(e^{-c\xi^2 n})\). To transfer to the projected law, fix all phases and all nonpivot digits. The set of projected values with probability above \(e^{-s d_I H+\xi n}\) has cardinality at most \(e^{s d_I H-\xi n}\), and each has at most one pivot preimage under these fixed data. Restricting to the clipped small pivot atoms therefore costs at most \(e^{-\xi n/2}\) on that set. This argument uses the marginal projection law **before** clipping and preserves conditioning on the actual phases. A union over the bounded number of ideals proves (5).

For fixed true \(S,J,\phi\), write \(P_A(\cdot\mid\phi)\) for the conditional output law of the given forward source. A candidate \(S'\) differs by \(v\in R^k\); the row maps \(A v\) are independent uniform in the ideal \(I(v)^s\), where \(I(v)=\sum_j Rv_j\). The number \(N_I\) of differences generating \(I\) is at most \(|I|^k\), including \(I=0\). Evaluating the known digit mass at the **random output** \(A S+J\) and averaging over \(A\) conditional on \(S,J,\phi\) gives the exact expression
\[
 \mathbb E_A P_A(A S+J\mid\phi)
      =q^{-kn}\sum_I N_I\,|I|^{-s}\,K_{\phi,I}(J+I^s).
\]
On (5) each term is bounded by
\[
                  \exp[-s n\log q+d_I(s C-b)+\xi n].
\]
The maximum exponent over \(0\le d_I\le n\) occurs at an endpoint and is \(-n\min(s\log q,b+sH)+\xi n\). Apply Markov with a further exponential \(e^{\xi n}\) factor. For \(\xi=n^{-1/3}\) the true output self-information is at least \(n\min(s\log q,b+sH)-O(n^{2/3})\) except on a set of probability \(O(e^{-c n^{1/3}})\), over the specified phase, noise, prior and design. Since self-information is nonnegative, averaging proves the opposite bound to (4) with deficit \(O(n^{2/3})\). The deterministic upper bound (4) gives \(L^1(A)\) control of the same deficit. Apply the result at \(s=a,c,\ell\); all terms \(sH\) cancel in the entropy expression (2), leaving exactly \(n{\cal I}_{a,c}+O_{L^1}(n^{2/3})\).

The fixed-odd-modulus [scalar-input KL profile](ring-lwe-fixed-odd-kl-profile.md) already treats finer entropy effects near its Shannon window. The above first-order derivation is included to handle any fixed \(k\) and all whole-row marginals in the present positive-mixture comparison; no claim is made of improving that finer profile.

## 4. Positive product approximation on the other side

If \(s C<b\) by a fixed margin, trim \(K_\phi\) to the set in (5), with a small fixed \(\xi>0\) to be chosen. Its retained mass is \(\alpha(\phi)\) and its subprobability is \(K'_\phi\); averaging over phases, \(1-\alpha=O(e^{-cn})\). For each design let \(P'_A\) be the subprobability output induced by this clipped noise. Writing \(M=q^{s n}\), the collision calculation gives
\[
 \mathbb E_A M\sum_z (P'_A(z)-\alpha/M)^2
  =q^{-kn}\sum_I N_I q^{s d_I}\sum_u K'_{\phi,I}(u)^2-\alpha^2.  \tag{6}
\]
To check this, expand the collision probability of two independently drawn labels and subprobability errors; for the resulting label difference \(v\), its uniform image in \(I(v)^s\) enforces that the two errors agree modulo that ideal, and costs \(|I(v)|^{-s}\). The term for \(I=R\) is at most \(\alpha^2\). For any proper \(I\), all nonzero projected clipped masses are at most \(e^{-s d_I H+\xi n}\), since only original good noise points survive. Thus its contribution is at most \(e^{d_I(s C-b)+\xi n}\). As \(d_I\ge c_q n\), take a fixed \(\xi\) small relative to the margin. The right side is exponentially small, uniformly in \(\phi\). Cauchy–Schwarz converts it to an \(L^1\) bound; replace the rejected mass and then average over the original phases. This proves exponentially small average TV to the uniform digits with the original independent phases. That is exactly the scalar product \(G_t\) on the response torus.

For \(s=\ell\), the two strict sides meet at the Shannon value \(\ell C=b\): below it, a single product suffices at vanishing TV; above it, every nontrivial complete-row split has \({\cal I}_{a,c}>0\). For the latter statement, if neither side's \(aC,cC\) reaches \(b\), their sum exceeds \(b\); if one does, the other still contributes positively. No claim is made about the sharp rank exponent, the zero-margin boundary, arbitrary coefficient cuts, or arbitrary computation. The product obstruction also differs from the [exact coordinate decomposition](ring-lwe-canonical-coordinate-products.md): an exact split can almost surely fail even in a regime with a very accurate positive product approximation.

The companion `verify_ring_lwe_positive_mixture_rank.py` uses Python 3 and mpmath. It checks both exact ideal averaging identities with full and clipped synthetic error tables, the finite-phase cut identity and continuity bound, and the sign of the rate on a rational grid.
