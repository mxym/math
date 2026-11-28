# Arbitrary compound Poisson noise has the same product obstruction

The exchangeable-jump assumption in the [one-jump product theorem](exchangeable-poisson-product-gap.md) is unnecessary for the limiting optimum. An arbitrary translation-invariant continuous-time convolution process on the product group can have completely different rates in different coordinates. It still cannot approximate an independent product beyond the same sharp \(1-e^{-1}\) total-variation barrier when the scalar law fails the closure test.

The key is a deterministic coordinate restriction, not an averaging of time-one laws. Averaging a time-one law over permutations need not produce a convolution endpoint. Instead we find coordinates with approximate permutation symmetry at several explicitly chosen times. Among those times there is one where the very fast rates have already generated an almost uniform subgroup, while the remaining rates are still visible to first order. The quotient generator can then be symmetrized with controlled error.

## 1. Statement and consequence

Let \(G\) be a fixed finite abelian group. Let \(\mathcal A_n\) consist of all \(\tau_b\operatorname{CP}(L)\) on \(G^n\), with arbitrary deterministic \(b\in G^n\) and arbitrary finite nonnegative jump measure \(L\) on \(G^n\). As in the preceding note, \(\mathcal C_n\subseteq\mathcal A_n\) denotes the same class when \(L\) is exchangeable under permutations and \(b\) is diagonal. Mass of \(L\) at zero has no effect. A coordinate projection sends a compound Poisson law to the compound Poisson law of the projected measure.

**Restriction theorem.** For every \(k\), \(\epsilon>0\) and fixed \(G\), there is an \(F_G(k,\epsilon)<\infty\) such that for all \(n\ge F_G(k,\epsilon)\), every \(\nu\in\mathcal A_n\) has a \(k\)-coordinate projection at TV distance at most \(\epsilon\) from \(\overline{\mathcal C_k}\). The threshold is independent of every original rate and of \(b\). An explicit, very large finite Ramsey bound is given below.

In particular let \((\eta_n)\) be a consistent exchangeable family of laws on the \(G^n\) (each ordered \(k\)-coordinate restriction of \(\eta_n\) is \(\eta_k\)). Write \(d_{\mathcal A}(n)\) and \(d_{\mathcal C}(n)\) for the infimum distance of \(\eta_n\) from the two classes. The restriction theorem and contraction of TV imply, for \(n\ge F_G(k,\epsilon)\),
\[
 d_{\mathcal A}(n)\ge d_{\mathcal C}(k)-\epsilon .
\]
Both sequences are nondecreasing by projection, and \(d_{\mathcal A}(n)\le d_{\mathcal C}(n)\). Thus their limits agree and equal \(\sup_k d_{\mathcal C}(k)\). The finite exchangeability in this conclusion is on the approximating law's rates, not merely on the target.

Taking \(\eta_n=\mu^{\otimes n}\) and applying the preceding theorem gives
\[
 \lim_{n\to\infty}\inf_{\nu\in\mathcal A_n}\|\mu^{\otimes n}-\nu\|_{\rm TV}
 =
 \begin{cases}
 0,&\mu\in\mathcal E(G),\\
 1-e^{-1},&\mu\notin\mathcal E(G),
 \end{cases}
 \qquad
 \mathcal E(G)=\{\tau_g(\operatorname{Unif}(H)*\operatorname{CP}(L)):g\in G,H\le G,L\ge0\}.
 \tag{1}
\]
Here the scalar condition and the matching rate-one construction are from that theorem. For the wrapped centered discrete Gaussian on \(\mathbb Z/q\mathbb Z\), (1) is zero for \(q\le3\) and \(1-e^{-1}\) for every fixed \(q\ge4\) and fixed positive width. This holds even against arbitrary heterogeneous rates and arbitrary deterministic translations on all coordinates. The sharper \(O(\log^2 n/n)\) rate and near-optimal single-mark structure proved there are not claimed for arbitrary rates. Nor is this a claim for general state-dependent Markov generators, security reductions, or hidden data.

## 2. An endpoint from finitely many approximately symmetric time slices

