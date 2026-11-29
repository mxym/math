# Fixed-locality excitation simulation with an incidence action

For the general fixed-locality problem, [the three-site boundary](FactorThreeSiteExcitationBarrier.md) shows that controlling even the nuclear norms of the centered tensor flattenings does not extend the bounded-action classical theorem. Here is a different sufficient criterion which does extend it: the largest *absolute term incidence* of the number-changing local pieces. The source can still be the actual vacuum variance, including cancellations, rather than a sum of local variances.

Let \(u=\bigotimes_i u_i\) be a pure product on sites of dimension at most \(d\), \(M\) the number of sites departing from their reference rays, and \(P_j\) its size-\(j\) projectors. Fix a locality bound \(k\). Each constant segment of \(H(t)=\sum_X h_X(t)\) has a supplied, polynomial-size term list with \(|X|\le k\). Write \(h_X^\perp\) for the part of the term changing its local reference excitation count; thus
\[
        H_\perp=\sum_X h_X^\perp=H-\sum_j P_j H P_j.
\]
These pieces can be formed explicitly with the local excitation projectors, or by a \((k+1)\)-point local phase average for the complementary preserving piece. Define
\[
    \lambda(t)= \max_i\sum_{X\ni i}\|h_X^\perp(t)\|,\quad
    f(t)=\sqrt{\operatorname{Var}_{u}H(t)},\quad
    L=\int_0^T\lambda(t)\,dt,\quad S=\int_0^T f(t)\,dt .
\tag{1}
\]
Norms are operator norms; repeated supports may be combined or kept in the given decomposition. Number-preserving local terms can be arbitrarily large and are not charged in \(\lambda\). The same \(f\) is obtained from \(H_\perp\), since the zero-excitation sector is one-dimensional.

**Theorem.** For fixed \(d,k\), the number cutoff
\[
             m=\min\{n,\lceil C e^{C L}(1+S^2+\log(2/\epsilon))\rceil\}
\tag{2}
\]
suffices to approximate the complete evolved state from \(u\) in vector norm \(\epsilon\). Use the compression of the *full* Hamiltonian to sectors at most \(m\); no commutation or restriction on geometric degree is needed. Binary durations and coefficients with standard polynomial-bit descriptions give deterministic polynomial-bit-time preparation of a product-superposition description at fixed \(L,S,\epsilon\), with deterministic specified product-effect probabilities and randomized weak product-POVM sampling as in [the two-body theorem](FactorIntegratedExcitationAction.md). This is not a general simulation of BQP. Locally purified mixed product inputs are covered with the quantities in (1) measured in that enlarged reference space.

The new ingredient is the following sector inequality, independent of geometry:
\[
     \|P_{j+r}H P_j\|\le C\bigl((j+1)\lambda+
                                  \sqrt{j+1}\,f\bigr)
                  \qquad(0<|r|\le k).
\tag{3}
\]
We prove it without requiring a special shape for the vacuum creation tensors.

## 1. Subtract the actual pure creation parts

