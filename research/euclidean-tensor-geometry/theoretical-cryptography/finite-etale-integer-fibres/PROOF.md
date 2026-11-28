# Exact integer fibres by lifting finite étale observation diagrams

Counting over a field of characteristic p normally loses multiples of
p. We separate the finite **diagram of states and operations** from
the integers to be counted. Its finite étale lift remembers the same
geometric diagram at any prescribed precision, letting the fibre sums
be computed exactly without constructing a common splitting field.

## 1. Two statements

Let p be a prime in binary. All finite \(\mathbb F_p\)-algebras below
are given by multiplication tables, bases and units. A finite étale
algebra over \(\mathbb F_p\) is equivalently a finite reduced
commutative algebra, a product of finite fields; no decomposition
into these fields is assumed given. Its geometric states are the
homomorphisms to \(\overline{\mathbb F}_p\).

**Diagram theorem.** Give an explicit finite directed acyclic
arithmetic diagram of finite étale algebras and explicit algebra
maps, in which functions on geometric states are obtained from
constant ordinary integers by addition, multiplication, pullback
along the induced state maps, and pushforward
\[
            (\pi_* u)(x)=\sum_{\pi(y)=x}u(y).                \tag{1}
\]
The arithmetic in this definition is over the **integers**, not in
the base finite field. Suppose absolute values of the final integer
function \(u\) are bounded by a supplied nonnegative binary integer
B. There is a deterministic algorithm returning the distinct
integer values of u and their indicator idempotents in the final
finite étale algebra. Its bit time is polynomial in the explicit
diagram length, \(\log p\), and the binary length of B. It does not
factor any polynomial over a finite field or construct a common
splitting field. The supplied bound is needed only for final
values; intermediate diagram integers may be larger.

**Application to additive observations.** Give an explicit finite
system over \(\mathbb F_p\): for each variable v a
finite commutative unital \(\mathbb F_p\)-algebra \(A_v\), a supplied
tree decomposition of fixed width w, and for each bag t
elements generating a constraint ideal \(J_t\) in its tensor
algebra and an additive scalar element \(\eta_t\). A feasible
geometric point is a compatible tuple of characters of the
variable algebras vanishing on all constraints. Its observable
is \(\eta=\sum_t\eta_t\) evaluated in
\(\overline{\mathbb F}_p\). A fibre size is the ordinary number
of these distinct geometric points giving that value, not a
scheme length and not a count modulo p.

Write r for the number of distinct geometric values, not supplied.
There is a deterministic algorithm polynomial in L and \(1+r\)
at fixed w, where L is the binary input length including p, that
returns the pairs
\[
                  (m,C_m(Z)),\qquad
  C_m(Z)=\prod_{\lambda:\ |\eta^{-1}(\lambda)|=m}(Z-\lambda)
                  \in\mathbb F_p[Z]                         \tag{2}
\]
for all occurring positive integers m, in binary. Each
\(C_m\) is square-free, and their total degree is r. This is
the empty list if there are no feasible points. No restriction
to \(\mathbb F_p\)-rational geometric points or outputs is made;
the compact polynomials encode all conjugates. The result is
an output-sensitive **geometric** fibre count, not a general
finite-field cohomological point-counting algorithm.

## 2. Computing a finite étale lift of the diagram

Let D bound the dimensions of all the algebras in the diagram
and put \(S=(D+1)^3\). First, if necessary, extend the base
field to \(\kappa\) of cardinality \(q>S\). If \(p>S\)
take \(\kappa=\mathbb F_p\). Otherwise choose the least e
with \(p^e>S\); then \(p^e\le p(S+1)\) is polynomial in D.
Deterministically enumerate monic degree-e polynomials,
testing irreducibility by the usual Frobenius gcd tests,
until one passes. This does not factor any input polynomial:
all degree-e candidates number \(p^e\), and an irreducibility
test uses powering and gcd (check all potential factor degrees
≤e/2). The bit cost remains polynomial also when p is huge,
since then no search of field size is done.

