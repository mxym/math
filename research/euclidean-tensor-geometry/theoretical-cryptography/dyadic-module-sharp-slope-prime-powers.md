# Asymptotically sharp determinant-slope balance at growing prime powers

The constant-factor slope estimate for dyadic random module kernels can be made asymptotically sharp whenever the prime-power modulus tends to infinity. The proof uses different arguments for long Frobenius orbits, bounded orbits, and the ramified tower. The pointwise theta window already yields the special case of one constraint at growing odd primes; the increment here is arbitrary fixed module constraint rank and growing prime powers, including powers of two and arbitrarily slow growth.

## 1. The result

Use the lattice \(\Lambda_A\), Euclidean coefficient normalization, and random ensemble of [the all-sublattice slope theorem](dyadic-random-module-slope-balance.md). Fix \(1\le k<\ell\), let the dyadic dimension \(n\to\infty\), and let \(q=p^a\to\infty\) be any sequence of prime powers (the prime may change). Put
\[
            s=q^{k/\ell},\qquad
            \mu_A=\min_{0\ne L\subseteq\Lambda_A}
                          (\det L)^{1/\operatorname{rank}L}.
\]
Then
\[
 \frac{\mu_A}{s}\ \longrightarrow\ 1\quad\hbox{in probability}.
                                                                    \tag{1}
\]
Moreover, the mean of \(\Theta_{\Lambda_A}(s)
=\sum_{v\in\Lambda_A}\exp(-\pi\|v\|^2/s^2)\) is \(e^{o(n)}\) along every such sequence. For any fixed \(0<\varepsilon<1\),
\[
        \Pr\{\mu_A<(1-\varepsilon)s\}
                            \le \exp[n\log(1-\varepsilon)+o(n)] .
                                                                    \tag{2}
\]
In particular the full determinant per dimension also tends to \(s\) in this relative sense, since \(\mu_A\le(\det\Lambda_A)^{1/(\ell n)}\le s\).

More explicitly, write \(\eta=2\min(k/\ell,1-k/\ell)>0\). For odd \(p\) and \(f=\operatorname{ord}_{2n}(p)\), one upper bound on the mean theta is
\[
        4^{n/f}\exp[C n e^{-c q^\eta}];                            \tag{3}
\]
for \(p=2\) it is \(8n\exp[C n e^{-c q^\eta}]\), with constants depending only on \(k,\ell\) for sufficiently large \(n,q\). When the odd residue degree \(f\) is bounded by a fixed constant, the mean instead stays bounded by \(1+e^{1/2}+o(1)\). These are different mechanisms, not an assumption that arbitrary finite-prime splits are independent at the base prime.

This is an abstract forward lattice-geometric statement. It does not determine exact semistability or find a minimizing sublattice. It does not give a solver, a distinguisher on unknown data, or any deployed parameter implication.

## 2. Sharp endpoints in the prefix bound

Write \(\alpha=k/\ell\) and \(\beta=1-k/\ell\). Retain the original unrelaxed scalar period sums from the prefix estimate in §3 of the slope theorem. Put
\[
             C_b=p^{-kb}\Theta_{p^{a-b}\mathbb Z}(s)^\ell,
                     \quad 0\le b\le a.
\]
The bound \(\Theta_{\lambda\mathbb Z}(s)\le1+s/\lambda\) gives \(C_b^{1/\ell}\le p^{-\alpha b}+p^{-\beta(a-b)}\). But the two endpoints are much sharper:
\[
  C_0=\Theta_{q\mathbb Z}(s)^\ell=1+O(e^{-cq^{2\beta}}),\qquad
  C_a=q^{-k}\Theta_{\mathbb Z}(s)^\ell=1+O(e^{-cq^{2\alpha}}).
                                                                    \tag{4}
\]
The first follows from the Gaussian series at \(q/s\), the second from scalar Poisson summation and \(s^\ell=q^k\).

For any integer \(h\ge1\) with \(p^h\to\infty\) in the family under consideration, the total interior cost satisfies
\[
                     \sum_{b=1}^{a-1} C_b^h
                              \le 2(1-\delta)^{\ell h}              \tag{5}
\]
for a fixed \(\delta>0\) when \(q,p^h\) are large. To verify the first half \(1\le b\le a/2\), apply the triangle inequality for the \(\ell h\)-norm to the two sequences \(p^{-\alpha b}\) and \(p^{-\beta(a-b)}\). The first has norm at most \(p^{-\alpha}(1-p^{-kh})^{-1/(\ell h)}\le 2^{-\alpha}+o(1)\). The second has norm at most \(a^{1/(\ell h)} q^{-\beta/2}=o(1)\). In the second half apply the same inequalities with \(b,a-b\) and \(\alpha,\beta\) interchanged. This is uniform since \(a\le\log_2 q\) and \(h\ge1\). Empty halves contribute zero.

For odd \(p\), use \(h=f\) so \(p^h\ge2n+1\), and sum the original prefix bound over local ideal lengths. The result is \((\sum_{b=0}^a C_b^f)^{n/f}\). By (4)–(5) this gives (3), in particular \(e^{o(n)}\) if \(f\to\infty\). For \(p=2\), use \(h=n\) and the ramified staircase of prefix periods: an ideal of size \(2^{nz+r}\) contributes at most \(C_z^{n-r}C_{z+1}^r\), with the full ideal an endpoint. Its sum is at most \(2n\sum_{b=0}^a C_b^n\), by the endpoint comparison. This gives the asserted even bound. It uses no odd-prime residue-degree argument for the ramified case.