Suppress the segment time and work with the supplied \(h_X^\perp\). For each nonempty \(Y\subseteq X\), take the component of \(h_X^\perp u_X\) that is excited at exactly \(Y\). It has form \(w_{X,Y}\otimes u_{X\setminus Y}\), with \(w_{X,Y}\in\bigotimes_{i\in Y}u_i^\perp\) and \(\|w_{X,Y}\|\le \|h_X^\perp\|\). At each \(Y\) define the pure creator
\[
       C_{X,Y}=|w_{X,Y}\rangle\langle u_Y|
          \quad\text{on }Y,\qquad C_Y=\sum_{X\supseteq Y}C_{X,Y}.
\]
All such operators are tensored with identities outside their supports. They increase \(M\) by exactly \(|Y|\) on their nonzero matrix entries, and their adjoints kill the vacuum. Thus
\[
      h_X^\perp=\widetilde h_X+
           \sum_{\emptyset\ne Y\subseteq X}(C_{X,Y}+C_{X,Y}^\dagger),
       \qquad \widetilde h_X=\widetilde h_X^\dagger,\quad
                       \widetilde h_X u_X=0 .
\tag{4}
\]
There is no vacuum scalar in \(h_X^\perp\). The local residual has the same support and norm at most \(C_k\|h_X^\perp\|\). For each \(b=1,\ldots,k\), set \(C_b=\sum_{|Y|=b}C_Y\) and \(f_b=\|C_b u\|\). The \(C_Yu\)'s live on mutually orthogonal support sectors, so
\[
      \sum_b f_b^2=f^2,\qquad
          f_b^2=\sum_{|Y|=b}\left\|\sum_X w_{X,Y}\right\|^2,\qquad
          \max_i\sum_{|Y|=b:\,i\in Y}\|C_Y\|\le C_k\lambda.
\tag{5}
\]
In particular different supplied terms driving the same pure excitation are combined coherently before the source size is counted.

