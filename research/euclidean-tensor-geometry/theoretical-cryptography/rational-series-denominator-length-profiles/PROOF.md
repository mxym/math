# A length-profile theorem for least denominators of rational series

## 1. Statement

For a finite alphabet \(\Sigma\), let \(f(w)=uM_wv\) be an explicitly
given rational matrix series, with \(M_w=M_{w_1}\cdots M_{w_n}\) for
\(w=w_1\cdots w_n\) and \(M_\varnothing=I\). All data are binary and the
matrices need not commute. Let \(\operatorname{den}\) be the positive
reduced denominator, with \(\operatorname{den}(0)=1\). Define
\[
 D_n=\operatorname{lcm}\{\operatorname{den} f(w):|w|\le n\}.
 \tag{1}
\]
This is a least common denominator for a collection, not the largest
denominator of a single word.

**Theorem.** There is a deterministic polynomial-bit preprocessing of
the representation, with no integer factorization, with the following
outputs and consequences.

1. In a rational minimal representation, let \(\beta>0\) clear the
   denominators of all matrices and both boundary vectors. Fix such a
   \(\beta\) of polynomial bit size, for example their least common
   denominator. The algorithm partitions its full prime-power parts
   into pairwise coprime positive integers \(B_\tau>1\) with product
   \(\beta\), labelled by rational numbers \(0\le\tau\le1\). For each
   \(p\mid B_\tau\),
   \[
        v_p(D_n)=\tau v_p(\beta)n+O_{f,p,\beta}(1).
        \tag{2}
   \]
   No factoring of any \(B_\tau\) is required. No other primes divide
   any \(D_n\).

2. The preprocessing provides compact exact queries: given \(n\ge0\)
   in **binary**, deterministic time polynomial in the input size and
   the bit length of \(n\) suffices to return the exact value of \(D_n\)
   as a power product divided by an explicitly given, polynomial-bit
   integer. More explicitly, for each nonempty class
   \(\tau=a/b\) there are positive integers \(E_\tau^{(B)}\) and \(K_\tau\)
   and an efficiently evaluable positive integer
   \(G_\tau(n)\mid B_\tau^{K_\tau}\). The former integer has only
   \(B_\tau\)-supported prime factors. The \(B_\tau\)-part of \(D_n\) is
   exactly
   \[
    \frac{E_\tau^{(B)} B_\tau^{a\lfloor n/b\rfloor}}
    {\gcd\bigl(E_\tau^{(B)} B_\tau^{a\lfloor n/b\rfloor},G_\tau(n)\bigr)} .
    \tag{3}
   \]
   The large power need not be expanded even to compute the gcd.

3. Each \(G_\tau(n)\) is effectively ultimately periodic. Consequently
   there are effective integers \(N,H,J\), \(H\ge1,\ J\ge1\), such that
   \(D_{n+H}=J D_n\) for all \(n\ge N\). One may represent \(J\) by
   the powers of the \(B_\tau\). There is no polynomial upper bound
   claimed on the numerical period or on the construction of a
   fully expanded period table. The compact query method does not
   find or enumerate that table.

A zero series has \(D_n=1\) and can be discarded before defining a
minimal positive dimension. If \(\beta=1\), the output is simply
\(D_n=1\). A larger denominator multiple of polynomial bit length is
allowed if supplied after minimization; the groups describe rates
relative to that choice of \(\beta\).

## 2. Observation, padding, and local operator growth

Use a minimal rational Hankel representation of dimension \(d>0\).
It is computed by rational linear algebra: close the span of the actual
columns \(M_t v\) and the actual rows \(uM_s\), using the letters, and
restrict and then quotient by the unobservable space. By retaining
only independent actual word vectors at each closure step, both word
bases can be taken at lengths at most the original dimension minus
one, and in the minimized model at most \(d-1\). Products of this
length, rational elimination and change of basis have polynomial bit
size. In the minimized model let \(P,Q\) be invertible matrices
whose rows and columns respectively are the actual word rows and
columns, with indexed words \(s_i,t_j\). Put
\[
 c=\max_{i,j}(|s_i|+|t_j|),\qquad
 C_*=\operatorname{lcm\,den}(P^{-1})\,
       \operatorname{lcm\,den}(Q^{-1}).
\]
The displayed lcms are over entries. The \(ij\)-entry of \(PM_wQ\)
is \(f(s_i w t_j)\), so at every prime \(p\), in the usual entrywise
maximum norm,
\[
 \|M_w\|_p\le p^{v_p(C_*)}\max_{i,j}|f(s_i w t_j)|_p.
 \tag{4}
\]
Products, sums and vector pairings use the ultrametric inequality, not
the archimedean bound by a dimension factor.

