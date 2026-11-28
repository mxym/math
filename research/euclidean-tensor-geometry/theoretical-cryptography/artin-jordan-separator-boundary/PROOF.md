# Reduced versus nonreduced separators for full Jordan spectra

A reduced separator is not just a technical restriction of the
nilpotent-accumulator algorithm. Even one fixed, quadratic monogenic
nonreduced separator suffices to make the exact Jordan block spectrum
hard, although its visible support and total scheme length are trivial.

## 1. Setting and dichotomy

Use the bounded-width finite rational commutative-algebra system:
variables have explicit finite unital algebra tables, a tree of bags
is supplied, each bag has local ideal constraints and an additive
observable, and the global algebra is the quotient by the extended
local ideals. The full Jordan spectrum means the number of blocks of
each size at each complex eigenvalue of multiplication by the
observable, with counts in binary. In particular this is not a
request for a basis or an expanded matrix.

The positive result [J] gives the full spectrum with deterministic
bit cost polynomial in explicit input length and the number of
distinct visible eigenvalues, at fixed width, when **all ambient
separator algebras are reduced**. We prove the following matching
failure of tractability in the uniform model.

**Theorem.** Fix any nonzero finite commutative unital rational
algebra \(S\) that is not reduced. Computing the exact number of
blocks of size two is \(\#\mathrm P\)-hard, under polynomial
one-query metric reductions, already for width-one path
decompositions with the following restrictions:

- every separator is the same fixed algebra \(S\);
- all pendant variable algebras are the fixed split algebra
  \(\mathbb Q[B]/(B^2-B)\);
- there are no ideal constraints at all;
- the entire multiplication operator is square-zero, so the
  distinct spectrum is exactly \(\{0\}\); its total dimension
  is known explicitly from the number of bags.

For \(S=\mathbb Q[X]/(X^2)\), deciding positivity of the
size-one block count is NP-complete in the displayed restricted
family, and exact computation of that count is
\(\#\mathrm P\)-complete under polynomial metric reductions.
All rational algebra tables have constant dimension. The local
observable coefficients are binary integers; no hardness with a
fixed finite coefficient alphabet is asserted. Consequently any
uniform version admitting repeated use of even one fixed
nonreduced separator has the hardness side, while the version
admitting only reduced separators has [J]. This refers to
permitted separator types in arbitrary supplied instances, not
to deciding that each individual nonreduced instance is hard.

## 2. One shared nilpotent computes a zero-fibre count

Since S is not reduced, some nonzero \(a\in S\) is nilpotent.
If e is its least annihilating positive exponent, then
\(z=a^{e-1}\ne0\) and \(z^2=0\). Fix such a z once and for
all for the selected S. Write \(D=\dim_\mathbb Q S\) and
\(r_z=\operatorname{rank}_\mathbb Q(M_z)\) for the rank
of multiplication by z. Then \(r_z>0\) because \(M_z(1)=z\).
The complex rank is the same, and \(2r_z\le D\).

Given positive integer weights \(w_1,\ldots,w_n\) and a
nonnegative integer target K in binary, introduce a shared
variable with algebra S and private variables with algebras
\(A_i=\mathbb Q[B_i]/(B_i^2-B_i)\). Take bags \(i\)
on a path, each containing the shared variable and its
one private variable. There are no constraints. For an
input with too few bags to have an edge one can pad with
a fixed extra zero-weight private bit (and account for its
factor of two); hardness already holds for n≥2, which
we use below. In bag i take the additive term
\(w_i z B_i\), placing the additional term \(-K z\)
only in the first bag. The global algebra and observable
are
\[
 R=S\otimes\bigotimes_{i=1}^n A_i
      \simeq\prod_{\beta\in\{0,1\}^n}S,\qquad
 \eta=z\left(\sum_iw_i B_i-K\right).
\]
The isomorphism evaluates the split idempotents at their bit
values; the shared nilpotent is **not** evaluated away.
On the factor for \(\beta\), multiplication by η is
\(c_\beta M_z\) with \(c_\beta=\sum_iw_i\beta_i-K\).

If \(c_\beta=0\), this sector has D size-one blocks and no
size-two blocks. Otherwise its square-zero matrix has
\(r_z\) size-two blocks and \(D-2r_z\) size-one blocks:
the size-two count of any square-zero matrix is its rank.
Write \(N\) for the number of subsets of the indexed
weights whose sum is K. The full counts are therefore
\[
             B_2=r_z(2^n-N),\qquad
             B_1=(D-2r_z)2^n+2r_zN.                          \tag{1}
\]
The spectrum is the nonempty singleton \(\{0\}\) and
its entire total length is \(D2^n\), regardless of N.
Every instance obeys running intersection, and every
adjacent separator is exactly the original fixed S.
The description size is polynomial in the subset-sum
input, and all constants from S are fixed.
One exact block-count call gives
\(N=2^n-B_2/r_z\) (or use \(B_1\)).
This is a metric reduction, not a claim of parsimonious
equality of unnormalized block counts. In this restricted
syntactic family both counts are in \(\#\mathrm P\) even for
general fixed S: a witness consists of a subset, followed
by an index below the relevant number of block copies for
that subset, using a fixed number of bits to encode the
index. The qualifying block-copy bound is read from D and
\(r_z\) and the scalar zero test. Thus both counts are
complete under metric reductions in that family.

The counting version of positive binary
subset sum is \(\#\mathrm P\)-hard by the standard no-carry
digit construction [BH, Theorem 4], which is parsimonious here. From a
3-CNF formula use separate base-ten positions for variables
and clauses. For each variable make its two truth-choice
integers with digit 1 at its own position and, in each
clause position, the number of occurrences of its literals
satisfied by that choice. For each clause insert two slack
integers, having respectively digit 1 or 2 at that
position alone. Use target digits 1 at variables and 4 at
clauses. No carry is possible even if both choices of some
variables are selected (the summed contributions of both
choices total at most the clause length, and the slack
total is at most 3). Thus one choice is selected per
variable. A clause with s satisfied literal occurrences
admits slack exactly when \(1\le s\le3\), and for each
such s its slack subset is unique. This matches satisfying
assignments bijectively to indexed subset solutions. All
integers have polynomial binary length. Membership of the
subset count in \(\#\mathrm P\) is immediate.

For the dual numbers take \(z=X\), \(D=2\), \(r_z=1\).
Thus \(B_1=2N\), so testing \(B_1>0\) is precisely
positive subset sum. In this restricted syntactic family
there is an NP witness for positivity, and a counting
witness for \(B_1\) is one satisfying subset together
with one additional free bit. This proves the exact
completeness claims. For general S the positivity of
the **excess above the base** \((D-2r_z)2^n\) gives
the same decision reduction, not necessarily positivity
of \(B_1\) itself.

## 3. Where the difficulty enters

Each private split algebra has two characters, and their
types are all merged in the **same** visible eigenvalue.
There is no exponential number of visible outputs to
charge to an output-sensitive complexity bound.
The additive coefficients act on the same nonzero
nilpotent in the separator, so contributions at different
bags add before the rank is taken. If the separator is
reduced, it becomes a scalar after a geometric label
choice; in the positive theorem it can neither carry this
persistent nilpotent direction nor create this cancellation
of local Jordan contributions. Thus even the simplest
monogenic thick separator sharply separates total spectrum
lengths from full Jordan blocks.

This is ordinary rank of a succinct multiplication matrix,
not tensor rank, hardness of a symbolic basis algorithm,
or a claim about any cryptographic object. For unary weights
and bounded target the particular reduction can instead
be counted by the usual subset-sum dynamic program.
Nothing here asserts worst-case hardness for that
numerically restricted version.
