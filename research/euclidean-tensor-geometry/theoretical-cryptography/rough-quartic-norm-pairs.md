# Exact splitting and roughness in a quartic norm family

This is a restricted result for ordinary positive integers. The polynomial
splitting identity is classical; the point here is exact recognition from
the product alone and the quantitative abundance of inputs that evade an
arbitrarily prescribed power-of-logarithm small-prime cutoff. It neither
assumes nor asserts that the two factors are prime, and is not a general
factorization theorem.

## Theorem

Fix \(C>0\). Let \(A\) tend to infinity through positive integers, set
\[
 B=\lfloor A^{3/4}/8\rfloor,\qquad z=(10\log A)^C,
\]
and let \(a,b\) range over \(A\le a<2A,\ B\le b<2B\). All
\(N=a^4+4b^4\) in this box are distinct. The number with no prime divisor
at most \(z\) is
\[
 (\gamma+o(1))\frac{AB}{(\log z)^2}
\]
for an absolute \(\gamma>0\) given below. Each such integer can be split
nontrivially, deterministically, using only its full binary input in
\(O(L^3)\) elementary bit operations, where \(L=\lfloor\log_2 N\rfloor+1\).
The arithmetic procedure does not need \(A,B,z\) or the roughness
condition. Its two returned factors are both asymptotic to
\(\sqrt N\), and their difference is of order \(N^{7/16}\) throughout
this box.

## Input-only recognition

Throughout the box \(4b^4\le A^3/64<(a+1)^4-a^4\). Therefore
\(a=\lfloor N^{1/4}\rfloor\) and \(b\) is recovered by exact fourth-root
testing of \((N-a^4)/4\). This also proves injectivity. For arbitrary
input this test signals failure unless the remainder is positive,
divisible by four, and its quotient is an exact fourth power. In the
successful case use the classical Sophie Germain identity
\[
 a^4+4b^4=((a-b)^2+b^2)((a+b)^2+b^2).
\]
Check that both factors exceed one. This is automatic in the stated
box for large \(A\). Integer binary search for each root uses \(O(L)\)
exact comparisons and elementary multiplication costs \(O(L^2)\);
there is no large or hidden advice. Because \(b/a=O(A^{-1/4})\) and the
difference is \(4ab\), the size and gap statements follow. Also
\(N\asymp A^4\), so \(z\ge L^C\) for large \(A\).

## Count of rough values

Write \(\rho(\ell)\) for the number of pairs modulo a prime \(\ell\)
on which the quartic vanishes. At \(2\) these are the two pairs with
\(a\) even. For odd \(\ell\equiv3\bmod4\), each quadratic factor can
vanish only at the origin, hence \(\rho(\ell)=1\). If
\(\ell\equiv1\bmod4\), select \(i^2=-1\) in the field. The zero set is
the union of the four distinct lines \(a=(\pm1\pm i)b\). They meet only
at the origin and are distinct: a collision between a slope with
\(+1\) and one with \(-1\) requires either \(2=0\) or \(i=\pm1\).
Thus \(\rho(\ell)=4\ell-3\).

For squarefree \(d\), CRT gives
\(\rho(d)=\prod_{\ell\mid d}\rho(\ell)\). The exact count of pairs in
the box divisible by \(d\) is
\[
 AB\,\rho(d)/d^2
 +O\big(\rho(d)((A+B)/d+1)\big),
\]
by counting each residue pair in the two intervals. Put
\(g_\ell=\rho(\ell)/\ell^2\) and
\(\lambda=\sum_{\ell\le z} g_\ell=O(\log\log z)\), by the classical
prime harmonic bound. Use consecutive Bonferroni truncations at \(k\)
and \(k+1\), where \(k=\lceil K\log\log z\rceil\) and \(K\) is a
sufficiently large fixed absolute constant. All contributing
\(d\le z^{k+1}=A^{o(1)}\), and
\(\rho(d)\le 4^{k+1}d\). Summing the box errors over these at most
\(z^{k+1}\) indices costs \(A^{1+o(1)}\), negligible relative to
\(AB/(\log z)^2\). The finite-product main terms of the two
truncations differ from \(\prod_{\ell\le z}(1-g_\ell)\) by at most
\(\sum_{j>k}\lambda^j/j!=o((\log z)^{-2})\): for sufficiently large
\(K\), \(e\lambda/j\le1/2\) for \(j>k\), and \(2^{-k}\) has the
required decay.

The Mertens product for primes \(1\bmod4\), with constant \(c_{4,1}\),
is \((c_{4,1}+o(1))(\log z)^{-1/2}\).
Consequently the product of the local densities is
asymptotic to \(\gamma(\log z)^{-2}\), with
\[
 \gamma=\tfrac12 c_{4,1}^{\,4}
 \prod_{\ell\equiv1\ (4)}
  \frac{1-4/\ell+3/\ell^2}{(1-1/\ell)^4}
 \prod_{\ell\equiv3\ (4)}(1-1/\ell^2)>0.
\]
The two correcting products converge absolutely to positive values.
This proves the count, using injectivity from the exact recovery step.

## Attribution and scope

- The displayed quartic factorization is the classical Sophie Germain
  identity. Only the product-only box recognition and rough-value count
  are at issue here; no priority claim for either classical tool.
- The arithmetic-progression Mertens input is the fixed-modulus case
  of [K. S. Williams, *Mertens' Theorem for Arithmetic Progressions*,
  Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf).
  The sieve here only uses short inclusion–exclusion and CRT, and does
  not assert a prime-pair asymptotic for the two quadratic factors.
