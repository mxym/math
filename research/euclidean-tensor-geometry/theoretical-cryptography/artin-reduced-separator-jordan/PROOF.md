# Full Jordan spectra through reduced separators

The length-weighted spectrum of an additive observation counts all
nilpotent dimensions over each visible value but forgets their Jordan
blocks. We show that reduced separators allow all block multiplicities
to be obtained in essentially the same output-sensitive regime,
without constructing the global vector space.

## 1. Model and theorem

For each variable v let A_v be a nonzero finite commutative unital
rational algebra, given by its rational multiplication table,
basis and unit. Let \(A_S=\bigotimes_{v\in S}A_v\), with
\(A_\varnothing=\mathbb Q\). As input give a tree decomposition
with bags \(B_t\), of width at most a fixed w, satisfying running
intersection. Each bag specifies finitely many generators of an
ideal \(J_t\subset A_{B_t}\) and an element
\(\eta_t\in A_{B_t}\). Build
\[
 R=A_V/\sum_t J_t A_V,\qquad
 \eta=\sum_t\eta_t\text{ in }R.
\]
The given ambient separator algebra \(A_{B_t\cap B_u}\) on
**every input edge** is assumed reduced. The bag algebras,
their constraints, and the final R need not be reduced or
monogenic. Zero quotients are permitted.

Let \(r\) be the number of distinct complex eigenvalues of
multiplication by η on R, not given as input, and L the explicit
binary input size. There is a deterministic algorithm, polynomial
in \(L\) and \(1+r\) at fixed w, returning
\[
 C(Z)=\prod_{\lambda}(Z-\lambda)
 \quad\text{and}\quad
 B_j\in\mathbb Q[Z]/(C)\quad(1\le j\le M),                   \tag{1}
\]
where \(B_j(\lambda)\) is the number of complex Jordan blocks
of size exactly j at eigenvalue λ. The algorithm computes a
polynomially bounded integer M that bounds every block size.
For R=0 return C=1 and zero data. For rational elementary
divisors, factor C over \(\mathbb Q\); each monic irreducible
factor g gives \(B_j\bmod g\) copies of \(g(Z)^j\), specified
with binary multiplicities. This does not return a Jordan basis
or construct the full matrix, which can have exponential
size. It does not impose any real-root hypothesis and does
not construct a global splitting field.

We use the fixed existing **length-weighted spectrum theorem**
[WS]: for additive observations on explicitly supplied bounded
width tree decompositions of such finite algebras, *monogenic*
ambient separators suffice to compute (in the same sense)
the support and the total geometric scheme length of each
observable fibre. Although that theorem includes nonreduced
separators, it makes no Jordan assertion. Our transformation
requires reduced original separators because it adds a
nilpotent coordinate to each of them.

## 2. Separate each local semisimple part at small dimension

At each original bag define \(a_t=\eta_t\) **before** reduction
by its constraints. Let \(m_t(X)\) be its rational minimal
polynomial in the explicit algebra \(A_{B_t}\); it is computable
by linear dependence among consecutive powers beginning at 1.
Write \(m_t=\prod_i f_i^{e_i}\) with distinct monic irreducible
\(f_i\in\mathbb Q[X]\), and \(d_t=\max_i e_i\).
Use polynomial bit univariate factorization over \(\mathbb Q\).
There are polynomially many coefficients and their bits are
polynomial in L: the bag dimension is polynomial at fixed w,
and at most that many powers of a fixed rational matrix are used.

There is a particularly simple rational construction of the
additive Jordan–Chevalley decomposition here. For
\(K_i=\mathbb Q[\alpha_i]=\mathbb Q[X]/(f_i)\), the map
\[
 \mathbb Q[X]/(f_i^{e_i})
 \longrightarrow K_i[U]/(U^{e_i}),
 \qquad X\longmapsto\alpha_i+U                              \tag{2}
\]
is an isomorphism of rational algebras. In fact,
\(f_i(\alpha_i+U)=U\cdot(\text{unit})\) by separability;
a polynomial prime to \(f_i\) maps to a unit by its
nonzero constant term in \(K_i\). Therefore its multiplicity
in \(f_i\) is exactly the U-order up to truncation, proving
injectivity. The dimensions agree. Applying CRT to the source,
the combined map from \(\mathbb Q[X]/m_t\) is an isomorphism
to the displayed product. Solve a single rational linear
system for the preimage \(c_t(X)\) of the tuple
\((\alpha_i)_i\). Matrix entries are from truncated binomial
expansion and reduction by the f_i, with at most \(\deg m_t\)
powers and fixed common denominators to polynomial exponents.
Thus elimination has polynomial bit complexity; iterative
estimates on height growth are not required.
Set
\[
 \sigma_t=c_t(a_t),\qquad n_t=a_t-\sigma_t .
\]
Then \(\sigma_t\) has a square-free annihilator and
\(n_t^{d_t}=0\), as follows componentwise from (2).