Every nonzero scalar-extended algebra A of dimension a≤D
is monogenic over \(\kappa\) with a generator found by linear
algebra. For an explicit basis \(e_0,\ldots,e_{a-1}\) test
\(u(s)=\sum_i s^i e_i\) at \(S+1\) distinct field elements.
Two different geometric states give differing evaluations on
some basis element, so equality at u(s) is a nonzero polynomial
condition in s of degree ≤a−1. Across all pairs fewer than
S points can fail. A good candidate has powers spanning A,
as seen by the Vandermonde matrix after splitting. Test this
directly by rank, obtaining its monic square-free polynomial
\(f_A\in\kappa[X]\) and the basis conversion to
\(\kappa[X]/(f_A)\). Empty algebras may simply have the empty
function and push a zero sum.

Work at precision \(\mathfrak p=p^K\), selected in Section 4.
Let \(B_K=\mathbb Z/p^K\mathbb Z\) when \(\kappa=\mathbb F_p\);
otherwise adjoin a root of any coefficientwise monic lift
of the chosen irreducible defining \(\kappa\).
This ring is free over \(\mathbb Z/p^K\mathbb Z\), has residue
\(\kappa\), and any element with nonzero residue is a unit
(lift an inverse and invert \(1-pz\) by a finite geometric sum).
Represent A by the free ring
\[
                 \widetilde A=B_K[X]/(\widetilde f_A),
\]
where \(\widetilde f_A\) is any coefficientwise monic lift.
We lift *maps*, not just coefficients of arbitrary state elements.
For an algebra map \(A\to A'\), its generator image in A'
is a root of \(f_A\). In \(\widetilde A'\) the derivative has
invertible residue at this root, by square-freeness.
Hensel lifting gives the unique root of \(\widetilde f_A\)
with that residue. Explicitly, for a current solution mod
\(p^j\), correct its arbitrary higher-precision representative
by \(p^j v\); solve the linear correction modulo p using
the invertible derivative. After K−1 steps its image defines
a lifted map \(\widetilde A\to\widetilde A'\).
Uniqueness ensures that composition and all original commuting
squares are preserved. A map may identify or omit state labels;
injectivity of the algebra map is not required. All operations
use rings of polynomial explicit rank and precision, and no
root-finding over an unknown large extension.

## 3. Lift the integer counting operations

To justify computations it is enough to pass to a mathematical
common finite separable extension of \(\kappa\) splitting all
the \(f_A\)'s, without constructing it. Lift an irreducible
polynomial of that extension to a free extension of \(B_K\).
In it all the lifted representation polynomials split into
linear factors with pairwise unit differences: lift their
distinct residue roots uniquely, then use successive monic
division. The Chinese remainder theorem gives one factor
of the base ring for each original geometric label. Every
lifted algebra map is exactly pullback along the original
finite state map in those coordinates, by uniqueness.
The base extensions are faithful and remain injective modulo
each lower precision since they are free with the displayed
powers basis including 1.

Over \(B_K\), the multiplication trace pairings of every
\(\widetilde A\) are perfect: after the splitting just
described they become the ordinary dot product over the
label list, so their determinant is a unit, also directly
verified modulo p. For the lifted algebra map \(i\colon
\widetilde A\to\widetilde A'\) define its linear adjoint by
\[
 \operatorname{Tr}_{\widetilde A/B_K}\bigl(a\,T_i(b)\bigr)
   =\operatorname{Tr}_{\widetilde A'/B_K}\bigl(i(a)b\bigr)
        \quad(a\in\widetilde A,\ b\in\widetilde A').         \tag{3}
\]
Here the trace is the trace of multiplication on the finite
free algebra, not a division by its dimension. Compute the
adjoint by inverting the unit-determinant pairing matrix.
In split coordinates, a coefficient of a appears once on
the right for every refined label above it. Thus (3) is
exactly the fibre sum (1), reduced modulo \(p^K\). It is not
scaled by an extension degree. Even if a fibre has p points,
the equality holds modulo \(p^K\), not merely modulo p.
When the source or target phase is empty, the relevant sum
is zero.

Lift ordinary integer constants as constants in the ring.
Use the lifted maps for pullbacks, (3) for pushforwards,
and ring operations otherwise, in the given diagram order.
By the split-coordinate interpretation the final lifted
element \(u_K\) has value the true integer u(x) modulo
\(p^K\) at every state. No bound on intermediate integers
was necessary for this induction. One must not first
evaluate counts in the finite field and lift that result:
the operations themselves are lifted before evaluation.

## 4. Exact integer values and idempotents, including collisions mod p

Let \(r_0\) be the dimension of the final nonzero reduced
algebra. It equals its number of geometric states. Choose K
so \(p^K>2(1+B)^{r_0}\), for example by comparison of exact
integers. That precision has polynomial binary length.
Compute the monic characteristic polynomial of multiplication
by \(u_K\) over \(B_K\). This is possible by a standard
division-free determinant/characteristic-polynomial algorithm
over commutative rings, such as Berkowitz. In split coordinates
its roots are the integer values \(u(x)\) reduced at this
precision. Its coefficients are therefore constants modulo
\(p^K\), and their true ordinary integer coefficients have
absolute value at most \((1+B)^{r_0}\).
Take their centered integer representatives to obtain
\(\prod_x(Z-u(x))\) over \(\mathbb Z\) exactly.
Use deterministic rational polynomial factorization to
obtain the distinct integers, denoting their set by \(\mathcal M\).
The characteristic polynomial recovers the histogram but
does not yet tell which state has each integer.

For \(m\in\mathcal M\) define
\[
   d_m=\prod_{n\in\mathcal M,\ n\ne m}(m-n),\qquad
   v_m=\prod_{n\in\mathcal M,\ n\ne m}(u_K-n)
                      \quad\text{in }\widetilde A.           \tag{4}
\]
In geometric coordinates \(v_m\) is \(d_m\) at states with
value m and zero elsewhere. Even if two integers agree mod
p, this can be decoded: take \(s_m=\nu_p(d_m)\); since
\(|d_m|\le (2B)^{|\mathcal M|-1}\) use slightly higher lift
precision if needed, e.g. choose throughout
\[
                       p^K > 2(1+2B)^{r_0}.                 \tag{5}
\]
Then \(s_m<K\). Every coefficient of \(v_m\) is divisible
by \(p^{s_m}\) in the free coordinates, since reduction
and extension to splitting coordinates is faithful.
Divide the canonical coordinate representatives by this
power of p, reduce mod p, and divide by the nonzero residue
of \(d_m/p^{s_m}\) in \(\kappa\). The result is the
indicator idempotent \(e_m\) in the scalar-extended
reduced algebra. This is not an attempted inversion of a
nonunit: all divisions by p are backed by the known
precision and the divisibility of every coordinate.
When \(\mathcal M\) is a singleton these products are 1.
All operations are polynomial in \(r_0,K\log p\).

The original diagram is defined over \(\mathbb F_p\) with
ordinary integer constants; induction shows its integer function
is invariant under Frobenius across the geometric states.
Hence these indicator idempotents descend to the original
\(\mathbb F_p\)-algebra. Convert from the chosen lifted-generator
basis modulo p to the original basis after scalar extension;
then each coordinate lies in \(\mathbb F_p\), and is read in
the base ring basis. This proves the diagram theorem and makes
the exact count of any state legible without splitting into
individual characters.

## 5. A small diagram for additive fibres

We give details that make the dimension bound depend on
actual visible support r, rather than on infeasible
intermediate values or the potentially large splitting field.

First replace each variable algebra \(A_v\) by its reduced
quotient. The nilradical is the kernel of the
\(\mathbb F_p\)-linear Frobenius map \(x\mapsto x^{p^h}\)
with \(p^h\ge\dim A_v\): all nilpotents have index at most
that dimension, while a nonnilpotent survives in some
residue field. Compute this by powering the basis and
taking a linear kernel; all exponents have polynomial bit
length. Point constraints and evaluations descend, since
characters annihilate nilpotents. The tensor of these
reduced algebras on a fixed-width bag or separator is
finite étale because the ground field is perfect.
Quotient a bag by the ideal generated by its local tests
(the span of products of each generator with basis
elements). This selects exactly its locally admissible
geometric labels.

Next prune to **globally extendible bag labels**. To send
a feasibility message across a directed edge \(t\to u\),
form the bag quotient using its local tests and the
pulled-back separator ideals of incoming messages from
all other neighbors. The outward separator message is
the kernel ideal of the map from the ambient separator
to this quotient. Over split coordinates its quotient
keeps exactly the separator states that occur as
restrictions of its allowed bag states. No trace of 1
is used to test feasibility; that could vanish in the
finite field for a nonempty fibre. A pass toward the root
and a pass away from it compute all directed messages.
Using all incoming messages at a bag gives its actual
globally extendible label algebra \(B_t\). Correctness
follows by induction on the directed subtrees:
running intersection means once a bag label is fixed,
its consistent extensions down disjoint branches can
be chosen independently. If nothing at the root extends,
return the empty list. We may make the tree binary first
by copying full bags, leaving each original constraint
and summand in exactly one of its copies and giving
the other copies no tests or summands. This does not
change any geometric assignment or output, nor the width.

For each processed subtree t keep a finite reduced
algebra \(E_t\) with states \((s,a)\) of feasible
separator label s and distinct **inside sum** a;
also keep the inside sum as an explicit element \(a_t\)
of \(E_t\). To form a message, let \(S_i\) denote the
ambient separator to each child i. Construct the reduced
join algebra
\[
  F_t=B_t\otimes_{S_1}E_1\otimes_{S_2}E_2                 \tag{6}
\]
omitting absent children. This can be formed as a tensor
over \(\mathbb F_p\) modulo the balancing relations from
the separator bases. On splitting all rings it matches
exactly those child labels whose boundaries agree with
the bag label; hence it is again finite étale, and its
dimension is bounded by that of the ambient tensor.
On this join use the element \(\eta_t+a_1+a_2\), with
zero contribution from an absent child. In \(F_t\) take
the subalgebra generated by this element and the image
of the parent separator. It is \(E_t\): over split
coordinates a subalgebra generated by given coordinate
functions identifies precisely states on which all those
functions agree. For example polynomial interpolation
in finitely many distinguishing coordinates gives the
indicator of each equivalence class. Compute this
subalgebra by multiplying by its fixed list of generators
and closing the linear span starting with 1; dimension
stabilizes in at most \(\dim F_t\) strict enlargements.
The earlier label quotient and message projections may
all be kept as explicit maps for the subsequent lift.
At the root the parent separator is the ground field
and \(E_t=\mathbb F_p[a_t]=\mathbb F_p[Z]/(C)\), with
C the square-free support polynomial of degree r.

There is no blow-up from invisible partial sums. For
each separator state s that occurs in \(E_t\), fix a
single genuine outside completion at that boundary.
It exists by global feasibility of the bag labels.
That completion can be pasted to **any** inside
assignment at s, because remaining compatibility uses
only the separator. It adds one fixed outside scalar
to the inside sum. Addition of a fixed scalar is
injective, so at most r distinct inside sums occur at
any s. Thus \(\dim E_t\le r\dim S_{\rm parent}\),
and building (6) explicitly has polynomial dimension
at fixed width, even before r is known. This argument
would fail if infeasible bag states were retained.

It remains to count. At a leaf the join function is
the constant 1 for each allowed bag label. At a binary
or unary join, pull each child count back to \(F_t\)
and multiply; the result counts the independently
compatible completions of that exact joined label.
The inclusion \(E_t\to F_t\) specifies the projection
to the new boundary/sum state. Sum the join counts over
its fibre by the rule (1). Each original assignment
is counted exactly once: separator restrictions
identify repeated variables rather than creating new
choices, while the bag label and chosen children
uniquely determine an inside assignment. This is the
explicit finite diagram covered by Sections 2–4.
A bound B on each final count is the product over
original variables of their original algebra dimensions,
of polynomial logarithmic length. Once the finite
diagram is built, its actual dimensions and r are known
to choose auxiliary field size and precision.

For each obtained positive m convert the idempotent
\(e_m\) to the root power basis modulo C.
The desired group polynomial \(C_m\) is
\(\gcd(C,e_m-1)\), made monic, since at any distinct
root e_m is 1 exactly on the relevant label.
This also holds in characteristic two. Thus the output
identifies exact large positive multiplicities even
when all are zero modulo p, with no finite-field
factorization and total degree r. This completes (2).

## 6. Boundaries

The method lifts the **reduced state diagram**, not an arbitrary
nonreduced algebra structure from characteristic p to characteristic
zero. It counts distinct geometric points, not local Artin
lengths, and does not enumerate every root of C over the
algebraic closure. Large root extension degrees are not charged
separately because the representation is by explicit polynomials.
The output-sensitive promise is the actual geometric visible
support; the algorithm is not given a support bound and does not
certify a small bound by looking only at modular counts.
