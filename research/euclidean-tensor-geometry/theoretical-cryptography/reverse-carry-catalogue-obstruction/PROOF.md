# Reverse carry identification and the limits of uniform correction catalogues

We study a deterministic classical factorization question with
the integer \(N\) as the only arithmetic input. The results
give one structured subclass and a density obstruction to
removing its hypothesis by a small universal list. Neither
result is a lower bound on unrestricted factoring.

For an integer radix \(b\ge2\), write \(\Phi_v(X)\) for the
ordinary base-\(b\) digit polynomial of \(v\ge1\). Define,
mathematically but not as supplied information,
\[
 W_N(X)=\prod_{p^e\parallel N}\Phi_p(X)^e,\qquad
 W_N(b)=N .
\]
Here the product is over the actual distinct prime divisors.
Write \(L\) for the number of radix-\(b\) digits of \(N\),
\(d_j=[X^j]\Phi_N\), and \(w_j=[X^j]W_N\).
Nonnegativity gives \(\deg W_N<L\).

**Theorem 1 (bounded reverse-carry rank).** Let \(K,r\ge1\)
and \(B\ge0\) be proposed structure bounds. Form the usual
outgoing carry word of \(W_N\) at radix \(b\) and read it
from the highest position downwards. Suppose it splits
into at most \(K\) contiguous blocks, each beginning with
a value at most \(B\) and obeying some homogeneous rational
linear recurrence of order at most \(r\) throughout that
block. Neither the recurrence, the starting values, nor
the breakpoints are supplied. One can recognize whether
this promise holds and, on membership, obtain the complete
prime factorization from \(N\) alone. A valid bit-time bound
is
\[
 K L^{K-1}
       (B+1)^{2rK} b^{Kr(2r-1)+1}
       \operatorname{poly}(\operatorname{len}_2 N+\log(B+2)
                                     +K+r+\log b).
                                                               \tag{1}
\]
Thus for fixed \(b,K,r\) and a prescribed polynomial bound
\(B=B(L)\) this is deterministic polynomial bit time. For a
single block started at zero and fixed \(b\), the same holds
for a prescribed \(r=O(\sqrt{\log(\operatorname{len}_2N+2)})\).
Parameters describing a promise are not prime information
or an input oracle.

**Theorem 2 (catalogue obstruction).** Fix \(A>0\). For every
binary scale \(h\), let each radix \(2\le b\le h^A\) have
a prescribed catalogue of possible raw-product carry words
of size at most \(h^A\), independent of the two factors and
of the digits of their product. Choose two primes independently
and uniformly from \([2^h,2^{h+1})\). The fraction of pairs
whose actual carry word belongs to some catalogue in some such
radix is at most \(\exp(-c_A h/\log h)\) for all sufficiently
large \(h\). Separately, knowing an arbitrary one of
\(\exp(o(h/\log h))\) synopsis values of the input and
using a different polynomial catalogue for each such value
does not change this conclusion. In particular uniform
catalogue-size enlargements preserving polynomial size
do not make Theorem 1 a general factoring algorithm.

The converse of Theorem 2 is not asserted. A procedure using
the full digit string could generate an input-dependent list
whose union over inputs is exponentially large. Theorem 2 gives
no obstruction to that architecture, to arbitrary bases, or
to unrestricted deterministic polynomial-time factoring.

## 1. Reverse carries and finite recurrence identification

Set \(c_{-1}=0\). Carrying the nonnegative coefficients from
low to high gives
\[
 w_j+c_{j-1}=d_j+b c_j,\quad c_j\ge0,\quad 0\le j<L.
                                                               \tag{2}
\]
The \(d_j\) are the unique ordinary digits: the carried lower
digits are congruent to \(W_N(b)\) modulo \(b^L\). Then
\(c_{L-1}=0\) by telescoping \(W_N(b)<b^L\). Put
\(u_i=c_{L-1-i}\) for \(0\le i<L\), so \(u_0=0\).
Nonnegativity of \(w_j\) gives
\[
            u_{i+1}\le b u_i+d_{L-1-i}\le b u_i+b-1
                         \qquad(0\le i<L-1).                \tag{3}
\]
In particular, the \(j\)-th term counted from any starting
term at most \(B\) is in \([0,b^j(B+1)-1]\).
If starting at the actual top one can sharpen \(u_j\) to
the integer represented by the first \(j\) leading digits
of \(N\). The coarser bound (3) is independent of those digits.