In the global commutative quotient, put
\(\sigma=\sum_t\sigma_t\), \(N=\sum_t n_t\),
and \(M=1+\sum_t(d_t-1)\). Multiplication by σ is
semisimple over \(\mathbb C\): its commuting summands
are diagonalizable, so diagonalize simultaneously.
N is nilpotent with \(N^M=0\), by the multinomial
expansion and pigeonhole. They commute and \(\eta=\sigma+N\).
At a geometric point of R the evaluations of η and σ coincide.
On the complex σ-eigenspace \(\lambda\), the η operator
is \(\lambda I\) plus multiplication by N.
The same nilpotent bound M applies to any partial
sum of the \(n_t\), in the global algebra before constraints
as well as afterwards. This is a polynomial bound even
when \(\dim R\) is exponential.

## 3. A bounded-width realization of the quotients by N powers

For \(1\le j\le M\) we need the weighted additive spectrum of
\[
                       R/(N^j)                             \tag{3}
\]
with additive observable σ as above, without writing N^j
as a generator on **all** variables. The following uses
only local constraints and a single extra algebra per separator.

First arrange that the rooted decomposition has at most two
children at every node. A standard duplication of whole bags
can fail our reduced condition, so do **not** do that when a
bag contains nonreduced variables. By injectivity of tensoring
over \(\mathbb Q\) with a nonzero unital algebra, a nilpotent
from a variable remains a nonzero nilpotent on any separator
containing it. In the original tree any nonreduced variable
therefore occurs in exactly one bag: occurrence in two bags
would give occurrence in an edge separator along their path.
Replace an original node t by a rooted binary fan of copies
of the subset \(B_t^{\mathrm{red}}\) of its reduced-variable
indices; include enough branches for its former children
and one more branch ending in the original full bag. Put its
original \(J_t,\sigma_t,n_t\) only at that full bag. Its
full bag is now a leaf of the new decomposition. Reconnect
a child's fan root through its designated parent-side fan
branch. For one or zero former children the fan can be a
single root with the necessary children. Thus the number of
bags grows linearly; all original reduced-variable occurrences
remain connected, and any nonreduced variable still occurs
once. Any fan copy or connecting intersection contains only
reduced variables, and its tensor is reduced in
characteristic zero. Empty bags and frontiers are allowed.
No original ideal has been changed or duplicated. Put local
default \(J=0,\sigma=0,n=0\) at purely auxiliary fan nodes.

At each node u of this binary decomposition introduce a new
variable \(T_u\) with explicit algebra
\(\mathbb Q[T_u]/(T_u^M)\). Enlarge bag u by \(T_u\) and
the at most two variables \(T_v\) of its children.
In the enlarged bag put the equation
\[
                T_u=n_u+\sum_{v\text{ child of }u}T_v.      \tag{4}
\]
In the root bag \(u_0\) impose \(T_{u_0}^j=0\), except
this is redundant at \(j=M\). Keep all original ideal
constraints. The additive observable is still the sum of
the \(\sigma_u\), evaluated in their local ambient algebras.
Running intersection holds: each \(T_u\) occurs in precisely
its bag and, for nonroot u, the parent bag. The separator on
the edge into u is
\[
               E\otimes_{\mathbb Q}\mathbb Q[T_u]/(T_u^M)
                                                                  \tag{5}
\]
where E is an old reduced intersection.
This is monogenic. Indeed choose an element \(a\in E\)
that takes different values under all its geometric characters:
such choices exist over \(\mathbb Q\) by avoidance of a finite
union of proper subspaces. Over \(\mathbb C\), (5) is a
product of \(\mathbb C[T_u]/(T_u^M)\), and \(a+T_u\) has
distinct constant terms on the factors, with minimal
polynomial \(\prod_x(Z-a(x))^M\); by CRT it generates the
full product. The rational algebra it generates consequently
has full dimension. So this proves exactly the ambient
hypothesis needed for [WS], including nonsplit E.
Bag width increases by at most three and dimensions remain
polynomial because M and the number of appended variables
per bag are polynomially bounded and constant, respectively.
All new multiplication tables and generators are explicit,
of polynomial binary length.

