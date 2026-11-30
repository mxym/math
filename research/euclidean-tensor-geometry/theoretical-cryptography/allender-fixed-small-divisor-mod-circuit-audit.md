# A fixed small-divisor decision slice in Allender's circuit lower bound

This note concerns a shallow Boolean circuit model. It gives no
algorithm for complete factorization and no lower bound for ordinary
sequential bit time.

## 1. Source and decision convention

[Allender, §5][Allender] discusses the language asking for an indexed
bit of a sorted prime-factorization representation. He separates
exact nonuniform constant-depth circuits with one prime modulus from
general computation. The cited lower-bound argument goes through
the binary divisibility tests for 3 and 5 by padding positions of
input bits, drawing on [Boppana–Lagarias, §3][BL] and the circuit lower
bound of [Smolensky, Theorem 2][Sm]. Boppana–Lagarias study a different
inversion model and supply the binary divisibility observation, not
a sequential-time lower bound for factoring.

Here the output convention can be reduced to a single bit that does
not encode primes or exponents. Fix an integer \(B\ge 1\), independent
of the input length. On a standard binary representation of \(N\ge2\)
let
\[
 L_B(N)=\mathbf 1\{\text{some prime }q\le B\text{ divides }N\}.
\]
For \(N>B\), this is also the decision whether \(N\) has a
nontrivial divisor at most \(B\). We use nonuniform polynomial-size
Boolean circuits of bounded depth with unbounded fan-in AND, OR,
NOT and one fixed modulus gate \(\mathrm{MOD}_m\); this class is written
\(\mathsf{AC}^0[m]\). Gate \(\mathrm{MOD}_m\) tests whether the sum of
its Boolean inputs is zero modulo \(m\). A projection here connects each
output wire to a constant, one input bit, or its complement; a monotone
projection uses no complements.

## 2. An exact characterization for every fixed cutoff

For every fixed \(B\) and \(m\ge2\),
\[
 L_B\in\mathsf{AC}^0[m]
 \quad\Longleftrightarrow\quad
 \mathrm{MOD}_\ell\in\mathsf{AC}^0[m]\text{ for every odd prime }\ell\le B.
 \tag{1}
\]
The same equivalence holds if \(L_B\) need only be correct on odd inputs
\(N>B\).

**Lower direction, with the promise enforced.** Fix an odd prime
\(\ell\le B\) and put
\[
 Q=\prod_{\substack{3\le r\le B,\ r\ {\rm prime}\\ r\ne \ell}}r.
\]
Select a fixed power of two \(b=2^w>\max(B,Q\ell)\) with
\(b\equiv1\pmod\ell\); such a power exists because \(2\) is a unit modulo
\(\ell\). For \(x=(x_1,\ldots,x_n)\in\{0,1\}^n\), form the integer
\[
 N_x=(Q\ell)b^{n+1}+\ell+Q\sum_{i=1}^n x_i b^i .
 \tag{2}
\]
Its base-\(b\) blocks do not overlap. The leading block is fixed and
nonzero, the last block is the odd constant \(\ell\), and block \(i\)
equals the fixed binary pattern for \(Q\) with its 1s wired to \(x_i\).
Thus the standard binary expansion is literally a monotone projection,
of length \((n+1)w+\lfloor\log_2(Q\ell)\rfloor+1=\Theta_B(n)\).
There is no carry, no arbitrary-length binary multiplication, and
no oracle in that projection.

The resulting \(N_x\) is odd and greater than \(B\). For any other odd
prime \(r\le B\), \(N_x\equiv\ell\not\equiv0\pmod r\). At the
target prime, \(N_x\equiv Q\sum_i x_i\pmod\ell\) with \(Q\) a unit.
Consequently
\[
 L_B(N_x)=\mathrm{MOD}_\ell(x_1,\ldots,x_n).
\]
Substitution preserves depth and polynomial size, even when the target
circuit is given only on the odd-input promise.

**Upper direction.** The prime 2 is tested by the least significant bit.
For an odd prime \(\ell\le B\), divisibility by \(\ell\) is
\(\sum_j(2^j\bmod\ell)u_j\equiv0\pmod\ell\) on input bits \(u_j\).
This is a linear-length projection into \(\mathrm{MOD}_\ell\):
repeat bit \(u_j\) exactly \(2^j\bmod\ell\) times. Take the OR over the
fixed finite list of primes. This gives (1), also when the input
is guaranteed odd and the test for 2 can be omitted.

If \(m\) is a prime power \(p^e\) with fixed \(e\ge1\), (1) and
Smolensky give the following exhaustive cases:

