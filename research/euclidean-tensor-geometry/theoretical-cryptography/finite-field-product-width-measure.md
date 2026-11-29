# The width measure determines the forward law of finite-field matrix products

**Scope.** The matrices below are independently sampled from completely specified uniform finite-field laws. Widths are given, not unknowns to be estimated from observations. The identifiability assertion is about equality of mathematical laws, without inference, efficiency, or security claims.

Fix a prime power \(q\), and let \(n\to\infty\). Take any finite sequence of internal dimensions \(w_{n,1},\ldots,w_{n,l_n}\ge 0\), with no restriction on depth or on the order of widths. Write \(w_{n,0}=w_{n,l_n+1}=n\). Let \(Z_n=G_1\cdots G_{l_n+1}\), where \(G_i\) is uniform of shape \(w_{n,i-1}\times w_{n,i}\) over \(\mathbb F_q\), independently across \(i\). A zero width simply forces a zero product. The benchmark is a single uniform \(n\times n\) matrix \(U_n\). Define
\[
 a_{n,i}=w_{n,i}-n,\quad h(a)=q^{-a}/(q-1),\qquad
 \nu_n=\sum_{i=1}^{l_n}h(a_{n,i})\delta_{q^{-a_{n,i}}},\quad
 H_n=\nu_n([0,\infty)).
\]

**Results.**

1. For any finite \(n\), the exact law of \(Z_n\) depends only on the multiset of internal dimensions. For comparison with \(U_n\) the rank is sufficient, and the likelihood ratio is nondecreasing in the rank deficiency. Thus the exact matrix total variation distance is the supremum of upper-tail differences of their deficiency laws.
2. For any subsequence on which \(H_n\) is bounded and \(\nu_n\) converges weakly to a finite measure \(\nu\), deficiency converges in total variation to an explicit law \(J_\nu\) below. The total variation distance of the full product to \(U_n\) tends to \(d_{\rm TV}(J_\nu,J_0)\). Different width measures give different \(J_\nu\). In particular, among bounded sequences \(H_n\), having a limiting deficiency law is equivalent to having a limiting width measure.
3. The full matrix distance tends to zero exactly if \(H_n\to0\) and tends to one exactly if \(H_n\to\infty\). If \(H_n\to0\) through nonzero values, the distance is \((W_\infty+o(1))H_n\), where \(W_j=\prod_{v=1}^j(1-q^{-v})\), \(W_0=1\) and \(W_\infty>0\). In the widely overcomplete case \(\min_i a_{n,i}\to\infty\), \(H_n\to t<\infty\), the limiting width measure is \(t\delta_0\): it is a continuous-time pure-birth clock followed by one ordinary square-matrix rank step, not an independent Poisson number of losses.

All limits hold over arbitrary prime powers \(q\) fixed. The depth can be much larger than polynomial in \(n\); its effect enters through the full width measure. The claims concern exactly uniform factor entries, not universality over nonuniform entries.

## 1. A simultaneous rank eigenbasis

For integers \(w,r\ge0\), let \(B_w(r,s)\) be the probability that an independent uniform \(r\times w\) matrix has rank \(s\). Given a fixed partial product of rank \(r\), multiplying by a fresh factor of width \(w\) gives iid columns uniform in the image of that partial product. Hence the rank becomes a \(B_w\) step, starting at rank \(n\).

For \(j\ge0\), write \(b_j(r)\) for the probability that a uniform \(j\times r\) matrix has full row rank. Thus \(b_j(r)=0\) for \(r<j\), and otherwise \(b_j(r)=\prod_{i=0}^{j-1}(1-q^{i-r})\), including \(b_0=1\). The following identity enables the reduction:
\[
                         B_w b_j=b_j(w)\,b_j.                         \tag{1}
\]
Indeed take independent uniform \(A\) of size \(j\times r\) and \(B\) of size \(r\times w\). Condition on \(B\): the chance \(AB\) has full row rank is \(b_j(\operatorname{rank}B)\). Condition on \(A\): it is zero if \(A\) is deficient, and \(b_j(w)\) on full rank. The resulting \(b_j\), \(0\le j\le n\), give a triangular basis of functions on \(\{0,\ldots,n\}\) with nonzero diagonal. Thus every \(B_w\) has this common exact eigenbasis. In particular, reordering the widths cannot change the final rank law.

