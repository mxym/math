# Exact algebraicity and degrees of weighted Hahn Frobenius rays

Let \(K\) be a field of characteristic \(p>0\), let \(B\le A\)
be ordered abelian groups, and put \(F=K((B))\). Choose a
**finite** list of distinct negative \(b_i\in B\setminus pB\),
\(1\le i\le s\), such that every \(b_i/p^n\) belongs to \(A\).
For arbitrary coefficient streams \(c_{i,n}\in K\), set
\[
 y_i=\sum_{n\ge1}c_{i,n}t^{b_i/p^n},\qquad
 x=\sum_i u_i y_i,\qquad u_i\in F^\times.                      \tag{1}
\]
The sums in (1) are Hahn series. Each ray's exponents increase,
and a finite union of well-ordered sets is well ordered.
Different rays may have identical classes modulo \(B\) at
every depth, and the weights \(u_i\) may be arbitrary Hahn
series over \(B\). Their exponents as exact group elements
along the underlying unweighted rays are distinct: an equality
at unequal depths would make one of the \(b_i\) divisible by
\(p\) in \(B\). The class of \(b_i/p^n\) has exact order \(p^n\)
modulo \(B\), by the same primitiveness assumption. Zero
coefficient entries, including zero streams, are permitted.

## 1. Results

A stream has an **eventual linearized recurrence** if there are
not all zero \(a_j\in K\), \(0\le j\le r\), and a cutoff \(N\)
such that
\[
                      \sum_{j=0}^r a_j c_{n+j}^{p^j}=0
                                 \quad(n\ge N).              \tag{2}
\]
This is a Frobenius-twisted recurrence, not in general an
ordinary shift recurrence.

* The weighted sum \(x\) is algebraic over \(F\) if and only
  if **every** stream has (2). For the unweighted sum the
  streams then have a single shared recurrence, valid starting
  at \(n=1\). If \(L(X)=\sum_j a_jX^{p^j}\) is the monic
  recurrence of least order valid for all streams starting
  there, the exact minimal polynomial of the unweighted sum
  is \(L(X)-L(x)\). Its degree is \(p^r\) for \(r=\operatorname{ord}L\);
  its inseparable degree is \(p^e\) for the least occupied
  Frobenius index \(e\) of \(L\).
* For a weighted algebraic sum the exact degree is also a
  power of \(p\). After extending the constants to their
  algebraic closure, each ray splits into a separable ray and
  a finite purely inseparable prefix. The separable fields
  for the distinct primitive exponents are linearly disjoint,
  even when their support classes agree at every depth.
  Section 4 gives the exact degree from the translation image
  of their product and the exponent of the residual weighted
  prefix; it works also when that prefix cancels.
* For finite \(K\), algebraicity is equivalent to ultimate
  periodicity of each stream. When the streams are supplied
  by ordinary finite-dimensional linear generators over
  \(K=\mathbf F_{p^f}\), there is a deterministic polynomial
  bit algorithm for the exact sparse minimal polynomial of
  the unweighted sum and for exact total and inseparable
  degrees of monomial-weighted sums, with arbitrary repeated
  anchors \(u_i=t^{a_i}\), \(a_i\in B\). It does not need a
  splitting field or enumerate conjugates. The recorded field
  degrees may be exponentially large as integers.

The case of a single ordinary rank-one ray is classical:
Vaidya's criterion, generalizing Huang and Stefănescu, and
the minimal additive polynomial in that setting are prior
[V, K]. The point here is exact isolation under multiple
possibly overlapping rays and arbitrary Hahn multipliers,
then independent normalization of their separable characters
and the explicit finite-generator calculation. No claim is
made for all wild Hahn supports or for an arbitrary encoding
of a Hahn multiplier.

## 2. Isolating a ray despite coincident quotient classes

