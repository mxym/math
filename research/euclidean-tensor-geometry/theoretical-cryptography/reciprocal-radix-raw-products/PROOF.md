# A sharp height for one-point reciprocal radix decoding

For an integer radix \(b\ge2\), write \(M=b(b-1)\). A polynomial of actual
degree \(D\) is reciprocal if \(W(X)=X^D W(1/X)\), i.e. its coefficient
list is palindromic. We use nonzero polynomials with nonnegative
integer coefficients, and call the maximum coefficient the height.

**Theorem 1.** From \(b\) and one positive integer \(Y\), all reciprocal
polynomials of height at most \(M\) with \(W(b)=Y\) can be listed in
deterministic polynomial bit time. There is at most one at each actual
degree, and at most two possible degrees. With the ordinary base-\(b\)
digits in hand, testing either allowable degree takes \(O(D+1)\)
arithmetic operations on \(O(\log b)\)-bit integers (before an optional
final large-integer evaluation check). For each fixed \(b\), increasing
the allowed height by one admits \(2^r\) different reciprocal polynomials
of the *same* degree \(8r-1\) and the *same* evaluation, for every \(r\ge1\).

## 1. Greedy decoding, with final and middle carries

For a candidate of actual degree \(D\), write its coefficients as \(w_i\)
and the ordinary digits of \(Y\) as \(d_i\), zero outside their range. The
usual outgoing carries \(k_j\) satisfy
\[
 w_j+k_{j-1}=d_j+b k_j,\quad k_{-1}=0,\quad 0\le j\le D.
\]
The upper bound \(w_j\le b^2-b\) implies \(0\le k_j\le b-1\) by induction:
the quantity being divided by \(b\) is at most \(b^2-1\). All higher raw
coefficients vanish. Equivalently, telescoping the displayed recurrence
gives \(k_D=\lfloor Y/b^{D+1}\rfloor\). In particular, do not set \(k_D=0\)
unless it actually is zero. Reject if it is bigger than \(b-1\).