The product law and the single-matrix benchmark are both invariant under left and right multiplication by \(\operatorname{GL}_n\). This group is transitive on each rank stratum by elimination, so the conditional law at a specified rank is the same uniform law for both. Consequently their matrix TV is exactly their rank TV, and the statement about reordering holds as a matrix law, not just a moment identity.

Let the deficiency immediately before the last width \(n\) step be \(X_n\). Conditional on \(X_n=x\), the final deficiency \(j\) is \(n-\operatorname{rank}(B)\) for a uniform \((n-x)\times n\) matrix \(B\). Denote its law by \(p_{n,x}\); then \(p_{n,0}\) is the benchmark. Counting a rank-\(r\) matrix by two full-rank factors modulo \(\operatorname{GL}_r\) gives the probability of rank \(r\) in uniform \(u\times w\) as
\[
 q^{-(u-r)(w-r)}\frac{W_uW_w}{W_{u-r}W_{w-r}W_r},\quad
                  0\le r\le\min(u,w),                               \tag{2}
\]
and zero outside. For \(0\le x\le n\) we obtain, for all \(0\le j\le n\),
\[
 \frac{p_{n,x}(j)}{p_{n,0}(j)}
     =\frac{W_{n-x}}{W_n}\prod_{i=0}^{x-1}(q^j-q^i).                  \tag{3}
\]
When \(j<x\) the product is zero, and for \(j\ge x\) its factors are positive and increasing; \(x=0\) gives 1. The final likelihood ratio is the \(X_n\)-average of (3), hence nondecreasing. Its positive set relative to 1 is an upper tail, proving the exact threshold statement.

## 2. The finite-offset kernels and the wide-factor clock

Switch now to deficiency \(x=n-r\). A width \(n+a\) defines the transition \(K^{(n)}_a\) on \(x\in\{0,\ldots,n\}\); extend it at \(x>n\) as the identity, only to compare kernels on a common state space. For fixed integer \(a\) and fixed \(x\ge0\), (2) gives the limiting kernel
\[
 K_a(x,y)= q^{-(y-x)(y+a)}
                 \frac{W_\infty}{W_{y-x}W_{y+a}},
 \qquad y\ge\max(x,-a),                                               \tag{4}
\]
and zero for other \(y\). This is convergence in row total variation. To see that no mass escapes, if the rank of an \(r\times w\) matrix drops by at least \(s\) below \(r\), its left nullspace contains an \(s\)-plane. The number of such planes is at most \(W_\infty^{-1}q^{s(r-s)}\) by the full-row-rank count in (1), and a given plane annihilates all \(w\) independent columns with probability \(q^{-ws}\). Thus the probability is at most \(W_\infty^{-1}q^{-s(w-r+s)}\) (zero if \(s>r\)). This is a uniform summable tail at fixed \(a,x\). The \(K_a\)'s commute: (1) gives finite-dimensional commutation, and row TV convergence implies strong convergence when acting on any fixed probability measure by dominated convergence. It also implies convergence under a fixed finite composition.