Fix \(k\ge2\), \(G\ne\{0\}\), \(K=G^k\), \(D=|K|\), \(R=D-1\). Write \(\|p-q\|_{\rm TV}=\frac12\|p-q\|_1\). Fix \(0<\epsilon<1/8\), without loss of generality. Define
\[
  c_K=\min_{\chi\in\widehat K,\ x\in K:\ \chi(x)\ne1}
                      (1-\operatorname{Re}\chi(x))>0 .
\]
Starting with \(B_0=1\), for \(i=0,\ldots,R\) define times and thresholds
\[
  A_i=DB_i,\qquad t_i=\frac{\epsilon}{100(1+A_i)^2},\qquad
  B_{i+1}=\max\!\left(B_i+1,\frac{\log(100D/\epsilon)}{c_Kt_i}\right),
  \qquad \delta=\frac{\epsilon\min_i t_i}{100}.                    \tag{2}
\]
These times and \(\delta\) depend only on \(G,k,\epsilon\).

We show that if \(\nu_t=\operatorname{CP}(tL)\) on \(K\) satisfies
\[
             \|\nu_{t_i}-\sigma\nu_{t_i}\|_{\rm TV}\le2\delta
       \quad\text{for all }i=0,\ldots,R,\ \sigma\in\operatorname{Sym}(k), \tag{3}
\]
then \(\nu_1\) is within \(\epsilon\) of the closure of unshifted exchangeable endpoints. Delete the mass at zero. Among the \(R+1\) disjoint intervals \((B_i,B_{i+1}]\), at least one is empty of the \(R\) nonzero point rates. For its index \(i\), split \(L=L_{\rm lo}+L_{\rm hi}\) at \(B_i\). The low total is at most \(A_i\), and every nonzero high rate is strictly above \(B_{i+1}\). Let \(H\) be the subgroup generated by the elements with high rates and \(U_H\) its uniform law.

For \(t=t_i\) or \(t=1\), the Fourier formula for the compound Poisson process gives
\[
             \|\nu_t-U_H*\operatorname{CP}(tL_{\rm lo})\|_{\rm TV}
                             \le \epsilon/200.                   \tag{4}
\]
Indeed the transforms are identical on characters trivial on \(H\); on every other character some high rate contributes at most \(-c_K B_{i+1}t\) to the real logarithm. All other contributions are nonpositive. The other law has Fourier transform zero there, so Fourier inversion bounds TV by \(D/2\) times \(\exp(-c_K B_{i+1} t)\).

The low part at time \(t_i\) is within \(t_iA_i\le\epsilon/100\) of \(\delta_0\), by the probability of a positive count. Equations (3) and (4) now imply
\[
         \|U_H-\sigma U_H\|_{\rm TV}
                     \le 2(\epsilon/200+\epsilon/100)+2\delta <1/2 .
\]
If \(H\) and \(\sigma H\) are distinct, their intersection has index at least two in each, and the two uniform laws are at distance at least \(1/2\). It follows that \(H\) is invariant under all coordinate permutations.

Project to \(K/H\), on which these permutations act. The high rates disappear **exactly** there, avoiding amplification of (4) by the small time. Let \(\bar L\) be the quotient low rates with zero mass removed, let \(a=\bar L(K/H)\le A_i\), and put \(T=\bar L-a\,\delta_0\). The projected time-\(t_i\) law is \(\exp_*(t_iT)\), the exponential for convolution of signed measures. Since \(\|T\|_1\le2A_i\), the exponential series gives
\[
         \|\exp_*(t_iT)-\delta_0-t_iT\|_1
                     \le 4t_i^2A_i^2 .
\]
For example the series tail is bounded by \(\frac12(2t_iA_i)^2e^{2t_iA_i}\) and \(t_i A_i\le\epsilon/100\). The quotient version of (3), using the same estimate for \(\sigma T\), yields
\[
   \|T-\sigma T\|_1
       \le 4\delta/t_i+8t_i A_i^2
       \le 0.12\,\epsilon.                                       \tag{5}
\]
Thus the average \(\bar L_{\rm sym}\) of \(\bar L\) over permutations is nonnegative, invariant, and within \(0.12\epsilon\) in \(L^1\) of \(\bar L\) off the origin. Common Poisson clocks for the overlap of two finite rate measures show that their time-one laws have TV distance at most the \(L^1\) difference of those rates: the probability of a positive count from either unmatched part is at most this difference.

Lift \(\bar L_{\rm sym}\) uniformly on each quotient coset to an invariant rate measure \(\widetilde L\) on \(K\). Uniform lifting through \(H\) is an isometry for TV on laws on \(K/H\). Consequently \(U_H*\operatorname{CP}(L_{\rm lo})\) is within \(0.12\epsilon\) of \(U_H*\operatorname{CP}(\widetilde L)\). The latter is in the claimed closure: approximate \(U_H\) by adding diverging equal rates on \(H\setminus\{0\}\), which are invariant. Using (4) at time one proves the desired \(\epsilon\) bound.