At a pair \(i<j=D-i\) the incoming carry from the left is known,
\(u=k_{i-1}\), as is the outgoing carry on the right, \(v=k_j\). Reciprocity
requires \(w_i=w_j=w\). The left side fixes
\[
 w\equiv d_i-u\pmod b,
\]
and on the right
\[
 d_j+bv-(b-1)\ \le\ w\ \le\ d_j+bv,
\]
since \(k_{j-1}\) is in \([0,b-1]\). Exactly one of these \(b\) consecutive
integers has the required residue. Compute it without scanning the
interval: use the least nonnegative residue
\[
 v'=(d_j-d_i+u)\bmod b,\qquad
 w=d_j+bv-v',\qquad
 u'=(w+u-d_i)/b.
\]
Here \(u'\) is automatically an integer. Reject if \(w\notin[0,M]\), if
\(u'\notin[0,b-1]\), or if \(w=0\) at the outermost pair. Otherwise record
\(w_i=w_j=w\), and move one position inward with carries \(u',v'\).

If one middle index \(i=j\) remains, its coefficient is forced to be
\(d_i+bv-u\), so check its range, and its positivity if \(D=0\). If there
is no remaining index, the two guessed carries at the meeting cut must
coincide. A valid input is followed at every step by induction. Conversely,
if the checks pass, the assembled digits and carries satisfy the recurrence
throughout, including both boundaries. Telescoping proves \(W(b)=Y\);
one can also check this directly. The list is reciprocal of actual
degree \(D\) and has the required height.

To determine which degrees to try, let \(\ell\) be the actual number of
ordinary base-\(b\) digits of \(Y\). A solution satisfies
\[
 b^D\le Y \le M\frac{b^{D+1}-1}{b-1}=b^{D+2}-b<b^{D+2},
\]
so only \(D\in\{\ell-2,\ell-1\}\cap\mathbb Z_{\ge0}\) are relevant. This
bound cannot in general be changed to one degree: at \(b=2\), the value 9
has \(1+2X+X^2\) and \(1+X^3\) as two allowed representations.
Repeated exact division obtains the digit array with polynomial bit cost,
and \(\ell\le\operatorname{bitlen}(Y)\). The carry operations above use
integers of size \(O(b^2)\), not a number of operations proportional to
the numerical value of \(b\). Thus the entire test is polynomial in
\(\operatorname{bitlen}(Y)+\operatorname{bitlen}(b)\), also at \(D=0\)
and at \(b>Y\).

## 2. A separate kernel calculation and exact-boundary ambiguity

An independent proof of fixed-degree uniqueness comes from the two
reciprocal evaluations. If \(R\) is the difference of two solutions at
actual degree \(D\), then \(R(b)=R(1/b)=0\); the latter follows from
\(R(X)=X^D R(1/X)\), even if its leading terms cancelled. Hence the
primitive polynomial
\[
 K(X)=(X-b)(bX-1)=bX^2-(b^2+1)X+b
\]
divides \(R\) in \(\mathbb Z[X]\) by Gauss's lemma (the two distinct roots
first give divisibility over \(\mathbb Q\)). Suppose \(R=KQ\) with \(Q\ne0\)
integral. Write \(A=\max_i |q_i|\) for the largest absolute coefficient
of \(Q\) and choose the *first* index attaining \(A\), using zero
coefficients out of range. Then \(|q_{i-1}|\le A-1\), \(|q_{i+1}|\le A\).
At index \(i+1\) the triangle inequality gives
\[
 \|KQ\|_{\infty}\ \ge\
 (b^2+1)A-b(2A-1)=(b-1)^2 A+b\ \ge\ b^2-b+1.
\]
The difference of two coefficient lists in \([0,M]\) has every absolute
coefficient at most \(M\), a contradiction.

At height \(M+1\), use the two reciprocal degree-three blocks
\[
 P=(b+1)(1+X^3),\qquad Q=1+X^3+(M+1)(X+X^2).
\]
The bound \(b+1\le M+1\) holds for \(b\ge2\), and \(P-Q=(1+X)K\).
Thus their evaluations coincide. For each \(j=0,\ldots,2r-1\), place the
coefficients of one of these blocks at positions \(4j,\ldots,4j+3\).
Choose independently on the \(r\) pairs of blocks, requiring the choices
at \(j\) and \(2r-1-j\) to agree. Because the individual blocks are
reciprocal, the whole list is reciprocal. Blocks do not overlap, the
outer coefficients are positive, and all \(2^r\) choices give exactly
the same evaluation. This proves the “plus one” assertion. It is an
ambiguity among allowed coefficient lists, **not** among prime
factorizations or a complexity lower bound for factoring.

## 3. Consequence for a restricted class of integer products

For \(n\ge1\) let \(\Phi_b(n)\) be its *ordinary* digit polynomial, with
coefficients in \([0,b-1]\) and no leading zero. Now define a different
polynomial using the prime factorization itself:
\[
 W_b(N)=\prod_{p^e\parallel N}\Phi_b(p)^e.
\]
If \(b\) is prime, put \(t=v_b(N)\); otherwise put \(t=0\). Set
\[
 Y=N/b^t,\qquad W_b^*(N)=X^{-t}W_b(N).
\]
The normalization removes precisely the copies of \(\Phi_b(b)=X\) when
\(b\) is prime. For a composite radix, a prime is never a multiple of
\(b\), so no individual digit polynomial has zero constant term even
when \(b\mid N\). The empty product is one.

**Corollary 2.** Fix a public radix \(b\ge2\). There is a deterministic
polynomial-bit-time decision and complete factorization procedure for
the class of positive integers \(N\) for which \(W_b^*(N)\) is reciprocal
and has height at most \(b(b-1)\). The input is only \(N\); the degree,
number of primes and their multiplicities are not supplied. The same
holds for a public length-dependent radix, computable in polynomial
time and bounded numerically by \(\operatorname{poly}(\operatorname{bitlen}(N))\).
If instead \(b\) is supplied in binary without a numerical bound, the
complete procedure is polynomial in the two input bit lengths on the
subclass with no prime factor \(p<b\) (equivalently, the normalized raw
polynomial is primitive).

**Proof.** Determine whether \(b\) is prime and strip its exact multiplicity
if so. This uses deterministic primality and integer division; for a fixed
radix its primality is already known. Theorem 1 lists at most two
candidates \(W\) for \(W_b^*(N)\), because the true polynomial, when
promised, evaluates to \(Y\). Factor each candidate over the rationals
by the polynomial-bit-time univariate factorization theorem of Lenstra,
Lenstra and Lovász. Separate its positive integer content \(c\) and take
the nonconstant irreducible factors to be positive-leading primitive
integer polynomials \(F_i\), with their multiplicities \(e_i\):
\[
 W=c\prod_i F_i^{e_i}.
\]
This is an exact identity (Gauss's lemma), not just an equality at \(b\).

For an actual prime \(p\ge b\), \(\Phi_b(p)\) is nonconstant, primitive
(a nontrivial content would be a proper divisor of \(p\)), and
irreducible by the arbitrary-base Cohn criterion. For \(p<b\), its digit
polynomial is the scalar \(p\). Thus on a true candidate, each \(F_i\)
is precisely one of the large prime digit polynomials and \(c\) is
precisely the product of the small prime powers. For soundness, verify
each positive value \(p_i=F_i(b)\) is prime and at least \(b\), and
check the whole coefficient list equals \(\Phi_b(p_i)\). The latter
check matters: primality of the evaluation alone does not imply that
the candidate factor was a digit polynomial. Factor \(c\) by trial
division up to \(b-1\); reject if there is any remainder. In the
unbounded-radix primitive subclass instead require \(c=1\).
Finally check that the listed prime powers, together with removed
copies of the radix prime if any, multiply exactly to \(N\).
These tests handle constants and the empty product as well.

Every acceptance is the prime factorization by these checks, and the
verified polynomial product must be the prescribed \(W_b^*(N)\) by
unique integer factorization. Conversely a true candidate passes all
tests by Cohn and exact polynomial factorization. Tests and polynomial
coefficients have bit size polynomial in the input length: \(D\le
\operatorname{bitlen}(Y)-1\); initial coefficients have at most
\(2\operatorname{bitlen}(b)\) bits; and output factor sizes and total
bit cost are bounded by the univariate factorization algorithm.
Evaluation, digit comparison and primality are polynomial-bit-time
operations. For the length-dependent version the numerical upper bound
on \(b\) makes small-prime trial division polynomial as well.

Without the primitive or bounded-radix restriction, one can still
decode \(W\) efficiently but cannot conclude that its constant content
can be split efficiently. For instance \(b>N\) makes every digit
polynomial of a prime divisor constant and \(W_b(N)=N\). The result
does not give a general integer factorization algorithm. It says
nothing about the abundance of this structural class.

## 4. Two exact scope checks

At \(b=4\), the distinct primes \(1637=(121211)_4\) and
\(1433=(112121)_4\) give reciprocal digit polynomials of one another,
neither individually reciprocal. Their raw product, coefficients in
increasing degree, is
\[
 (1,3,5,8,9,12,9,8,5,3,1).
\]
It attains the height threshold \(12\) exactly, has eight consecutive
nonzero outgoing carries, and evaluates to \(2345821\). Thus actual
prime-digit products can reach the stated endpoint, not just
examples whose digits never carried.

At the observation level the raw \(b(1+X^2+\cdots+X^{2r})\) for
\(r\ge1\) is reciprocal and within \(M\), and its outgoing carries
alternate \(1,0,1,\ldots,0,1\). There is no uniform bound on the number
of pieces of fixed-degree polynomials needed to describe this family
of carry sequences: a nonconstant polynomial of degree \(d\) that
agrees on \(m\) successive positions with a binary sequence would
give \(m\) distinct roots of its polynomial \(g(g-1)\) of degree
\(2d\); a constant polynomial cannot span two alternating positions.
This is only a comparison of observation hypotheses; those polynomials
are not asserted to be raw products of prime digit polynomials.