## 3. Bounded odd Frobenius degree

Now suppose \(p\) is odd and \(f\le F\) along the sequence for a fixed \(F\). Put \(P=p^f\ge2n+1,\ g=n/f\). This implies \(p\ge(2n+1)^{1/F}\). We refine the first moment using contribution weights with their exact normalizations, rather than the less sharp prefix upper bound.

For each local factor, if the ideal generated by the tuple's entries has valuation \(b_0\in[0,a]\) (where \(a\) means all zero), its probability of satisfying the \(k\) random equations is \(P^{-k(a-b_0)}\). This equals
\[
          P^{-ka}\sum_{b=0}^{b_0} w_b,\qquad
             w_0=1,\quad w_b=P^{kb}-P^{k(b-1)}\ (b>0).
\]
Multiplying this positive expansion over the local factors gives the **exact** identity
\[
 \mathbb E_A\Theta_{\Lambda_A}(s)
       =q^{-kn}\sum_{\mathbf b\in\{0,\dots,a\}^{g}}
                    \prod_i w_{b_i}\,
                                \Theta_{L_{\mathbf b}}(s)^\ell,    \tag{6}
\]
where \(L_{\mathbf b}\subset\mathbb Z^n\) is the inverse image of the ideal with local exponent \(b_i\) in slot \(i\). Its index is \(P^{\sum_i b_i}\), hence determinant scale \(q^\gamma\) for \(\gamma=\sum_i b_i/(ag)\). All the coefficients before the theta in (6) sum to one. There is no conditioning on public full rank.

The normalized lattice \(q^{-\gamma}L_{\mathbf b}\) is stable. Indeed, the canonical minimum-slope rational subspace is invariant under the simultaneous signed shift as in §2 of the slope theorem, and in this single-ring lattice the shift is irreducible over \(\mathbb Q\); the invariant nonzero span must be the whole space of determinant one. The same holds for its dual by the orthogonal shift on the dual. Fix \(0<\delta_0<\min(\alpha,\beta)/2\). If \(\gamma\le\alpha-\delta_0\), Poisson on the normalized lattice and [reverse Minkowski](https://annals.math.princeton.edu/2024/199-1/p01) on its dual give
\[
              \Theta_{L_{\mathbf b}}(s)
                  \le q^{(\alpha-\gamma)n}(1+n^{-\omega(1)}).
\]
The dual inverse-width argument is at least \(q^{\delta_0}\ge n^{\delta_0/F}\), larger than the requisite logarithmic scale. The exponentially small tail follows by decreasing the width further from the reverse-Minkowski bound and using that a stable lattice has minimum length at least one. If \(\gamma\ge\alpha+\delta_0\), apply the same tail estimate to the normalized primal lattice and get \(\Theta_{L_{\mathbf b}}(s)\le1+n^{-\omega(1)}\). Finally, throughout the middle use the all-width bound
\[
  \Theta_{L_{\mathbf b}}(s)
       \le [C\log(n+2)\max(1,q^{\alpha-\gamma})]^n .
\]
It follows by monotonicity, Poisson, and applying reverse Minkowski to the normalized primal or dual at the logarithmic inverse-width.

The near-zero-ideal region (large \(\gamma\)) contributes at most \(1+o(1)\) in (6) since the weights sum to one. In the near-full-ideal region the powers of \(s\) cancel \(q^{-kn}\), leaving the factor \(\prod_i P^{-(\ell-k)b_i}\). Its sum over every \(\mathbf b\) is at most \((1-P^{-(\ell-k)})^{-g}\le e^{1/2}\). In the middle, \(w_b\le P^{kb}\) makes the total power of \(q\) in each term at most
\[
                         q^{-n\min((\ell-k)\gamma,k(1-\gamma))}.
\]
The exponent fraction is bounded below by a positive constant. The extra \([C\log(n+2)]^{\ell n}\) and the \((a+1)^g\) possible ideals are negligible against this power since \(\log q\ge F^{-1}\log(2n+1)\) and \(\log(a+1)=O(\log(2+\log q))\). Thus the middle terms total \(o(1)\). This proves the bounded-degree claim.

## 4. All sequences and what remains open

Every sequence of odd primes and powers has subsequences with \(f\) bounded or \(f\to\infty\). Together with the even bound, this proves \(\log\mathbb E_A\Theta_{\Lambda_A}(s)=o(n)\) in the entire stated asymptotic. The dimension of the canonical minimum-slope span is at least \(n\) by the signed-shift symmetry. Poisson therefore gives \(\Theta_{\Lambda_A}(s)\ge (s/\mu_A)^n\) (using \(\mu_A\le s\)). Markov gives (2) and (1). With bounded \(f\), the same argument shows the stronger tail \(\Pr[n\log(s/\mu_A)>x]\le (1+e^{1/2}+o(1))e^{-x}\) for \(x\ge0\).

The all-sublattice condition here is stronger than a shortest-vector statement. In particular it is not obtained by ignoring the deterministic vectors in \(q\mathbb Z^{\ell n}\) or by inferring semistability from one low moment at the wrong scale. The bounded-degree prime-power expansion uses the mechanism of the [growing-prime pointwise theorem](ring-lwe-growing-prime-pointwise-window.md); that earlier theorem already gives (1) when \(k=1\) and \(a=1\) from its bounded-scale theta estimate. We do not assert exact stability, the optimal deficit scale in all regimes, a corresponding theorem for unrestricted varying composite moduli, or any computational security result.