A finite string has reverse-recursion order at most \(r\)
when its entries, in the given order, satisfy a monic
constant-coefficient recurrence of order \(r\) wherever
a full recurrence window fits. Smaller orders also count:
multiply the annihilating polynomial by a suitable power
of the shift. When the string has fewer than \(r+1\) entries
this is a vacuous condition. The coefficients need not
be integral, nonnegative, or specified. No nonzero constant
coefficient is required.

A length-\(\ell\) string of order at most \(r\) is uniquely
determined among all such strings by its first
\(\min(2r,\ell)\) terms. If \(\ell\ge2r\), choose any monic
order-\(r\) recurrence consistent with the first \(2r\)
terms by exact rational linear algebra. Its infinite extension
from the first \(r\) entries matches the given seed.
For two possible recurrences, including a true one if it
exists, the two extended sequences are annihilated by
their respective monic polynomials in the shift. Their
difference is annihilated by the product of the two,
of order \(2r\), because both operators are polynomials
in the same shift. This difference begins with \(2r\) zeros
and must be identically zero. Restricting back to length
\(\ell\) proves uniqueness and correctness of any consistent
recurrence. If no such linear system solution exists,
discard the seed. If \(\ell<2r\), the seed already specifies
the entire string and one simply checks the stated recurrence
by its finite linear equations. The use of \(2r\) terms is
classical linear recurrence identification; the application
here is the *known absolute magnitude bound* for its input
window in the reversed carry direction.

One cannot replace \(2r\) by \(2r-1\) in this identification
statement even for admissible nonnegative raw polynomials
with both outside carries zero. For \(r\ge2\), start with
\(r-1\) zeros then a 1. Extend either by \(u_{i+r}=0\)
or by \(u_{i+r}=u_i\). Through index \(2r-2\) the strings
agree; at index \(2r-1\) they differ. Truncate through index
\(2r\), which is zero in both. Take the input digits all
\(b-1\); the nonnegative binary-valued carry words meet
every inequality (3). When reversed, each determines an
ordinary nonnegative raw polynomial via (4) below, with
evaluation \(b^{2r+1}-1\). This shows sharpness of the
seed length for this abstract nonnegative representation
problem, **not** that both raw polynomials are products
of prime digit polynomials for a fixed integer.

## 2. Computing the canonical raw polynomial under the hypothesis

For each proposed partition into at most \(K\) nonempty
blocks, enumerate the seed of each block with the respective
bounds of (3), beginning at a value in \([0,B]\).
There are at most \(K L^{K-1}\) partitions and, per block,
\[
             \prod_{j=0}^{2r-1}b^j(B+1)
                  =(B+1)^{2r}\,b^{r(2r-1)}
\]
choices, with the obvious smaller list for short blocks.
Each seed determines at most one full block. Require
integer nonnegative entries, \(u_0=0\), and the full (3),
including across block boundaries. At fixed \(b,r,K,B\)
the same enumeration without input-specific digit inequalities
is a uniform catalogue depending only on length and radix;
this point is important in Theorem 2.

For the resulting \(C(X)=\sum_{j=0}^{L-1}c_jX^j\), set
\[
                   W(X)=\Phi_N(X)+(b-X)C(X).                \tag{4}
\]
This is the exact carry identity, with \(W(b)=N\),
not a modular truncation. Require nonnegative coefficients.
Compute its positive content by gcd and factor its primitive
part over \(\mathbb Q\) by deterministic univariate polynomial
factorization. Only finitely many primes below \(b\) can be
scalar content of a true \(W_N\); trial division up to \(b-1\)
handles it, rejecting any nonunit residual.

For a genuine prime \(p\ge b\), the digit polynomial
\(\Phi_p\) is primitive: a common divisor of its coefficients
would divide \(p\) but all digits are smaller than \(p\).
It is irreducible by the arbitrary-base form of Cohn's
criterion due to Brillhart, Filaseta and Odlyzko. A prime
below \(b\) has constant digit polynomial \(p\). Thus Gauss's
lemma shows that the true \(W_N\) gives precisely the intended
complete prime factorization by evaluating its nonconstant
primitive irreducibles at \(b\), with their multiplicities,
and combining with the scalar content. In particular it
requires no subset grouping of those polynomial factors.