Adjoin a fresh padding letter, whose matrix is \(I\), and call the
extension \(f^+\). Deleting padding leaves both the true word and
its \(f\)-value. Hence the collection of values of \(f^+\) on words
of length exactly \(n\) is precisely that of \(f\) on lengths at
most \(n\). This holds also for \(n=0\). Denote by \(\rho_p\) the
joint spectral radius of the padded finite matrix set over the
completed algebraic closure of \(\mathbb Q_p\).
It satisfies \(1\le\rho_p\le p^{v_p(\beta)}\).
Let \(r_p=\log_p\rho_p\), with this notation defining the theoretical
rate, not prescribing numerical computations with logarithms.

Breuillard's non-Archimedean finiteness and extremal-norm theorem
(arXiv:2103.09089v2, Theorem 7) gives two separate facts: \(\rho_p\)
is the largest \(k\)-th root of an ordinary spectral radius of a
product for some \(1\le k\le\ell(d)\le d^2\); and there is an
ultrametric norm in which every letter has operator norm at most
\(\rho_p\). The latter fact also applies at equality, without an
epsilon in the growth rate. Equivalence of norms in finite
dimension gives a constant upper bound times \(\rho_p^n\) for the
matrix products in the fixed entry norm and hence for all \(f^+\)
of length \(n\).

For the lower bound let \(m=n-c\ge0\). Submultiplicativity and the
definition of the radius imply
\(\max_{|w|=m}\|M_w\|_p\ge\rho_p^m\) (for \(m=0\) use \(I\)).
By (4), some \(f(s_i w t_j)\), of unpadded length at most \(n\)
after deleting the padding of \(w\), has absolute value at least
\(p^{-v_p(C_*)}\rho_p^{n-c}\). Pad this witness to length \(n\).
In particular, if
\[
 m_p(n)=\min_{|w|=n} v_p(f^+(w)),\qquad v_p(0)=+\infty,
\]
then
\[
        m_p(n)\le v_p(C_*)-r_p(n-c)\qquad(n\ge c).
        \tag{5}
\]
It is important that this statement uses all lengths up to \(n\)
and is valid in the presence of sporadic zero observations.

Finally, for a nonzero eigenvalue \(\lambda\) of a \(d\)-by-\(d\)
rational product, \(v_p(\lambda)\) is rational with reduced
denominator at most \(d\). In its rational characteristic
polynomial at \(\lambda\), the terms of smallest valuation must
include two distinct powers; equating their valuations proves the
claim, with no computation of the roots. Thus \(r_p\) has denominator
at most \(d^3\). For \(p\mid\beta\) the normalized rate
\(\tau_p=r_p/v_p(\beta)\) is a rational in \([0,1]\) with denominator
at most \(d^3 L\), where \(L\) is the bit length of \(\beta\).
Equation (2) follows already from the upper and lower observations;
the challenge is to obtain the rates and the exact residuals without
separating the individual primes or enumerating matrix words.

## 3. The factorization-free rate partition