For wide factors there is a uniform transition approximation not requiring bounded \(x\). Set
\[
 \mathcal L(x,x+1)=q^{-x},\qquad \mathcal L(x,x)=-q^{-x},
 \qquad Q_t=\exp(t\mathcal L).
\]
The conservative pure-birth process for \(Q_t\) starting at 0 has independent holding times \(q^x E_x\) at state \(x\), with standard exponentials \(E_x\). This identifies \(Q_t\) explicitly. Its rate is bounded by 1; for instance uniformization gives \(Q_t=e^{-t}\sum_{j\ge0}t^j(I+\mathcal L)^j/j!\), a Markov kernel. Thus a one-step kernel \(I+h\mathcal L\) for \(0\le h\le1\) differs from \(Q_h\) by \(O(h^2)\) uniformly in row TV. This follows directly by the norm-convergent exponential series and the bounded absolute row-sum norm of \(\mathcal L\).

For \(a\ge1\) and \(x\le n\), the sum of the factors omitted from 1 in the full-row-rank product is
\[
 \sum_{i=0}^{n-x-1}q^{i-(n+a)}
         =h(a)(q^{-x}-q^{-n}).
\]
The probability of at least one loss equals this up to \(O(h(a)^2q^{-2x})\) by the first two product bounds. The chance of at least two losses is \(O_q(h(a)^2q^{-2x})\) by the preceding two-plane bound. Both conclusions include rank zero by using empty products. The uniform approximation on the extended state space is therefore
\[
 \sup_x d_{\rm TV}\big(K_a^{(n)}(x,\cdot),Q_{h(a)}(x,\cdot)\big)
                  \le C_q\big(h(a)^2+h(a)q^{-n}\big).                 \tag{5}
\]
At \(x>n\) the extra error is at most \(h(a)q^{-x}\). Formula (5) passes to \(K_a\) at every fixed \(x\), with no \(q^{-n}\) term. Hence \(Q_t\) commutes with every \(K_a\), since it is the row-uniform limit of \(K_b^{\lfloor t/h(b)\rfloor}\) as \(b\to\infty\), and each of these commutes.

For bounded \(H_n\) all the measures have compact support in a fixed \([0,C]\): any atom location \(q^{-a}\) is bounded by \((q-1)H_n\). For every finite integer \(a\), the limiting mass at the isolated point \(q^{-a}\) is of the form \(m_a h(a)\) with \(m_a\) a nonnegative integer, and the count of offset-\(a\) factors is eventually \(m_a\). This uses weak convergence with a continuous separating test for that isolated point. The remaining possible mass is \(t=\nu(\{0\})\). Define the limiting final deficiency by
\[
       J_\nu\ \sim\  \delta_0
               \left(\prod_{a\in\mathbb Z} K_a^{m_a}\right)
                      Q_t K_0.                                     \tag{6}
\]
The product of kernels converges in row-uniform TV independently of order. Indeed only finitely many nonpositive offsets appear, and
\(\sup_x d_{\rm TV}(K_a(x,\cdot),\delta_x)\le h(a)\) for positive \(a\) by the full-row-rank product (or direct union bound); \(\sum_a m_a h(a)<\infty\). Probability kernels contract TV, making the partial products Cauchy under arbitrary reorderings. The terminal \(K_0\) is always present: it is not part of the internal width measure.

To prove convergence to (6), choose large integer \(A\) and reorder the finitely many offsets \(a\le A\) first, using (1). They converge by fixed-offset row TV. The remaining offsets \(a>A\) can be replaced collectively by \(Q_{\sum_{a>A}h(a)}\) with an error at most \(C_q (q^{-A}+q^{-n})H_n\) by (5), telescoping, TV contraction, and \(Q_uQ_v=Q_{u+v}\). The sum for this wide portion tends to \(t+\sum_{a>A}m_a h(a)\); its boundary can be placed strictly between successive atom locations. Finally let \(A\to\infty\). The terminal \(K^{(n)}_0\) converges as above. This proves total variation convergence of the deficiency law. In particular \(J_0=\delta_0 K_0\) has mass \(W_\infty q^{-j^2}/W_j^2\) at \(j\ge0\). Benchmark convergence, and sufficiency of rank, give the matrix distance limit.