For any candidate, check every claimed prime by deterministic
primality testing, require their product with multiplicities
to be \(N\), and rebuild their actual ordinary digit products
to verify equality with \(W\). Recompute the carry and confirm
the enumerated recurrence hypothesis, for example by
checking its partition exactly. This last verification means
that an unrelated reducible polynomial evaluating to \(N\)
cannot falsely certify membership. The true candidate is
enumerated whenever the promise holds.

For bit complexity, seeds have bit sizes
\(O(\log(B+2)+r\log b)\). Solutions of the finite recurrence
linear systems have bit size polynomial in that bound and
\(r\) by fraction-free linear algebra. Extrapolation can
reject a noninteger, negative, or overlarge value at the
first failure: accepted intermediate carries are at most
\(b^{L-1}-1\) by (3), hence have \(O(\operatorname{len}_2N)\)
bits. Each attempted recurrence step is therefore polynomial
bit time with the recovered coefficients. The degree and
coefficient bits of (4), exact factorization, primality
tests and reconstruction are polynomial in the indicated
bit input. Trial division contributes at most the extra
factor \(b\) in (1); it is not a call to integer factoring
of arbitrary content. This proves Theorem 1. The older
fixed-piece bounded polynomial model is included by taking
\(r\) one more than the maximum polynomial degree (finite
differences give that recurrence) and using its proved
polynomial absolute carry bound for \(B\). The present
blocks need not be polynomial or have real roots among
their recurrence frequencies.

## 3. Counting digit pairs for a prescribed carry word

The next count uses no primality assumption on the variable
factor. Let \(Q(X)=\sum_i q_iX^i\) be a fixed nonnegative
integer polynomial with \(q_0\ge1\), and let
\[
                    P(X)=\sum_{j=0}^{m-1} p_jX^j,\quad
                    0\le p_j<b .
\]
The leading digit of \(P\) may be zero for an upper bound.
If the raw product \(P Q\) has a specified carry word,
its coefficient \([X^j]PQ\), for each \(0\le j<m\), has
to lie in the interval of \(b\) consecutive integers
\[
        [\,b c_j-c_{j-1},\, b c_j-c_{j-1}+b-1\,].
                                                               \tag{5}
\]
The product's digit string need not be known to apply
(5). We can ignore any constraints on other coefficients.

If \(q_0\ge2\), reveal the digits \(p_j\) in increasing
order. At step \(j\) the coefficient in (5) is \(q_0p_j\)
plus an already fixed integer. The allowed interval admits
at most \(1+\lfloor(b-1)/2\rfloor=\lceil b/2\rceil\)
choices. Thus at most \(\lceil b/2\rceil^m\) strings
obey the carry word. The fraction among all \(b^m\)
strings is at most \((3/4)^m\).

Now suppose \(q_0=1\) and the next nonzero coefficient is
\(q_k\ge1\) at \(k\ge1\). Partition the digit positions into
blocks of length \(2k\), using a last truncated block if
needed. In each block pair its first and second runs
of \(k\) indices, testing every pair for which both
members exist. For a pair at positions \(i,i+k\), apply
(5) at \(j=i+k\). Its variable part is
\(p_{i+k}+q_k p_i\). All remaining terms use positions
strictly less than \(i\), because \(q_1,\ldots,q_{k-1}=0\).
They are already assigned if earlier blocks were
finished and pairs within this block are processed in
increasing order of their first index. For a truncated
block simply assign any unused free digits after its
completed pairs. Thus the number of legal pair values is
bounded conditionally on every earlier choice, without
an independence assertion about the full product.

For \(0\le a,c<b\), the number of \((a,c)\) with
\(a+q_k c\) in an interval of \(b\) consecutive integers
is at most \(\lceil3b^2/4\rceil\). For each \(c\), the
number of \(a\)'s is the overlap length, in integers,
of two length-\(b\) intervals. As their shift ranges
over the integers, the positive overlap lengths are the
single value \(b\), two copies of each \(b-1,b-2,\ldots,1\).
The shifts for distinct \(c\)'s are distinct. The sum
of the \(b\) largest available lengths equals
\(3b^2/4\) for even \(b\) and \((3b^2+1)/4\) for odd
\(b\), by summing the paired arithmetic sequence.
In particular the conditional fraction is at most
\(7/9\) for every \(b\ge2\).