## 3. Simultaneous symmetry by a finite restriction

We give one explicit form of the sampling step. It is a variant of the argument for [Trotter and Winkler, Ramsey Theory and Sequences of Random Variables, Theorems 8.2 and 8.4](https://posets.tcs.uj.edu.pl/archive/attachements/Papers/105-CPC-WTTandPW.pdf). Their theorem could instead be applied directly to a finite coordinate alphabet containing the whole vector of sampled times. The new restriction must preserve the class of convolution endpoints, for which the time-slice argument above, rather than just a fit of the endpoint by an i.i.d. mixture, is necessary.

Let \(X(t)\) be the original unshifted compound Poisson process on \(G^n\). Select at least \(n/|G|\) coordinate indices where the deterministic shift \(b\) has a common value, using the pigeonhole principle. To keep the proof quantitative, set
\[
         \beta=\left(\frac{\delta}{20kD}\right)^2,\qquad
         u=\beta/D,\qquad s=\lceil1/\beta\rceil.
\]
Color each increasing \(k\)-tuple of selected indices by the entries of the \(D\)-point probability table of its projection at every \(t_i\) from (2), each rounded down in bins of width \(u\). There are at most
\[
             C=(\lceil1/u\rceil+1)^{(R+1)D}
\]
colors. If the number of selected coordinates is at least the \(k\)-uniform \(C\)-color Ramsey number for a homogeneous set of \(ks+k\) vertices, there is such a set. At every chosen time, all probability table entries for its ordered \(k\)-tuples then differ by at most \(u\).

To make the symmetry implication explicit, split the first \(ks\) vertices of the set into consecutive blocks \(I_1,\ldots,I_k\), each of size \(s\). Use the final \(k\) vertices as a reservoir: any pair from the first \(ks\) vertices is the first two elements of a \(k\)-tuple completed in the reservoir. Thus for one fixed symbol \(a\in G\), all probabilities \(\Pr(X_i(t)=a,X_j(t)=a)\) for distinct indices in the first \(ks\) vertices differ by at most \(\beta=Du\), by summing entries of the common approximate table. This works for \(k=2\) without using the reservoir. If \(Z_{r,a}\) is the fraction of symbol \(a\) in block \(r\) at that time, expanding its squares and cross products gives
\[
                    \mathbb E(Z_{r,a}-Z_{l,a})^2
                                      \le 2/s+4\beta .            \tag{6}
\]
For instance, choose one reference pair probability \(p\). Each within-block squared expectation is at most \(1/s+(1-1/s)(p+\beta)\), and the cross expectation for disjoint blocks is at least \(p-\beta\).

Let \(p_{\boldsymbol a}\) be the probability of a word \(\boldsymbol a=(a_1,\ldots,a_k)\) on the first \(k\) vertices of the homogeneous set. If one independent uniform index is taken from each block in order, the probability of that word is the expectation of \(\prod_r Z_{r,a_r}\), and differs from \(p_{\boldsymbol a}\) by at most \(u\). Replacing each factor by \(Z_{1,a_r}\) changes that expectation by at most \(k\sqrt{2/s+4\beta}\), from (6), telescoping and Cauchy–Schwarz. The last product is exactly invariant under permuting the symbols. Summing the resulting entry bounds gives TV distance at most
\[
                    D\big(u+k\sqrt{2/s+4\beta}\big)<2\delta
\]
between the \(k\)-coordinate law and any of its coordinate permutations. This reasoning holds at each chosen time for the same first \(k\) selected indices.

The projected process on those \(k\) indices satisfies (3) because coordinate projection is a group homomorphism. By Section 2 its time-one law lies within \(\epsilon\) of the closure of the unshifted exchangeable class. Its deterministic shift is diagonal on those indices, so the shifted law lies within \(\epsilon\) of \(\overline{\mathcal C_k}\) as well. This proves the restriction theorem. One valid \(F_G(k,\epsilon)\) is \(|G|\) times the indicated hypergraph Ramsey number (for \(k=1\) or trivial \(G\) none of the restrictions is needed). For \(\epsilon\ge1/8\), use any smaller error bound.

This result is an asymptotic universality argument for a specific convolution model, not a useful finite-dimensional approximation rate for arbitrary inputs or a time bound for recovering a representation. Its input in the Gaussian example is the whole supplied centered residue law, not observed states of an unknown process.
