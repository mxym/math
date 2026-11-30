# Average invisibility of monomial spectral probes with rational index templates

This is an obstruction to **selecting an informative coefficient** from one structured spectral family. It assumes hypothetically that the coefficient evaluation is free. It is not a lower bound on general integer factoring or on all bit algorithms that choose spectral indices.

Let \(Y=2^m\) and choose primes \(p,q\) independently and uniformly from the disjoint intervals \([Y,6Y/5]\) and \([5Y/4,3Y/2]\). Put \(N=pq\), so every input has \(L=2m+1\) bits. For positive integer \(d\), use the diagonal family
\[
 \Phi_{N,d}(y)=\prod_{x=0}^{N-1}(y-x^d).
\]
The exponent \(d\) may itself be selected from \(N\). A readout is a nonleading coefficient \([y^j]\Phi_{N,d}\) with \(0\le j<N\), reduced modulo \(N\).

**Theorem.** For each \(L\), prescribe a family of at most \(2^{o(L)}\) rational templates
\[
          d=D(N)/E(N),\qquad j=P(N)/Q(N),
\]
where the polynomials are in \(\mathbb Z[X]\), their degrees are uniformly \(o(\log L)\), and the logarithms of their coefficient \(\ell_1\) norms are uniformly \(o(L\log L)\). A template can be chosen using arbitrary knowledge of \(N\) or previous readouts; it is used only when the denominators are nonzero and the stated integer constraints hold. With probability \(1-2^{-L/2+o(L)}\), **every** eligible template returns zero modulo \(N\).

The restriction is on the family of possible descriptions fixed for the bit length, not on the number of branches or the strategy that picks among them. An unrestricted bit procedure need not fit any such family.

## Proof

By the [monomial local formula](./monomial-weyl-sparse-middle-coefficients.md), modulo \(p\) the polynomial has support at degrees differing from its leading degree by multiples of \((p-1)/\gcd(p-1,d)\). In particular a nonzero \(p\)-component of a readout forces \(p-1\mid d(N-j)\). Clearing the actual integer denominators implies
\[
 p-1\mid U(N),\qquad U(X)=D(X)\bigl(XQ(X)-P(X)\bigr).
\]
Since \(N=pq\equiv q\bmod p-1\), this implies \(p-1\mid U(q)\). The argument imposes no invertibility condition on either denominator. Ignore identically ineligible templates: \(D\) or a denominator identically zero, or \(P=XQ\) (which always requests the leading coefficient). For all remaining templates \(U\) is nonzero. It has degree \(o(\log L)\) and satisfies \(\log_2(2+|U(q)|)=o(L\log L)\) uniformly in the prime interval.

For fixed \(q\) with \(U(q)\ne0\), there are at most \(\tau(|U(q)|)\) possible primes \(p\), since subtracting one is injective. This is \(2^{o(L)}\). Here one may use the elementary uniform estimate \(\log\tau(a)=O(\log a/\log\log a)\): split the prime divisors at \(\sqrt{\log a}\), bound each exponent below the split by \(O(\log a)\), and bound the total multiplicity above it by \(O(\log a/\log\log a)\). When \(\log a=o(L\log L)\), distinguish \(\log a\le L/\log L\), where the trivial bound suffices, from the remaining range with \(\log\log a\gg\log L\). The number of \(q\) with \(U(q)=0\) is at most the degree of \(U\). The prime number theorem gives \(\Theta(2^{L/2}/L)\) primes in each interval. Conditioning on \(q\) therefore gives probability \(2^{-L/2+o(L)}\) for any nonzero \(p\)-component under this template, and conditioning on \(p\) bounds the other component symmetrically. Union over the template family preserves this exponent. The prime sets are disjoint, so vanishing modulo both is vanishing modulo \(N\).

## Corollary: a limited coefficient oracle does not rescue short capped-register paths

Use the [capped floor-arithmetic register model](./capped-floor-arithmetic-registers.md) with fixed word-length multiplier \(B\), small initial constants, and the same allowed gcd and inverse gates. Add an oracle that takes two **existing** integer registers \(d,j\) and returns the canonical residue of the corresponding nonleading coefficient of \(\Phi_{N,d}\). It is queried only for integer \(d>0,0\le j<N\). Allow arbitrary free oracle queries but charge the original arithmetic gates as before.

For \(t\le c\log_2 L\), with any fixed \(c<1/\log_2(32B)\), the charged-gate normal form in the cited note bounds the degrees by \(B\) and the coefficient and denominator heights by \(h_t=o(L)\). Enumerating all such polynomial numerators and scalar denominators gives \(2^{O_B(h_t)}=2^{o(L)}\) templates; no symbolic computation of the actual path is needed. Until the first nonzero oracle response, previous responses just inject the small constant zero, so the original normal form still applies. The theorem therefore rules out even that first response for a \(1-2^{-L/2+o(L)}\) fraction of the balanced semiprimes. On those inputs, the oracle adds no information to any path in this small gate budget. For balanced inputs the separate capped-register divisor obstruction also continues to hold on the zero-response paths.

This does not address the scalar spectrum at a chosen center, arbitrary operators, or index selectors formed by more general bit operations. In particular, the support test is a divisibility condition involving \(p-1\); it is not the same as the earlier obstruction to manufacturing a register divisible by \(p\).

**Finite check.** Direct interval products were expanded at 2,500 signed/rational linear-template instances in toy prime intervals. All 332 nonzero local coefficients satisfied the divisibility at \(q\), including instances where the evaluated selector polynomial itself was zero. The theorem is independent of this check.