The number of complete pairs is
\[
       J(m,k)=k\lfloor m/(2k)\rfloor+
                        \max(0,m\bmod 2k-k).
\]
We have proved the uniform count
\[
       \#\{P\text{ satisfying this carry word}\}
                 \ \le\ b^m(7/9)^{J(m,k)} .                \tag{6}
\]
When \(k\le m/2\), \(J(m,k)\ge m/4\) by
\(\lfloor m/(2k)\rfloor\ge m/(4k)\). A distant
second coefficient \(k>m/2\) gives no such guaranteed
linear-size contraction, and is handled separately
when counting possible fixed factors.

## 4. The small-radix catalogue bound for balanced prime pairs

Let \(h\) be large enough that all allowed radices satisfy
\(b<2^h\); then every prime \(q\in[2^h,2^{h+1})\)
has a nonzero constant digit, since it is coprime to
\(b\), and its ordinary digit polynomial has at least
two digits. Write
\[
                      m_0=\lfloor h/\log_2 b\rfloor+1 .
\]
Every prime in this interval has \(m_0\) or \(m_0+1\)
radix digits. Treat ordered pairs \((p,q)\); repeated
primes are allowed and counting them causes no exception.

Call \(q\) rare for this count if its constant digit is
one and its next nonzero position satisfies \(k>m_0/2\).
It must satisfy \(q\equiv1\bmod b^{\lfloor m_0/2\rfloor}\).
The number even of integers in \([2^h,2^{h+1})\) with
this property is at most
\[
                 2^h/b^{\lfloor m_0/2\rfloor}+1
                          =2^{h/2}\,h^{O_A(1)}
\]
as an upper bound, using \(b\le h^A\). Count every possible
\(p\) for these rare \(q\)'s. No primality distribution
in such progressions is used.

For every other \(q\), fix \(Q=\Phi_q\). If \(q_0\ge2\)
use the one-digit bound of Section 3. If \(q_0=1\) then
\(k\le m_0/2\le m/2\) for both possible digit lengths
\(m\) of \(p\); use (6). Consequently a single specified
carry word allows at most
\[
                 4 b\,2^h(7/9)^{m_0/4}
\]
choices even of integer \(p\) in the bit interval.
Indeed there are at most two lengths and
\(b^m\le b\,2^{h+1}\) in either admissible length class.
If a catalogue is organized per possible product length
rather than jointly, the number of product-length cases
is bounded by an absolute constant because the product
has binary magnitude in \([2^{2h},2^{2h+2})\); this
changes only a constant. Sum the bound over the polynomial
catalogue and over \(q\). By the prime number theorem,
the number of primes in \([2^h,2^{h+1})\) is
\(\gg 2^h/h\). Dividing by the square of this number
costs only a polynomial factor relative to counting
all pairs of integers. Since
\(m_0\ge h/(A\log_2 h)\), the resulting fraction for
one base is
\[
               h^{O_A(1)} \exp(-c'_A h/\log h)
\]
with \(c'_A>0\); the rare-\(q\) contribution is smaller.
The union over at most \(h^A\) bases can be absorbed into
a smaller positive exponent constant \(c_A\).

If the catalogue may depend on a synopsis of the input
with at most \(\exp(o(h/\log h))\) possible values, first
take its union over these values. The same proof multiplies
the per-base count by that subexponential factor, which
is again absorbed. In contrast one cannot union over
all possible full digit strings at this cost. This proves
Theorem 2, including its limit on the particular proof
strategy. For fixed radix the same estimates with constant
catalogue parameters give exponential smallness in \(h\),
not merely in \(h/\log h\).

The count is about exact arithmetic representation,
not about the computational difficulty of a random
factoring instance. In particular, it does not exclude
a polynomial algorithm finding a raw polynomial by
using the actual input's global digit correlations
instead of a universal family of carry corrections.