We use the effective local integrality lemma in §7, the same
localization method as in the companion [fixed note](https://github.com/mxym/math/blob/44d1f959afca62397cc417490ab924817ddfbaf9/research/euclidean-tensor-geometry/theoretical-cryptography/rational-series-local-denominators/PROOF.md).
For a rational matrix series \(g\), the lemma returns the support
of its unbounded denominator primes in one unfactored integer
\(B^{\mathrm{bad}}\). It also returns \(E>0\) and a rational
representation of \(E g\) all of whose entries belong to
\(\mathbb Z[1/B^{\mathrm{bad}}]\). Both operations are polynomial
bit; we do not need the companion's extraction of scalar periodic
certificates.

For a candidate \(\gamma=a/b\) in lowest terms, define
\[
    g_\gamma(w)=\beta^{a\lfloor |w|/b\rfloor} f^+(w).
    \tag{6}
\]
There is a rational representation of dimension \(db\): begin
in clock state zero, let each letter (including padding) move
the row state from \(i\) to \(i+1\bmod b\) multiplying by its
usual \(M_{\rm letter}\), with additional factor \(\beta^a\) only
on the transition \(b-1\to0\). Read out with the same \(v\) in
all clock blocks. This works also for \(a=0,b=1\). The bit
length of the extra multiplier is at most \(aL+1\). For any prime
dividing \(\beta\), the upper observation in §2 makes \(g_\gamma\)
bounded at \(p\) when \(\tau_p\le\gamma\), including equality:
the fractional part in the clock scaling only costs a bounded
factor. Conversely, the padded, all-\(n\) lower observation in
(5) makes \(g_\gamma\) unbounded at \(p\) whenever
\(\tau_p>\gamma\). Thus the lemma classifies the **strict**
threshold \(\tau_p>\gamma\) simultaneously at all \(p\mid\beta\).
This is not a test on each letter's eigenvalues alone.

Enumerate and sort all reduced fractions in \([0,1]\) with
denominator at most \(d^3 L\), a polynomial-size list. Run
the lemma on (6) for each candidate. For a prime support given
by \(B^{\mathrm{bad}}\), obtain the full supported part of
\(\beta\) using repeated gcd and division of the residual by
\(\gcd(\text{residual},B^{\mathrm{bad}})\) until the gcd is
one. The residual's complement in \(\beta\) retains its full
original prime powers. Taking the successive differences of the
nested strict-threshold supports (and complementing the support
for threshold zero) partitions \(\beta\) into the claimed
\(B_\tau\), including a possible zero-rate class. Quotients of
these nested positive divisors serve as the differences; this
uses neither a square-free radical nor prime-by-prime
classification. All expanded clock sizes, matrix entries and
numbers of calls are polynomial in the original binary data.

## 4. Exact bounded residual information

Fix a class \(B=B_\tau>1\) with \(\tau=a/b\). Use the clock in (6)
but with \(B^a\) in place of \(\beta^a\). Denote its series by \(g\).
It is bounded at every \(p\mid B\) since
\(v_p(B)=v_p(\beta)\) on this class and the clock rate there is
exactly \(r_p/v_p(B)\). Apply the local integrality lemma again,
obtaining a representation
\[
 F(w)=E g(w)=U A_w V
 \quad\text{over}\quad R=\mathbb Z[1/B^{\mathrm{bad}}],
\]
where \(E>0\) and \(B^{\mathrm{bad}}\) is coprime to \(B\).
Different classes can have different representations. Let
\(E^{(B)}\) be the \(B\)-supported part of \(E\), obtained by
the gcd procedure above. Choose the positive integer
\[
 K=1+\operatorname{bitlen}(E)+\operatorname{bitlen}(C_*)
       +c\,\operatorname{bitlen}(\beta)
 \quad\text{and set}\quad M=B^K .
 \tag{7}
\]
The dimension \(D\) of this representation and the bit length
of \(M\) are polynomial in the input.

For \(p\mid B\), put
\(h_p(n)=\min_{|w|=n}v_p(F(w))\).
As every \(F(w)\) belongs to \(R\), \(h_p(n)\ge0\), possibly
\(+\infty\) for small \(n\). If \(n\ge c\), (5) gives
\[
 \begin{split}
 h_p(n)
 &\le v_p(E)+a v_p(B)\lfloor n/b\rfloor
      +v_p(C_*)-r_p(n-c)\\
 &\le v_p(E)+v_p(C_*)+cr_p
  < K\le v_p(M).
 \end{split}
 \tag{8}
\]
Thus reduction modulo \(M\) retains the exact minimum for every
large \(n\). If \(n<c\), the truncated minimum is still enough:
\(v_p(E)+a v_p(B)\lfloor n/b\rfloor<K\), so the required denominator
exponent after clipping at zero does not distinguish any minimum
at or above \(v_p(M)\). This includes an all-zero level of \(f^+\).
In particular (3) will hold without an exceptional initial
interval.

Reduction \(R\to\mathbb Z/M\mathbb Z\) is canonical; denominators
are units modulo \(M\). Let \(G(n)\) be the positive gcd of \(M\)
and the residue lifts of every \(F(w)\) for \(|w|=n\). Its
\(p\)-valuation is \(\min(v_p(M),h_p(n))\), since passing to
residues preserves divisibility by all \(p^j\) dividing \(M\).
For the original unscaled \(f^+\), the required denominator
exponent is
\[
 \max\{0,\,v_p(E)+a v_p(B)\lfloor n/b\rfloor-h_p(n)\}.
 \tag{9}
\]
Equations (7)–(8) justify replacing \(h_p(n)\) here by
\(v_p(G(n))\), including when no word gives a nonzero value on
the queried level. Taking all \(p\mid B\) gives (3). The gcd
there is computed by reducing the large power modulo \(G(n)\)
using binary modular exponentiation. The final powers and
any division factors are stored, not expanded. For instance
\(D_n=2^n\) is possible, so a binary-length polynomial algorithm
could not always return the expanded integer.

## 5. Binary length queries and eventual exact multiplicative period

Let \(T=\mathbb Z/M\mathbb Z\). Reduce \(U,A_s,V\) into \(T\).
Use the \(T\)-submodule of \(D\)-by-\(D\) matrices
\[
 \mathcal A_j=\operatorname{span}_T\{A_w:|w|=j\}.
\]
Then \(\mathcal A_0=T I\), the length-one module is explicitly
generated by the letter matrices, and
\[
 \mathcal A_{i+j}
   =\operatorname{span}_T\{XY:X\in\mathcal A_i,\ Y\in\mathcal A_j\}.
 \tag{10}
\]
Indeed concatenation gives one inclusion and bilinearity the
other. The underlying multiplication is in the indicated order;
no commutativity of the alphabet matrices is required. Further,
if two sets of module generators are given, it suffices to
multiply every pair of generators, not the large modules
themselves.

Matrices can be flattened into \(T^{D^2}\). To shorten a generating
list for a submodule of \(T^t\), lift the vectors to integers, add
\(M\mathbf Z^t\), compute an integer Hermite normal form of that
lattice, then reduce the basis modulo \(M\). This yields at most
\(t\) generators with representatives in \([0,M-1]\). All steps
are polynomial bit, by integer Hermite normal form bounds; one
does not perform elimination over \(T\) by dividing by a possible
nonunit. Binary repeated product-span computation for (10)
therefore gives \(\mathcal A_n\) in time polynomial in \(D,\log M\),
the number of letters and the bit length of \(n\). The linear
form \(X\mapsto UXV\) applied to its generators generates the ideal
of all length-\(n\) residues in \(T\). The gcd of \(M\) and their
integer representatives is exactly \(G(n)\). This proves the
binary-length query claim.

There is also a finite monoid-of-states argument for eventual
periodicity. The deterministic operation
\(\mathcal A_j\mapsto\mathcal A_{j+1}\) from (10) acts on finitely
many submodules, so the output \(G(n)\) is effectively ultimately
periodic. For example, equality of states can be tested by a
canonical Hermite normal form of their full integer inverse images
in \(\mathbb Z^{D^2}\). Enumerating until recurrence is a terminating
method to obtain a period, but the compact query does not do so.

Take a positive common multiple \(H\) of the resulting periods
and all clock denominators \(b\). If \(a>0\), then eventually
\(E^{(B)}B^{a\lfloor n/b\rfloor}\) is divisible by \(M\); in
particular its gcd with \(G(n)\) is \(G(n)\). If \(a=0\), the
numerator outside the gcd is constant and the gcd depends only
on the periodic \(G(n)\). Thus the ratio of the \(B\)-parts
over a shift by \(H\) is \(B^{aH/b}\) eventually (and is \(1\)
in a zero-rate class). Take the product, giving the integer
\(J=\prod_\tau B_\tau^{a_\tau H/b_\tau}\). All cutoffs and integer
constants can be obtained effectively by the state iteration and
simple growth bounds, with no claim that this is polynomial
when the full periods are requested.

## 6. Three distinctions and sharp fixtures

* **Noncommuting words matter.** Use
  \(A=\begin{pmatrix}0&1/2\\0&0\end{pmatrix}\),
  \(B=\begin{pmatrix}0&0\\1&0\end{pmatrix}\),
  \(u=(1,0)\), \(v=u^T\). Both single letters are nilpotent.
  The nonzero nonempty observations in this reading are precisely
  \((AB)^k\mapsto 2^{-k}\). Here \(D_n=2^{\lfloor n/2\rfloor}\),
  even though no individual letter has a nonzero eigenvalue.

* **An actual correction period can be long.** For an odd prime \(p\)
  and a positive integer \(g\) with multiplicative order \(t>1\)
  modulo \(p\), take the one-letter series
  \[
        f(a^j)=(g^j-1)/p^j .
  \]
  It has a two-dimensional diagonal realization. For \(n\ge1\),
  if \(t\nmid n\), the length-\(n\) denominator is exactly \(p^n\)
  and no shorter word exceeds it. If \(t\mid n\), that denominator
  divides \(p^{n-1}\), and \(t\nmid n-1\); the length-\((n-1)\)
  denominator is \(p^{n-1}\). Hence \(D_n=p^{n-\mathbf1_{t\mid n}}\)
  for every \(n\ge1\). Its least eventual multiplicative period
  is \(t\): if the difference of the indicators under a shift
  were eventually constant, summing over one period makes the
  constant zero, whence the shift is a multiple of \(t\).
  Taking a primitive residue representative \(1<g<p\) makes
  \(t=p-1\), exponential in the bit length of the input along
  arbitrarily large odd primes. The example does not ask the
  algorithm to find such a representative. It separates exact
  compact queries from explicitly expanded periods.

* **No synchronization across primes.** On two letters take
  \(f(w)=2^{-|w|_a}+3^{-|w|_b}\), realized by diagonal
  matrices. For nonnegative counts \(i,j\), the denominator is
  exactly \(2^i3^j\): any asserted nontrivial prime factor in
  this product is coprime to the corresponding numerator
  \(3^j+2^i\). Thus \(D_n=6^n\), yet the largest single
  denominator is \(3^n\). With a clearing integer \(\beta=18\)
  the same absolute rates \(r_2=r_3=1\) lie in normalized
  groups \(B_1=2\), \(B_{1/2}=9\). The distinct groups are
  allowed to use unrelated maximizing words, and no claim is
  made about their simultaneous occurrence on one input.

## 7. Local integrality lemma used above

For completeness this is the needed polynomial-bit version of
the companion's localized matrix-series argument, without its
longer scalar witness construction. Given a rational series \(g\),
minimize it as in §2; a zero series gives a trivial output. We
construct \(b_{\rm bad}\) whose prime support is exactly the
set of \(p\) where the scalar readout is unbounded, and a good
multiplier \(E\) with a representation of \(Eg\) over
\(\mathbb Z[1/b_{\rm bad}]\). We include the argument so the use
of the prior localized construction and its bit bounds are clear.

**Trace state.** Let \(\mathcal C\) be the unital rational algebra
spanned by the word matrices. Closing the word span gives at
most \(d^2\) basis words of lengths less than \(d^2\).
The kernel of \(\operatorname{tr}(XY)\) on \(\mathcal C\) is its
Jacobson radical \(J_0\). For this standard fact, extend scalars
to \(\mathbb C\) and use a composition series of the faithful
defining representation. Its associated semisimple module
kills a nilpotent ideal (the elements lowering the filtration);
the kernel is exactly the radical since the radical acts
trivially on simple modules and every nilpotent ideal lies in
it. Each simple algebra component on the quotient then acts
on this semisimple module, with positive integral multiplicity
of its defining simple representation. The induced form is
a direct sum of nonzero such multiples of ordinary matrix
trace pairings, so is nondegenerate modulo the radical.
Kernel and multiplication equations descend to the original
rational algebra. Equivalently all subsequent calculations can
be done with the rational trace Gram matrix, without finding
a splitting field. Choose actual word representatives
\(C_1,\dots,C_r\) forming a basis modulo \(J_0\), with \(C_1=I\).
One can include \(I\) since \(\operatorname{tr}(I^2)=d\ne0\)
and thus \(I\notin J_0\). Use
\(t(X)=(\operatorname{tr}(C_jX))_j\) as quotient coordinates.
Right multiplication by letters induces explicit rational
linear maps; all matrices here have polynomial bit size by
elimination on short word bases.

**Localized trace test.** For an unfactored positive integer \(b_0\)
put \(R_0=\mathbb Z[1/b_0]\). Testing a rational's membership
uses repeated gcd stripping of its reduced denominator. If any
initial entry of the independent true seed columns \(t(C_i)\)
is not in \(R_0\), we have a true bad trace. Otherwise normalize
each seed by a positive \(R_0\)-unit into an integer vector. Take
their full-rank integer lattice. From an integer HNF basis at
each round, apply each letter map to each basis vector. If some
coordinate is not in \(R_0\), a true non-\(R_0\) trace word can
be extracted: the failing functional factors through earlier
basis vectors and normalized images; a linear combination with
all terms in \(R_0\) cannot fail. Choose a failing term, discard
unit factors, compose with the corresponding letter map if
there is one, and descend a layer until reaching an actual
seed. Keep the initial coordinate functional's word prefix
and the reversed right-extension order. All saved HNF
multipliers and functional compositions have polynomial bit
size for polynomially many layers. Otherwise normalize all
candidate columns by \(R_0\)-units to integer columns and
adjoin them, without rescaling the old lattice. A strict
increase reduces the index in \(\mathbf Z^r\) by at least
two; the logarithm of the initial index is polynomial from
the seed height bound. Throughout, canonical HNF entries have
bounded bit size from that index, and the lattice stays full
rank. At a halt without failure the localized span is stable
and contains \(t(I)\), so all actual word traces are in \(R_0\)
(the first coordinate is the trace). If all actual traces
are in \(R_0\), none of the intermediate tests can fail by
linearity and the fact each coordinate of a true word is also
a trace of a word. Thus both answers are certified by the process.

**Bad support and ordinary denominator cap.** Start with \(b_0=1\).
Whenever a failed trace not in \(R_0\) is extracted, add the
outside-\(b_0\) part of its denominator to \(b_0\) by multiplication.
Each newly added prime is truly bad: if \(|\operatorname{tr}W|_p>1\)
then an eigenvalue has \(|\lambda|_p>1\); powers of the actual
product \(W\) have unbounded norms, detected by fixed prefix/suffix
pairings as in (4) for the minimized \(g\). Every such prime
divides a fixed common denominator of the minimized generators,
since outside it all matrix norms are at most \(1\).
Thus the number of enlargement rounds is polynomial and each
added denominator has polynomial bit size (the extracted actual
word has polynomial length). No added factor is split into
primes. When all traces lie in \(R_0\), all products are
bounded at every other prime, with a single polynomial-bit
denominator cap. To see this, filter the defining module by
\(J_0^i\mathbb Q^d\) and use an adapted rational basis, found
by the spans of products of a fixed basis of \(J_0\) on that
module. Successive filtration levels are computed by multiplying
bases, with rational elimination and minors or short word
products bounding the bit sizes. The matrices are block upper
triangular, and their block diagonal factors through
\(\mathcal C/J_0\). The diagonals of any actual word are a fixed
rational linear map of its integral-over-\(R_0\) trace coordinates.
Let \(D_0\) bound this map's denominators and \(D_1\) those of
the strict upper parts of the letters. In the expansion of a
word in diagonal and strict parts, a term with \(h\) strict
factors vanishes, where \(h\) is the number of blocks.
All remaining terms have at most \(h\) diagonal runs consisting
of actual subword diagonal products, and at most \(h-1\) strict
factors. Thus \(D_0^hD_1^{h-1}\), multiplied by denominators
of the change of basis and its inverse, makes every word
matrix integral over \(R_0\). This also covers the empty word.
The number of terms is irrelevant because \(R_0\) is closed
under addition. We have obtained \(b_{\rm bad}=b_0\) and bounded
its bit length.

**Integral module and readout.** Multiply the cap by a denominator
of the initial column \(v\), obtaining \(C\) such that \(CM_wv\in
R_0^d\) for every word. The localized submodule generated by these
vectors can be computed with the same integer HNF chain:
start with a basis of actual column words, including \(v\) before
the scaling if it is nonzero, multiply it by \(C\) and normalize
over the units of \(R_0\). Close under left letter maps,
normalizing candidates and retaining the old lattice. Every
candidate belongs to \(R_0^d\) before normalization, since it
lies in the \(R_0\)-span of the scaled actual columns. The
chain starts of full rank and has polynomial length by the
same index bound. The resulting HNF basis divided by \(C\)
is an \(R_0\)-basis for the stable reachable module of \(v\):
it spans only true \(R_0\)-combinations, is stable, and contains
\(v\); conversely reachability generates the least such module.
It yields letter matrices and a starting column with entries
in \(R_0\). The row becomes integral over \(R_0\) after multiplying
by the lcm \(E>0\) of the stripped reduced denominators of its
values on this basis. This is the desired representation of
\(Eg\) over \(R_0\), with polynomial bit bounds. No prime
factorizations, units tests at individually supplied primes, or
external target data have entered the construction.
