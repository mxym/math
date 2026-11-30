# Local square tests isolate a balanced divisor sum for almost every input

This is an unconditional density statement and a polynomial-size local
description, not a polynomial-time integer factorization algorithm. It
does not find the surviving integer or certify that a given input is
nonexceptional.

## Theorem

Let \(X=2^j\), \(L=j+1\), and \(B=L^{32}\). For every prime \(\ell\le B\)
take \(a_\ell\) to be the least positive integer with \(\ell^{a_\ell}\ge B\),
and put \(Q_\ell=\ell^{2a_\ell}\). Except for \(O(X/L^8)\) integers
\(N\in[X,2X)\), simultaneously for every integer
\(\lceil2\sqrt N\rceil\le s\le\lfloor3\sqrt N\rfloor\) one has
\[
 s^2-4N\text{ is an integer square}
 \quad\Longleftrightarrow\quad
 s^2-4N\text{ is a square modulo each }Q_\ell.
\]
Zero is included among the squares. The local conditions can be represented
by separate, explicitly listed residue sets constructed from \(N\) in
deterministic time polynomial in its bit length. No bound of this kind is
claimed for finding an integer in the intersection with the window.

In particular, among \(N=pq\in[X,2X)\) with distinct odd primes \(p,q\) and
\(p+q\le3\sqrt N\), the local conditions have exactly the one survivor
\(p+q\) in the window outside a relative \(O(L^{-6})\) exceptional fraction.

## Proof

### Exceptional squarefree kernels

We first count positive nonsquares \(D\le 10X\) which are squares modulo
each \(Q_\ell\). Write the unique squarefree decomposition \(D=dt^2\),
where \(d>1\) is squarefree and \(t\ge1\). This decomposition is used only
in the proof and is not input to the construction.

If some \(\ell\mid d\) satisfies \(\ell\le B\), then
\(v_\ell(D)=1+2v_\ell(t)\) is odd. An odd valuation strictly below
\(2a_\ell\) is impossible for a square modulo \(\ell^{2a_\ell}\): two
congruent numbers have the same valuation if either has valuation
strictly less than the exponent of the modulus. Thus
\(v_\ell(t)\ge a_\ell\). For each \(1<d\le B\), choose any one prime
divisor \(\ell\) of \(d\). The number of possible \(t\) is bounded by
\(\sqrt{10X/d}/B\), since \(t\) is divisible by \(\ell^{a_\ell}\ge B\).
Summing over these \(d\) gives \(O(\sqrt X B^{-1/2})\), even without
restricting the sum to squarefree \(d\).

For \(B\le Y\le20X\), let \(E_Y\) be the set of squarefree \(d\) with
\(B<d\le Y\) for which at least one \(D=dt^2\le10X\) passes all the tests.
We show
\[
 |E_Y|\ll Y^{1/4}, \tag{1}
\]
uniformly in \(Y\), for sufficiently large \(X\). Define
\[
 k=\left\lceil\frac{\log Y}{\log B}\right\rceil,\quad
 R=Y^{1/k},\quad
 \mathcal P=\{\ell\text{ prime}: R/2<\ell\le R\}.
\]
Then \(\sqrt B\le R\le B\) and \(k\le2\log Y/\log B\).
All primes in \(\mathcal P\) are odd for sufficiently large \(X\).
Write \(P=|\mathcal P|\), and let \(\mathcal M\) be the products of \(k\)
distinct primes from \(\mathcal P\). These are distinct odd squarefree
integers at most \(Y\). The prime number theorem gives \(P\ge cR/\log R\)
with an absolute \(c>0\), uniformly for \(R\) in this range. In particular
\(P\gg L^{16}/\log L\) and \(k=O(L)\). Using
\(\binom{P}{k}\ge(P/k)^k\) and \(k\log R=\log Y\) gives
\[
 \log|\mathcal M|
 \ \ge\ \log Y-k\log((\log Y)/c)
 \ \ge\ \tfrac45\log Y
\]
for all sufficiently large \(X\), since
\(\log B=32\log L\) and \(\log\log Y\le\log L+O(1)\).

For each \(d\in E_Y\) fix one passing \(D=dt^2\) just for the proof.
If \(\ell\in\mathcal P\) does not divide \(D\), reduction from \(Q_\ell\)
shows that \((d/\ell)=(D/\ell)=1\). The number of primes in \(\mathcal P\)
dividing \(D\) is at most \(\log_2(10X)=O(L)\). A uniformly chosen
size-\(k\) subset of \(\mathcal P\) meets this bad-prime set with
probability at most \(k\,O(L)/P=o(1)\), uniformly in the chosen \(D\).
On its complement \((d/m)=1\), and always \((d/m)\ge-1\).
Consequently
\[
 \sum_{m\in\mathcal M}(d/m)\ge |\mathcal M|/2. \tag{2}
\]
This argument explicitly permits primes dividing either \(d\) or \(t\).