| Fixed cutoff \(B\) | Membership in \(\mathsf{AC}^0[p^e]\) |
| --- | --- |
| \(1,2\) | Every \(p^e\) |
| \(3,4\) | Exactly those with \(p=3\) |
| \(B\ge5\) | No prime power |

For completeness, a \(\mathrm{MOD}_{p^e}\) gate of fixed \(e\) can
be simulated in \(\mathsf{AC}^0[p]\). For \(0\le j<e\), compute all
ANDs of \(p^j\) distinct input positions. Their sum on weight \(k\)
is \(\binom{k}{p^j}\), whose reduction mod \(p\) is digit \(j\) of
\(k\) in base \(p\), by the binomial expansion in characteristic \(p\).
Test zero for each digit by a \(\mathrm{MOD}_p\) gate and AND the
answers. The size is polynomial because \(p,e\) are fixed; the
depth increase per gate is constant. Conversely a
\(\mathrm{MOD}_p\) gate is simulated by repeating each input
\(p^{e-1}\) times into a \(\mathrm{MOD}_{p^e}\) gate.
For composite \(m\) with several prime factors, (1) is an equivalence
to the indicated separate modular languages, not a claimed separation
between general composite-modulus circuit classes. For example,
\(L_5\) is computable with modulus 15 by constant repetition into
its gates, so exclusion from every prime-power class does not
exclude it from all of \(\mathsf{ACC}^0\).

## 3. Why two occurrences are enough, but one cannot isolate both tests

At \(B=5\) take \(b=16\). For the mod-3 test, (2) uses \(Q=5\)
(binary \(\mathtt{0101}\)); for the mod-5 test it uses \(Q=3\)
(binary \(\mathtt{0011}\)). Each input bit occurs exactly twice
in the projected representation. Both leading blocks are
15 and the length is exactly \(4(n+2)\).

The two occurrences are sharp in this particular carry-free
isolation model. More generally, consider any Boolean bit projection
whose output binary integer is \(N(x)=c+\sum_i a_i x_i\).
Such an affine expression holds because each output bit is constant,
\(x_i\), or \(1-x_i\), with positional weight a power of 2. If an odd
prime \(r\) divides none of the projected integers on the entire
Boolean cube, then
\[
       \#\{i:a_i\not\equiv0\pmod r\}\ \le r-2 .
 \tag{3}
\]
Indeed, start with the set \(\{0\}\) of subset sums in
\(\mathbf F_r\). At a nonzero coefficient \(a_i\), the update
\(S\mapsto S\cup(S+a_i)\) adds at least one element unless \(S\) is
already all of \(\mathbf F_r\): a nonempty set invariant under a
nonzero translation is all of this prime-order group.
After \(r-1\) nonzero coefficients the sum set therefore contains
every residue, including \(-c\), contrary to the assumed avoidance.

An input bit that occurs at exactly one position has coefficient
\(\pm2^j\) and hence is nonzero mod every odd prime. All the source
bits are relevant to \(\mathrm{MOD}_\ell\), even if complements are
allowed in the projection. For any such isolation of mod 3 that
always avoids divisibility by 5, at most three bits can occur just
once, and for isolation of mod 5 that always avoids 3, at most one
can. In particular a read-once projection cannot isolate either test
on all sufficiently long input strings. This is not a limitation on
arbitrary reductions or on a projection with no divisibility
avoidance requirement.

As a fixed verification, all binary vectors of lengths 1 through 6
give 2,268 checks of (2) for the cutoffs
\(3,4,5,7,11,19\) and their available odd primes; the record
checks parity, exclusion of the other primes, exact output length
and the target congruence. For \(r=3,5,7\), all \(46{,}916\)
lists of \(r-1\) nonzero residues give full subset sums, also checking
the growth statement used in (3). These are finite arithmetic
checks, not evidence for a running-time lower bound beyond the model.

## 4. Scope

The padded MOD lower-bound mechanism and the prime-modulus separation
for a full factorization bit language are prior art. The distinction
proved here is the exact single-bit fixed-threshold/odd-promise
version (1), and the sharp one-versus-two-wire obstruction for the
isolating projections at \(B=5\). The same fixed-cutoff decision
predicate has a deterministic finite-state machine reading bits in
linear time: store the residue modulo the product of the finitely
many primes at most \(B\). Thus even the strongest such circuit
exclusion here does **not** imply a superlinear sequential bit-time
lower bound for that predicate, much less a lower bound for general
factoring or a result about oracle-free complete factorization.

[Allender]: https://www.cs.umd.edu/~gasarch/BLOGPAPERS/allendarasylb.pdf
[BL]: https://websites.umich.edu/lagarias/doc/1218one.pdf
[Sm]: https://doi.org/10.1145/28395.28404