For an algebraic \(x\), finite-dimensional linear dependence
gives
\[
                       \sum_{j=0}^r f_j x^{p^j}=0,
                            \qquad f_j\in F                 \tag{3}
\]
with not all \(f_j\) zero (Ore's additive-multiple argument [K]).
In the Hahn field taking a Frobenius power acts on coefficients
and exponent monomials separately. This follows by grouping
the finitely many coefficient summands into cyclic rotation
orbits at the first \(p\)-th power. Thus the \(i\)-th ray in
the \(j\)-th summand of (3) has multiplier \(f_{j,i}=f_j u_i^{p^j}\).
Choose \(\lambda\in B\) to be the least valuation of all
nonzero \(f_{j,i}\), and choose any \(i\) for which some
\(f_{j,i}\) has this valuation.

Fix a positive depth \(n\). The coefficient at
\(\lambda+b_i/p^n\) in (3) could arise from ray \(\ell\)
after \(j\) Frobenius steps only from the source depth \(n+j\).
Indeed adding a multiplier exponent from \(B\) does not
change the exact class order \(p^n\), and Frobenius reduces
a depth \(m\) class to order \(p^{\max(m-j,0)}\).
Consequently that contribution uses the coefficient of \(f_{j,\ell}\)
at the exponent
\[
                          \lambda+(b_i-b_\ell)/p^n.           \tag{4}
\]
Read the coefficient as zero if the exponent is not in \(B\).
When \(b_i-b_\ell<0\), (4) is smaller than \(\lambda\),
so the coefficient is zero. When \(b_i-b_\ell>0\), the
sequence in (4) strictly decreases as \(n\) grows. Well-ordering
of the multiplier support permits at most finitely many
of those exponents. This does not require Archimedean order,
or that the quotient classes of distinct rays eventually
become distinct. There are finitely many \(\ell,j\), so
beyond one cutoff only the terms with \(\ell=i\) remain.
Their coefficients \(a_j=[t^\lambda]f_{j,i}\) give (2),
and one is nonzero by the choice of \(i\).

For an unweighted sum, \(f_{j,i}=f_j\) and the same \(\lambda\)
works for every \(i\), so one recurrence and a common cutoff
result. For a weighted sum this first finds one algebraic ray,
as is shown next. Subtract its weighted contribution, which
lies in an algebraic extension of \(F\). The remaining sum is
algebraic again. Induction on the finite number of rays
therefore gives the necessity of (2) for all. This argument
does not claim that one scalar recurrence can be read directly
from the weighted sum while holding fixed its \(f_{j,i}\)
across all channels.

For sufficiency, apply the polynomial \(P(X)=\sum_j a_j X^{p^j}\)
from (2) to a ray. The coefficient at \(b_i/p^n\) in the part
outside \(B\) is exactly the left side of (2) at \(n\). Hence
only finitely many depths \(n<N\) may remain and raising to
\(p^{N-1}\) puts the result in \(F\). This is a nonzero
linearized polynomial relation with a constant term in \(F\).
Each ray is algebraic and so is the finite weighted sum.
In exactly the same way, an eventual *common* recurrence
gives a full common recurrence after taking the power
\(p^{N-1}\) of its linearized polynomial; as a recurrence this
shifts the indices \(j\) by \(N-1\) and raises its coefficients
to \(p^{N-1}\). Conversely a linearized polynomial with
coefficients in \(K\) maps an unweighted sum into \(F\) if
and only if its recurrence vanishes on **every** coefficient
stream from \(n=1\). Here the distinct exponents matter as
exact group elements, not as cosets. Even at a possible
coincident quotient class there is no exact-exponent
cancellation between different rays for a constant multiplier.

## 3. Least recurrence and exact minimal polynomial

Write \(X_0=\sum_i y_i\). Let \(L\) be the monic linearized
polynomial of least order mapping \(X_0\) into \(F\). It exists
by Section 2 in the algebraic case. It is unique, as differences
of two monic recurrences of the same order have smaller order.
The order is the largest \(j\) in \(\sum_j a_j X^{p^j}\).
The zero case uses \(L(X)=X\).

Pass to \(F_*=\overline K((B))\) in a common Hahn field.
By [HT, §4], the degree of any algebraic series with its
coefficients in \(K\) is unchanged by that coefficient
enlargement. The reason is that a finite extension in a
same-coefficient Hahn field has degree equal to the size of its
value quotient; different value cosets still give that many
linearly independent elements over the enlarged base. Thus the
minimal polynomial over \(F\) stays irreducible over \(F_*\).
The algebraic closure of the constants does not shift any
coefficient exponent of \(X_0\).

All distinct roots of \(L(X)-L(X_0)\) in an algebraic closure
are \(X_0+\eta\), with \(\eta\) a zero of \(L\) in \(\overline K\).
Let \(p^k\) be the actual inseparable degree of \(X_0\) over \(F_*\).
Its separable power \(Y=X_0^{p^k}\) has all conjugates of the
form \(Y+\eta^{p^k}\), so they belong to \(F_*(Y)\). The
Galois group of \(F_*(Y)/F_*\) is therefore an additive
subgroup of translations by constants. Write \(V\subseteq
\overline K\) for those translations of \(Y\). The monic
polynomial vanishing on a finite \(\mathbf F_p\)-space \(V\)
is linearized: adding a one-dimensional span to a subspace
with vanishing polynomial \(Q\) replaces it by
\(Q(X)^p-Q(a)^{p-1}Q(X)\), where \(a\) is the new vector.
This is the usual additive root-space fact [O]. Let \(Q_V\)
be this polynomial. Then \(Q_V(Y)\) is Galois invariant
and belongs to \(F_*\). Consequently
\[
                      Q_V(X^{p^k})
\]
is a monic linearized polynomial of degree exactly
\([F_*(X_0):F_*]=p^k|V|\) mapping \(X_0\) into \(F_*\).

The constant-coefficient relation just obtained descends
to \(K\), not merely to arbitrary Hahn coefficients. At its
specified order, the requirements that the off-\(B\)
coefficients vanish are rows of a linear system with entries
in \(K\) and finitely many column unknowns. Even with an
infinite row set its row span has a finite \(K\)-basis. A
monic solution of the system over \(\overline K\) exists, so
Gaussian elimination with the same rows plus the leading-one
condition gives one over \(K\). This now maps \(X_0\) into
\(F\) with degree the original field degree. Hence the
monic least \(L(X)-L(X_0)\) is the actual minimal
polynomial. An additive polynomial's least occupied
Frobenius index is precisely its inseparability exponent
in the minimal-polynomial form \(M(X^{p^e})\) with
\(M'\ne0\). This proves the degree assertions in Section 1.
The same argument applies to each ray separately.

## 4. Separable translations and exact degrees of weighted sums

We work temporarily over \(F_*\); by the same coefficient
enlargement argument the total and separable degrees of \(x\)
are unchanged. For ray \(i\), let \(L_i\) be the monic
least-order recurrence of its own stream from \(n=1\).
Write \(r_i\) for its order and \(e_i\) for its least occupied
index. Put \(s_i=r_i-e_i\). Write
\[
          L_i(X)=Q_i(X)^{p^{e_i}},\qquad Q_i'\ne0,            \tag{5}
\]
taking inverse Frobenius of the coefficients in \(\overline K\).
Here \(Q_i\) is monic linearized of order \(s_i\);
it is the identity polynomial if the indicated order is zero.
Taking \(p^{e_i}\)-th roots in the recurrence shows that the
original stream satisfies the recurrence of \(Q_i\) for
\(n>e_i\). Since its coefficient of \(X\) is nonzero, solve
that recurrence **backwards** at \(n=e_i,e_i-1,\ldots,1\),
leaving all later entries unchanged. Denote the resulting
separable ray by \(z_i\) and the difference by \(h_i=y_i-z_i\).
Thus \(h_i\) is supported only at depths \(\le e_i\), and
\(h_i^{p^{e_i}}\in F_*\). The new ray satisfies
\(Q_i(z_i)\in F_*\), hence is separable. The two fields
\(F_*(z_i^{p^{e_i}})\) and \(F_*(y_i^{p^{e_i}})\) agree
because their generators differ by an element of \(F_*\).
A separable generator and its Frobenius power give the same
field (over that power it would be both separable and purely
inseparable). Hence the degree of \(z_i\) is exactly \(p^{s_i}\).
Its polynomial \(Q_i(X)-Q_i(z_i)\) is therefore minimal,
and its Galois group is the full constant translation space
\(V_i=\ker Q_i\subset\overline K\).

**Independence of the separable fields.** For each
\(\mathbf F_p\)-valued character \(\chi:V_i\to\mathbf F_p\),
choose a linearized interpolation polynomial \(R_\chi\)
with coefficients in \(\overline K\) that agrees with
\(\chi\) on \(V_i\). Indeed on a basis of \(s_i\) vectors
the evaluation map for polynomials of order \(<s_i\)
is an isomorphism: if a polynomial there vanishes on
the basis, linearity forces it to vanish on \(p^{s_i}\)
vectors, more than its degree. The case \(s_i=0\) is
vacant. The element \(w=R_\chi(z_i)\) is shifted by
exactly \(\chi\) under the Galois group of its ray field,
so \(w^p-w\in F_*\). The only off-\(B\) exponents of \(w\)
lie on the original ray \(b_i/p^n\), by Frobenius and
primitiveness. Their coefficients \(w_n\) must satisfy
\(w_{n+1}^p=w_n\) in order that \(w^p-w\) have no such
exponents. Consequently its Artin–Schreier class in
\(F_*/\wp F_*\) is represented by
\[
                         w_1^p t^{b_i}.
\]
To check this, subtract from \(w\) its off-\(B\) ray
\(\sum_{n\ge1}(w_1^p)^{p^{-n}}t^{b_i/p^n}\), whose
\(\wp\)-image is that monomial by direct telescoping.
When \(\chi\ne0\), \(w\notin F_*\), so \(w_1\ne0\).
The \(\mathbf F_p\)-linear spaces of such monomial classes
for different \(i\) are independent. Indeed for any
nonzero sum of their negative primitive monomials, the sum
of the corresponding off-\(B\) rays is a root of its
Artin–Schreier equation, and no constant translate of it
lies in \(F_*\); the exact ray exponents are disjoint.
Thus no such sum is in \(\wp F_*\). This is also the scalar
relative support test of [ASW, §2].

By Artin–Schreier duality [KW, §3], every elementary abelian
extension's character space is the subspace of classes of
its scalar degree-\(p\) equations. The classes just computed
are their whole character spaces: \(w\) realizes every
\(\chi\), and taking such cocycles is the character pairing.
The compositum therefore has Galois group \(\prod_i V_i\),
because its character space is their direct sum. This
proves linear disjointness for all the distinct primitive
rays, not just rays with distinct initial coset directions.
For the trivial fields this says the empty translation
space contributes degree one.

Now put \(z=\sum_i u_i z_i\) and \(h=\sum_i u_i h_i\).
As \(u_i\in F\) and the \(h_i^{p^{e_i}}\in F_*\),
\(h\) is purely inseparable over \(F_*\) and
\[
   p^e=\min\{p^j:h^{p^j}\in F_*\}
\]
is its inseparable degree. The Galois orbit of \(z\) in
the separable compositum is exactly the set of translates
by the \(\mathbf F_p\)-space
\[
            V(u)=\left\{\sum_i u_i\eta_i:\eta_i\in V_i\right\}
                                 \ \subseteq F_* .           \tag{6}
\]
In particular its degree is \(p^{\dim_{\mathbf F_p} V(u)}\).
Since \(x=z+h\), its inseparable degree is exactly \(p^e\):
a smaller separable power, after subtracting the same power
of \(z\), would make a purely inseparable element separable,
and hence base-valued. At level \(e\) the separable
field is \(F_*(z^{p^e})=F_*(z)\). Thus the original degree is
\[
                  [F(x):F]=p^{\,e+\dim_{\mathbf F_p}V(u)}.    \tag{7}
\]
This formula is a structural characterization for arbitrary
Hahn weights, not a complexity claim about their representation.
The exponent \(e\) can equivalently be read from the
\(p\)-height of the occupied support classes of \(h\).
Even in the separable case, normality over the original
constants is not automatic. If \(x\) is separable, its
conjugates over \(F_*\) are \(x+V(u)\) and are all
of its distinct conjugates over \(F\), by degree preservation.
Thus \(F(x)/F\) is normal if and only if \(V(u)\subseteq F\):
an element of \(F_*\) lying also in \(K((A))\) must be in
\(F\), by coefficient and support comparison. Equivalently
each \(V_i\subseteq K\), since the independent product lets
one translate just one ray and each \(u_i\ne0\).
No analogous normality assertion is made without the
separability condition on \(x\).

For monomial weights \(u_i=t^{a_i}\), grouping by equal
anchors \(a_i\) gives
\[
 \dim_{\mathbf F_p}V(u)
      =\sum_a \dim_{\mathbf F_p}\!\left(\sum_{i:a_i=a} V_i\right).
                                                               \tag{8}
\]
Distinct anchor monomials are independent over \(\overline K\).
When all anchors differ, (8) is simply \(\sum_i s_i\).
After weighting the prefixes, combine equal exact exponents
\(a_i+b_i/p^n\) before reading \(e\): all occupied exponents
at depth \(n\) have order exactly \(p^n\) modulo \(B\).
This is why cancellations at a highest depth can reduce
the inseparable degree even when all anchors differ.

## 5. Finite coefficients and a bit-time calculation

If \(K\) is finite, a recurrence of order \(r\ge1\) with
nonzero top coefficient determines the next entry from
the preceding \(r\) entries using inverse Frobenius.
There are only finitely many length-\(r\) states, so the
eventually recurring stream is ultimately periodic. For order
zero the tail is all zero and the conclusion is the same.
Conversely choose a common period of the finitely many
tails and a multiple of \(f=[K:\mathbf F_p]\). A shift by
that integer, with the corresponding Frobenius twist, equals
the original stream on the tails. This gives (2).
This equivalence is not a bit bound on reading arbitrary
automatic or infinitely encoded streams.

For the complexity claim take each stream specified by
\[
              c_{i,n}=\ell_i M_i^{n-1}v_i,
                  \quad M_i\in K^{d_i\times d_i},\quad n\ge1,
\]
over an explicitly represented \(K=\mathbf F_{p^f}\), with
ordinary polynomial-time exact field operations. For locations
one may take \(B=\mathbb Z^d\) with explicit signed exponents
and \(A=B[1/p]\), and use any fixed ordered lattice chart.
The supplied rays must be distinct negative primitive vectors;
these tests are direct on that chart. More generally the
same bit argument uses explicit integer coordinates for
the needed exponent additions, powers, and comparisons.

Put \(D=f\sum_i d_i\). For fixed \(i,j\) the sequence
\(n\mapsto c_{i,n+j}^{p^j}\) is generated with the matrix
\(\varphi^j(M_i)\), where \(\varphi(a)=a^p\). Thus each such
sequence is annihilated by the product of the \(f\) ordinary
characteristic polynomials of \(\varphi^j(M_i)\) for
\(0\le j<f\), a monic shift recurrence of degree \(f d_i\).
This follows directly from Cayley–Hamilton and the fact
that \(\varphi^f=1\). For each ray a linear combination of
all these columns vanishes if its first \(f d_i\) terms
vanish. The joint column space of the streams has dimension
at most \(D\). Test initial columns indexed by \(0\le j\le D\)
on rows \((i,1\le n\le f d_i)\) with entries
\(\varphi^j(c_{i,n+j})\). The first dependence gives the
least monic \(L\) by ordinary linear algebra. The constant
term \(L(x)\) in the unweighted model comes only from
terms at source depth \(n\le j\), giving exponents
\(p^{j-n}b_i\) in \(B\); these are explicitly collected
with their coefficients. The output exponents \(p^j\)
of the minimal polynomial are encoded in binary.
Computing the rows, coefficients, degrees and binary
exponents takes polynomial bit time in the stated input,
including \(f\), \(\log p\) and the explicit state matrices.

For the weighted monomial case the same construction
first computes each \(L_i\), then uses (5) and the finite
backwards calculation for \(h_i\) to get \(e\) by merging
the polynomially many prefix exponents. This only needs
inverse Frobenius in \(K\), since \(K\) is perfect.
For each anchor, compute the dimension of the sum of the
\(V_i\) in (8) without constructing a splitting field.
The monic separable linearized polynomial vanishing on
that sum has coefficients in \(K\): the sum is stable
under the constant-field Galois group. Its order is the
dimension of the sum. It is the monic least common left
composition multiple of the \(Q_i\). In fact right
division by \(Q_i\) writes a polynomial as an additive
composition with \(Q_i\) plus a remainder of smaller
order. Vanishing on \(V_i\) is equivalent to zero
remainder, since a nonzero remainder has degree less
than \(|V_i|\). The standard division step over
\(K[\tau;\varphi]\), where \(\tau\) represents
Frobenius, subtracts an appropriate coefficient times
\(\tau^j Q_i\) to eliminate the leading power [O].
Compute remainders of individual powers and use linear
algebra for the least monic relation common to all
remainders at the anchor. The search bound is
\(\sum_{i:a_i=a}s_i\). All sizes are polynomial in \(D\).
This proves polynomial bit computation of (7) and the
inseparable degree on the whole monomial-anchor input,
including repeated anchors. No claim is made that a
fully expanded weighted minimal polynomial has
polynomially many terms.

The factor \(f\) in the stream dimension bound is real,
even for one ray. Choose \(c_n=\alpha^{n-1}\) for
\(\alpha\in K^\times\) of full degree \(f\) over
\(\mathbf F_p\). Its first \(f\) twisted shifts have
distinct exponential bases \(\alpha^{p^j}\) and
nonzero coefficients, so are independent by a
Vandermonde matrix. Its \(f\)-th twisted shift is
\(\alpha^f\) times the original. Thus the ordinary
one-state stream has exact additive order \(f\)
and gives degree \(p^f\).

## 6. Deep overlaps and disappearing prefixes

For a same-coset example let
\(B=\mathbb Z\oplus\mathbb Z[1/p]\) in lexicographic order,
\(A=\mathbb Z[1/p]^2\), with \(b_1=(-1,0)\) and
\(b_2=(-1,1)\). The two rays have the same classes
modulo \(B\) at every positive depth. Let \(y_1,y_2\)
have the constant stream \(1\), so that
\(y_i^p-y_i=t^{b_i}\). The distinct primitive monomials
give independent Artin–Schreier classes as in Section 4.
Nevertheless \(y_1+y_2\) has degree \(p\), since its
translation image is the one-dimensional sum of the
two copies of \(\mathbf F_p\). In contrast
\(y_1+t^{(0,1)}y_2\) has degree \(p^2\) by its two
distinct anchors. The packing of exponents into
quotient classes therefore does not determine degree.

For a pure-prefix cancellation, use \(B=\mathbb Z^2\),
\(A=B[1/p]\), \(a_1=0,a_2=(0,1)\),
\(b_1=(-1,0),b_2=(-1,-p)\). With the constant-tail
separable rays \(z_i\) on these \(b_i\), take
\(y_1=z_1+t^{b_1/p}\) and \(y_2=z_2-t^{b_2/p}\).
Each alone has inseparable degree \(p\). The two
head terms of the weighted sum cancel exactly,
because \(a_2+b_2/p=b_1/p\). The resulting sum
is separable and has degree \(p^2\).
This shows that taking the maximum of the individual
inseparable degrees without checking head cancellation
would give an incorrect answer.