Let \(N_u\) be the partial sum of the original n_t over full
bags in the new subtree of u. Each satisfies \(N_u^M=0\)
by the argument in Section 2. Sending \(T_u\mapsto N_u\)
and each old variable to its image in (3) defines a
surjective homomorphism from the enlarged constrained
algebra to (3): the truncations, (4) and root constraint
are all respected. Conversely in the enlarged quotient
(4) inductively expresses \(T_u\) as \(N_u\),
so inclusion of original variables is surjective and
annihilates the original constraints and \(N^j\).
These homomorphisms are mutual inverses on all generators.
This is an algebra **isomorphism**, not just a bijection
of geometric points; it preserves the original σ observation.
In particular one should not represent (3) by keeping only
point tests or using truncated powers of η directly.

## 4. Length differences give the full block profile

For \(j=1,\ldots,M\) run [WS] on the preceding instance.
Let \(m_j(\lambda)\) be its total geometric fibre length
at value λ of σ, and work in the single algebra
\(E_C=\mathbb Q[Z]/(C)\) representing these functions.
All supports are exactly the same: the affected ideal
\((N^j)\) is nilpotent, so no maximal ideal is removed,
and σ has the same values on all points as η. If the
support is empty every quotient and R are zero. Take
\(m_0=0\) and \(m_{M+1}=m_M\).

Over \(\mathbb C\), \(R\) is the product of its Artin
local factors. The eigenspace of σ at λ is the sum
of the factors with \(\sigma(x)=\lambda\); on a local
factor a semisimple multiplication with that sole
eigenvalue is the scalar λ. The component of
\(R/(N^j)\) at λ is the cokernel of multiplication
by \(N^j\) on this eigenspace. One nilpotent block
of size b contributes \(\min(j,b)\) dimensions to
that cokernel. Therefore
\[
 m_j(\lambda)-m_{j-1}(\lambda)
   =\#\{\text{blocks at }\lambda\text{ of size at least }j\},
\quad
 B_j=2m_j-m_{j-1}-m_{j+1}.                                   \tag{6}
\]
All arithmetic is rational in \(E_C\). Each \(B_j\) is
constant on the conjugate roots of a rational irreducible
factor of C; reading its remainder on that factor
gives a nonnegative integer. A complex Jordan block
of length j for each conjugate of that factor corresponds
to one rational elementary divisor \(g^j\), as also
follows by complexifying \(\mathbb Q[Z]/(g^j)\).
This proves (1). The size of a multiplicity is bounded
by \(\dim R\), whose logarithm is at most the sum of
the logarithms of the variable dimensions. There are
only M calls of polynomial binary input size with the
same support size r. Formula (6) and the rational
algebra operations preserve the desired bit bound.

## 5. Exact boundary of the argument

One cannot substitute a general monogenic original separator
in (5). For example
\[
 (\mathbb Q[X]/(X^2))\otimes(\mathbb Q[T]/(T^2))
\]
is local with residue \(\mathbb Q\) and maximal-ideal
cotangent dimension two, so it cannot be generated by one
element. The cotangent dimension of a finite monogenic
local rational algebra of residue \(\mathbb Q\) is at most one.
This is a barrier to this reduction, **not** a complexity
lower bound for the full Jordan-profile problem with
nonreduced monogenic original separators. For unrestricted
nonmonogenic separators the previously obtained hard total
length cases [SL] already imply hardness of the full profile:
take the constant zero observation, for which the number
of size-one blocks is the entire length. There is no
analogous hardness assertion made here at reduced separators.

The increment over existing work is the bounded-width
localization of every global quotient by a *single*
nilpotent power while staying in the known monogenic
separator regime. Jordan block reconstruction from rank
or quotient dimensions and the local semisimple decomposition
are classical. Direct computations on explicitly given
algebras or special free tensor products are different
from the implicit constrained global quotient here.