By (4) and (3), the likelihood ratio after the last step, from preterminal deficiency \(x\), to \(J_0\) at \(j\) is \(\prod_{i=0}^{x-1}(q^j-q^i)\). Taking the mixture over the preterminal law in (6) preserves monotonicity and yields the exact limiting threshold profile
\[
  d_{\rm TV}(J_\nu,J_0)=\max_{j\ge0}
             \big(\Pr[J_\nu\ge j]-\Pr[J_0\ge j]\big).                 \tag{7}
\]
The tails tend to zero, so the supremum is attained, including the trivial zero profile. This is a law for the full observed random matrix in the sense of TV, not just a bound based on one statistic.

## 3. The limiting width measure is uniquely encoded in the family of rank laws

For each \(k\ge0\), define a bounded test of finite support
\[
       F_k(x)=1_{\{x\le k\}}/W_{k-x}.
\]
By (1) with \(j=n-k\), then \(n\to\infty\), \(K_a F_k=\lambda_a(k)F_k\), with \(\lambda_a(k)=W_\infty/W_{k+a}\) if \(k+a\ge0\) and 0 otherwise. Indeed \(b_{n-k}(n-x)=1_{\{x\le k\}} W_{n-x}/W_{k-x}\), and division by \(W_\infty\) makes uniform convergence on its fixed support. We have exactly \(\mathcal L F_k=-q^{-k}F_k\) by \(W_{k-x}/W_{k-x-1}=1-q^{-(k-x)}\), including \(x=k\). Hence
\[
   \frac{\mathbb E F_k(J_\nu)}
    {F_k(0)\lambda_0(k)}
    =e^{-tq^{-k}}\prod_a\lambda_a(k)^{m_a}.                           \tag{8}
\]
For \(k\) sufficiently large the right side is positive. With \(z=q^{-k}\), its logarithm is the value there of the analytic power series near zero
\[
   -\sum_{\ell\ge1}\frac{(q-1) z^\ell}{\ell(q^\ell-1)}
                       \int y^{\ell-1}\,d\nu(y).                       \tag{9}
\]
For this formula expand log of the infinite product
\(\lambda_a(k)=\prod_{v=1}^\infty(1-zq^{-a}q^{-v})\).
The series is uniformly absolutely convergent after summing against the finite width measure for \(|z|\) small relative to the support bound. The atom at zero contributes only the first coefficient, namely \(-tz\), as needed. The first coefficient of (9) reads the total width mass and subsequent coefficients distinguish its allocations.

If two width measures give the same final law, (8) gives coincidence at infinitely many \(q^{-k}\) tending to zero. The identity theorem forces equality of all coefficients of (9), hence equality of compactly supported finite measures by polynomial approximation of continuous functions. This proves injectivity even in the presence of arbitrarily many small mass atoms. Conversely, (8) for all \(k\) determines the law since these tests have a triangular system on the integer states. Therefore the classification of limits is exact. Bounded \(H_n\) makes the width measures precompact on a fixed compact interval; if the deficiency law converges, all width-measure subsequential limits give that law and so must coincide. This proves the stated equivalence.

For an illustration, at \(q=2\) one extra square internal factor and the wide clock with \(t=1\) have the same total width mass 1, but their limiting full-rank probabilities are \(W_\infty^2\) and \(W_\infty e^{-1}\), respectively. Higher terms in (9) distinguish them. Thus, except in the purely wide limit, the aggregate width hazard alone does not specify the limiting law.

## 4. The two endpoints and the sharp small-mass asymptotic

If any internal width is below \(n\), full rank is impossible; otherwise the probability of full rank after all internal widths is the product of their full-row-rank probabilities at rank \(n\). It is bounded by \(\exp[-(1-q^{-n})H_n]\) in either case. The full-rank event after the final step then gives the lower bound
\[
 W_n\big(1-e^{-(1-q^{-n})H_n}\big)\le
               d_{\rm TV}(\mathcal L(Z_n),\mathcal L(U_n)).
\]
For the upper bound condition on whether there is any preterminal loss: if not, the final product is uniform. This gives an upper bound \(\min(1,H_n)\) by the one-step union bound when all widths are at least \(n\); when a width is narrower, \(H_n>1\) and the bound is trivial. These prove the zero endpoint in both directions.