We will repeatedly use an elementary incidence bound. Suppose \(B=\sum_Z B_Z\) has supports \(|Z|\le k'\), each summand and its adjoint kill \(u_Z\), and \(\max_i\sum_{Z\ni i}\|B_Z\|\le g\). In an adapted product basis, for an input string of size \(j\), only summands meeting its occupied sites can act. Each allowed local column has absolute sum at most \(d^{k'/2}\|B_Z\|\) by Cauchy--Schwarz on its at most \(d^{k'}\) rows. Thus the maximum column sum from size \(j\) is at most \(d^{k'/2}j g\). The same argument for \(B^\dagger\) bounds the row sum on a target size \(j+r\) by \(d^{k'/2}(j+r)g\). The matrix Schur bound yields
\[
                    \|P_{j+r}BP_j\|\le C_{d,k'}(j+1)g
                    \quad (|r|\le k').
\tag{6}
\]
If either size is zero the relevant column or row vanishes. Applying this to \(\sum_X\widetilde h_X\) already handles its contribution to (3).

## 2. A creator commutator with only linear active-site cost

Fix \(b\). The commutator of \(C_b^\dagger\) and \(C_b\) has terms \([C_Y^\dagger,C_Z]\) only when \(Y\cap Z\ne\emptyset\). Each term is supported on \(Y\cup Z\), has norm at most \(2\|C_Y\|\|C_Z\|\), and preserves total local excitation number there since both creators have the same size. Its reference-to-reference block is therefore a scalar \(\nu_{Y,Z}\). Subtracting \(\nu_{Y,Z}I\) gives a local operator whose right and left reference vectors both vanish, with norm at most \(4\|C_Y\|\|C_Z\|\). This is true term by term even though a summand before summing over \(Y,Z\) need not be Hermitian.

Let \(g_b=\max_i\sum_{Y\ni i,\,|Y|=b}\|C_Y\|\). For any fixed site \(i\), the sum of norms of these shifted commutator terms incident at \(i\) is at most
\[
\begin{split}
  4\sum_{\substack{Y\cap Z\ne\emptyset\\ i\in Y\cup Z}}
                             \|C_Y\|\,\|C_Z\|
   &\le 8\sum_{Y\ni i}\|C_Y\|
                       \sum_{j\in Y}\sum_{Z\ni j}\|C_Z\|\\
   &\le 8b\,g_b^2 .
\end{split}
\tag{7}
\]
The sum of the subtracted scalars is the vacuum expectation of the commutator, equal to \(f_b^2\), because \(C_b^\dagger u=0\). The shifted residual is size preserving. By the incidence estimate (6) with the same input and output size (the sharper \(Cj g\) there),
\[
      \|P_j([C_b^\dagger,C_b]-f_b^2 I)P_j\|
                                  \le C_{d,k}j\,\lambda^2 .
\tag{8}
\]
This step uses only overlapping local supports and the exact vacuum scalar, not a bosonic approximation or a tensor norm assumption.

Let \(a_j=\|C_b P_j\|^2\), and put \(a_j=0\) for negative \(j\). On sector \(j\), \(C_b^\dagger\) has norm \(\sqrt{a_{j-b}}\) by adjunction and the exact size shift. Thus (8) gives
\[
                         a_j\le a_{j-b}+f_b^2+C_{d,k}j\lambda^2 .
\tag{9}
\]
Iterating in jumps of \(b\) yields
\[
        \|C_b P_j\|
            \le C_{d,k}\left(\sqrt{j+1}\,f_b+(j+1)\lambda\right).
\tag{10}
\]
The adjoint has the corresponding bound, including sectors below \(b\) where it is zero. Equations (4), (6), (10), and the orthogonal source accounting (5) prove (3). In particular the number of factors in an arbitrary fixed local creation term does not force a power \(j^{b/2}\) when an incidence norm is available.

## 3. Consequences for time evolution

Apply the exponentially weighted count argument of the two-body theorem to (3). Its argument uses a fixed finite bandwidth: replace the two shifts by shifts up to \(k\), use \(e^{r\theta}-1\le C_k\theta\) for \(0\le\theta\le1\), and collect the weighted neighboring squared norms. Separating \(f\sqrt{j+1}\) from \(\lambda(j+1)\) gives the same decay \(\theta_*=\exp[-C(L+1)]\) and tail prefactor \(\exp[C(1+S^2)]\) there. More explicitly the inequality \(\sqrt{j+1}\le xj+2/x\) with \(x=(1+S)^{-1}\), and \(\theta'=-C(\lambda+xf)\theta\), gives that bound. Compressed Duhamel now sees only the first \(k\) outside sectors and bounds its forcing by \(C(m+k+1)(\lambda+f)\) times the escaped norm. Integrating then choosing (2) bounds the vector error, uniformly along the trajectory. Orthogonality of distinct number changes is unchanged.

The bit calculation is likewise unchanged: compressed basis dimension \((2+nd)^{O(m+1)}\), entry calculations from bounded-support terms, and rounded scaling and squaring of a Hermitian compressed generator even if its norm is exponentially large in the input bit count. The only charged norms were used to prove the cutoff, not to discard the preserving Hamiltonian or its phases. For a mixed local product use a local purification and increase \(d\) by at most its square. Strong readout here refers to specified products of local effects; full product POVM output uses randomized sequential sampling as in the original proof.

The three-site barrier is compatible with this theorem. For its generator
\((\sum_{i<j}Q_iQ_j)(\sum_t X_t)/\binom a2\)
an active control participates in \(a(a-1)\) terms of norm \(1/\binom a2\), and a target participates in \(\binom a2\), so its displayed incidence is 2 and 1 respectively. Each doubling has constant incidence action. The convergent nuclear-flattening action there does not bound this **integrated incidence** resource. In particular the extra hypothesis has calculable content rather than exploiting the known zero-source propagation.

Kuwahara [arXiv:1509.00521](https://arxiv.org/abs/1509.00521) uses \(g\)-extensive interaction incidence for operator-spreading bounds, and [Kim–Kuwahara, arXiv:2411.02140v3](https://arxiv.org/abs/2411.02140v3) use centered low-deviation Hamiltonian blocks in gapped ground-state estimates. [Wild–Alhambra, arXiv:2210.11490](https://arxiv.org/abs/2210.11490) give local short-time classical physics simulations by cluster expansions. The incidence resource and local centering are therefore not new. The claim here is the exact variance-sensitive creator commutator bound and its finite-time full-state bit consequence, with no charge for arbitrary preserving blocks. No general classical algorithm for unrestricted \(k\)-local circuits is inferred.

The companion finite checks verify the creator/residual splitting, cancellation in the vacuum variance, overlap-only commutators, their shifted local reference null vectors, and the sector norm recurrences on exact small matrices.