Split \(E_Y\) into its odd and even parts. For either one, denoted \(F\),
sum (2) over \(d\in F\) and apply Cauchy--Schwarz:
\[
 \frac{|\mathcal M||F|^2}{4}
 \le \sum_{m\in\mathcal M}\left|\sum_{d\in F}(d/m)\right|^2 .
\]
For the odd part use the indicator coefficients of \(F\) in
Heath-Brown's quadratic large sieve for odd squarefree \(m,n\). For the
even part write \(d=2u\) with \(u\) odd and squarefree; the common factor
\((2/m)\) has absolute value one, so use the indicator coefficients of
these \(u\). Both cases give an upper bound
\(O_\epsilon(Y^{1+2\epsilon}|F|)\), on enlarging the outer sum to all odd
squarefree \(m\le Y\). With \(\epsilon=1/40\) and
\(|\mathcal M|\ge Y^{4/5}\) this proves (1), including the empty case.

For \(d>B\), sum over bands \(H<d\le 2H\), with \(H=2^r B\), \(r\ge0\)
and \(H<10X\). At most \(O(H^{1/4})\) kernels occur in a band by (1),
each with at most \(\sqrt{10X/H}\) multipliers. The sum of these upper
bounds is \(O(\sqrt X B^{-1/4})\). Including the small kernels, this bounds
the number of all passing positive nonsquare \(D\le10X\).

### Transfer to the window

In the stated window \(0\le s^2-4N\le5N<10X\). For any of the passing
nonsquare values \(D\), there are \(O(\sqrt X)\) possible \(s\), and each
\(s\) determines at most one \(N=(s^2-D)/4\). Thus the number of \(N\)
with any false survivor is \(O(X B^{-1/4})=O(X/L^8)\). Genuine squares
always pass, and \(D=0\) never creates an exception.

If \(N=pq\) is a product of distinct odd primes, any integral square
\(s^2-4N=t^2\) in the window gives integers \((s-t)/2,(s+t)/2>0\) with
product \(N\); their integrality follows from \(s^2\equiv t^2\pmod4\).
The sum \(1+N\) of the trivial factor pair is outside the window for
sufficiently large \(N\), leaving only \(p+q\). There are
\(\gg X/L^2\) such balanced semiprimes in the block: take \(p,q\) in two
disjoint intervals \([\sqrt X,1.1\sqrt X]\) and
\([1.2\sqrt X,1.3\sqrt X]\) and use the prime number theorem; products are
distinct and meet the balance bound. Dividing the absolute exception
count by this lower bound gives the claimed relative bound.

### Representation and limits

The bit length \(L\) is read directly from \(N\). The prime range has
numeric size \(B=L^{32}\), so a simple deterministic sieve is already
bit-polynomial. Each power is obtained by integer multiplication and
comparison, with \(B^2\le Q_\ell\le B^4\). The set of allowed \(s\bmod
Q_\ell\) for a single prime can be explicitly listed by marking the
square residues and testing \(r^2-4N\bmod Q_\ell\) for each residue \(r\).
Thus there are at most \(B^5\) separately listed residue entries, of
\(O(\log L)\) bits each, with polynomial construction time even using
elementary arithmetic. These are local rows, not their Cartesian product.
The exponent here is only for a simple asymptotic proof; no efficiency
claim in practical operation is intended. Testing one proposed \(s\) was
already elementary by an integer square root. The theorem instead gives
an exact local description on almost every input and does not show how to
select a member of the intersection in polynomial time.

## Prior work and scope

- The quadratic large sieve is Theorem 1 of D. R. Heath-Brown, *A mean
  value estimate for real character sums*, Acta Arith. 72 (1995),
  235–275, [DOI](https://doi.org/10.4064/aa-72-3-235-275).
- The use of many smooth characters to bound exceptional quadratic
  character behaviour is classical. See S. Baier, *A remark on the least
  \(n\) with \(\chi(n)\ne1\)*,
  [DOI](https://doi.org/10.1007/s00013-005-1382-2), and Y.-K. Lau and J. Wu,
  *On the least quadratic non-residue*, introduction and Theorem 2
  of the [preprint](https://hkumath.hku.hk/~imr/IMRPreprintSeries/2007/IMR2007-4.pdf).
  The proof above needs to allow zeros from the variable square
  multiplier, and then to count all discriminants, not just their
  squarefree kernels.
- C. Pomerance and I. E. Shparlinski,
  [*On Pseudosquares and Pseudopowers*](https://arxiv.org/abs/0712.1081v2),
  Definition and Theorem 1, study coprime pseudosquares in a different
  interval-size regime.
- M. Hittmeir, [*Integer factorization as subset-sum problem*](https://arxiv.org/abs/2205.10074v2),
  §5, (5.1)–(5.2), is the prior local sieve and multiple-choice sum
  reformulation with heuristic isolation in the stated setup. The
  theorem above is an almost-all isolation result for a different
  panel using bounded prime powers. It does not prove the per-prime
  survivor estimate (5.1), isolation for every input, or an efficient
  solver for the resulting compact constraints. No claim about a
  practical system is made.