If \(H_n\to0\), all widths are eventually wider than \(n\) and (5)'s one-loss and two-loss estimates show
\[
 \Pr(X_n=1)=(1-q^{-n})H_n+O_q(H_n^2),\qquad
 \Pr(X_n\ge2)=O_q(H_n^2).
\]
For the latter, use the one-step two-loss bound and the sum over pairs of distinct steps of the products of their upper bounds \(h(a)\); for the former subtract from the complementary full-rank product. The difference between the final law and its benchmark is then \(H_n(1-q^{-n})(p_{n,1}-p_{n,0})+O_q(H_n^2)\) in TV norm, even if \(H_n\) tends to zero faster than any power of \(q^{-n}\). The ratio of the limiting \(p_{n,1}\) to the limiting \(p_{n,0}\) is \(q^j-1\), which is below 1 only at \(j=0\) and is exactly 1 at \(j=1\) for \(q=2\). Thus their limiting distance is \(W_\infty\), proving the first-order constant.

If \(H_n\to\infty\), fix a nonnegative integer \(b\) and consider the chance \(X_n\le b\). An offset \(a<-b\) makes this impossible. Otherwise, at any state \(x\le b\) and for \(n>b\), the conditional probability of loss is at least \(c_{q,b}\min(1,h(a))\): when \(n+a<n-x\) loss is forced; otherwise the last full-rank factor alone gives loss probability at least \(q^{-(a+x+1)}\). For these offsets \(h(a)\le h(-b)\), so the sum of the lower bounds diverges. Using independent uniforms for the loss indicators, the number of losses unless the state has already passed \(b\) dominates a sum of independent Bernoulli variables with those lower bounds. That sum has diverging mean and variance at most its mean. Thus \(\Pr(X_n\le b)\to0\), and the same is true after the terminal step. The reference deficiency is tight, so the matrix TV tends to one. Conversely, a bounded \(H_n\) subsequence has a compact width limit subsequence and a proper \(J_\nu\). Its distance from \(J_0\) is strictly less than one, since \(J_0\) has positive mass at every finite state. This proves the one endpoint in both directions.

## Sources and replay

- The single uniform rectangular rank count and its tight rectangular limit are classical; see [Fulman–Goldstein](https://arxiv.org/abs/1211.0504). We use (2) and a short direct tail proof, not a rate from that work.
- [Van Peski, Local limits in p-adic random matrix theory, §1.2](https://arxiv.org/abs/2310.12275), its [reflected Poisson walk companion](https://arxiv.org/abs/2312.11702), and [Nguyen–Van Peski, Rank fluctuations of matrix products](https://arxiv.org/abs/2409.03099) treat related rank processes, including logarithmically growing deficiency of long products of square matrices and its local fluctuations. We do not claim novelty for a geometric-rate holding-time mechanism in discrete random matrix theory or a stronger universality class. Here the constant-deficiency window permits arbitrarily heterogeneous internal dimensions, jointly retains finite-width atoms and an arbitrarily wide clock, and classifies their **full forward TV** through the identifiable width measure (8)–(9).
- For uniform entries in a fixed finite product of fields, the same forward laws decompose independently into their residue components. The sufficient statistic is then the vector of ranks and the TV comparison is of their joint product laws. This follows by direct coordinate factorization; no assertion is made about nonreduced rings or nonuniform factors.

The adjacent standard-library checker independently counts small matrices and rank chains, verifies the common eigenbasis, monotone likelihood ratio, wide-step estimate, and specific spectral-limit identities. It does not replace the infinite-depth proof.
