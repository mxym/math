# Backward Frobenius cores and exact constant descent

Let \(K\) be any field of characteristic \(p>0\). Its perfect core
is \(k=\bigcap_{n\ge0} K^{p^n}\), a perfect subfield since \(p\)-th
roots in a field are unique when they exist. Let \(A\in
\mathrm{GL}_d(K)\), \(d\ge1\), and write \(x^{[p]}\) for applying
Frobenius to every entry. Define
\[
 T(x)=A x^{[p]},\qquad W_T=\bigcap_{n\ge0}T^n(K^d).
 \tag{1}
\]
The intersection is of the **actual images**, not their \(K\)-linear
spans. Over an imperfect field those spans are all \(K^d\), and lose
the information at issue. Over any algebraic extension where \(T\)
is also used, it has the same matrix and the corresponding
coefficient Frobenius.

**Theorem A.** The space \(W_T\) is a \(k\)-vector space of dimension
at most \(d\); every \(k\)-linearly independent family in it is
\(K\)-linearly independent. Frobenius is a semilinear automorphism on
\(W_T\). Thus \(KW_T\) is the largest \(K\)-submodule admitting a
\(K\)-basis in which the Frobenius matrix is over \(k\). In a separable
closure write
\[
 S_T=\{x\in(K^{\mathrm{sep}})^d:T(x)=x\}.
\]
This is the standard \(d\)-dimensional \(\mathbf F_p\)-representation
of \(\operatorname{Gal}(K^{\mathrm{sep}}/K)\). For an algebraic closure
\(\bar k\) of \(k\) inside \(K^{\mathrm{sep}}\) its geometric invariants
are exactly the fixed solutions of \(T\) on the core:
\[
        S_T^{\operatorname{Gal}(K^{\mathrm{sep}}/K\bar k)}
          = (W_T\otimes_k\bar k)^{T=1}.
 \tag{2}
\]
In particular their dimension over \(\mathbf F_p\) is \(\dim_k W_T\).
The dual construction also computes the maximal geometric-constant
quotient, without assuming the representation is semisimple.

**Theorem B.** If \(\nu\) is any discrete valuation of \(K\) trivial
on \(k^\times\), set \(M_\nu(V)=\max(0,\max_i -\nu(V_i))\) for the
entries of any nonempty vector or matrix, with zero contributing
no pole. For all \(x\in W_T\),
\[
               M_\nu(x)\le
          \left\lfloor\frac{M_\nu(A^{-1})}{p-1}\right\rfloor .
 \tag{3}
\]
The factor \(p-1\) is exact uniformly. For \(K=\mathbf F_q(t_1,\dots,t_s)\)
with fixed \(s\), this gives a deterministic polynomial bit-time
algorithm for a basis of \(W_T\), the Frobenius matrix on it, and the
rational canonical form over \(\mathbf F_p\) of arithmetic Frobenius
on (2). The same applies to the dual. Inputs are dense rational
function entries of \(A\) and a finite field specified by its prime
and an irreducible defining polynomial. The bound is polynomial in
their bit lengths, including \(\log p\); no dense expansion through
degree \(p\) or construction of a splitting field is used. This
does not assert a polynomial-time computation of the order of the
resulting finite Frobenius matrix.

**Theorem C (Hahn application).** In a monomial-preserving Hahn
inclusion \(K((B))\subset K((A_{\rm val}))\), let \(b<0\) be
\(p\)-primitive in \(B\), and assume \(b/p^n\in A_{\rm val}\) for
all \(n\), where \(B\le A_{\rm val}\) are arbitrary ordered abelian
groups. An algebraic series on the ray \(b/p^n\), \(n\ge1\), is,
after subtraction of a finite purely inseparable prefix, a finite
\(K\)-linear combination of algebraic series on that ray with
coefficients in \(k\). Its repaired separable ray of least
eventual recurrence order \(r\) has degree \(p^r\) and all
translation constants in \(Kk'\) for a finite Galois \(k'/k\)
computed structurally from the companion core. The precise splitting
field and group, including finite weighted bundles, are given in §5.
If \(k\) is finite, algebraicity of a ray is equivalent to eventual
periodicity of its coefficients even when \(K\) itself is infinite.
In the model of Theorem B, a companion matrix and an explicitly
given lifted initial state can be tested in polynomial bit time for
the existence of an infinite backward ray orbit, and its least
recurrence and arithmetic action can be computed without enumerating
the orbit.

## 1. Descent from actual iterated images

The sets \(T^n(K^d)\) are additive and stable under multiplication by
\(K^{p^n}\), so their intersection is a \(k\)-space. The map \(T\)
takes it onto itself: for \(x\) in the intersection its unique
preimage under \(T\) belongs to every \(T^n(K^d)\), because \(x\)
belongs to \(T^{n+1}(K^d)\). Injectivity follows from invertibility
of \(A\) and of the field Frobenius on its image.

Suppose a \(k\)-independent family from \(W_T\) has a \(K\)-linear
dependence. Choose a minimal finite dependent subset and normalize
its relation so that its last coefficient is 1. The relation is
unique with that normalization. For each \(n\) take the unique
preimages of this subset in \(K^d\) under \(T^n\). They have the same
\(K\)-linear ranks on all subsets: \(T^n\) is an invertible matrix
times entrywise \(p^n\)-th powers, and every nonzero minor remains
nonzero. Their normalized relation therefore pushes forward to
the normalized relation of the original family, with every
coefficient raised to its \(p^n\)-th power. By uniqueness every
original coefficient lies in \(K^{p^n}\) for all \(n\), hence in
\(k\), a contradiction. This also proves the dimension bound.
Since \(T\) is bijective on \(W_T\), its matrix in a \(k\)-basis
is invertible over \(k\). Conversely the \(k\)-span of a basis of
any submodule with its matrix over \(k\) has all iterated
preimages, because \(k\) is perfect. It is therefore contained in
\(W_T\). This proves the maximality assertion as a \(K\)-submodule.

## 2. Relation to geometric invariants

The standard fixed-vector construction is recalled for clarity.
The equations \(T(x)=x\) can be written
\(x_i^p=(A^{-1}x)_i\). Their leading monomials \(x_i^p\) are
pairwise coprime in any total-degree-compatible term order,
so the equations form a Gröbner basis by the relatively prime
leading-monomial criterion. Hence the coordinate algebra has
basis the monomials with each exponent less than \(p\), and
dimension \(p^d\). The Jacobian \(-A^{-1}\) is invertible.
Thus the algebra is finite étale and over a separable closure
its points form an additive group of size \(p^d\), closed under
\(\mathbf F_p\)-scalars. To check that an \(\mathbf F_p\)-basis
is also a field basis, apply \(T\) to any minimally dependent
list of fixed vectors, normalizing the last relation coefficient.
The new coefficients are the \(p\)-th powers of the old ones,
hence the old coefficients must be in \(\mathbf F_p\). The same
argument applies over \(k\) to the matrix of \(T|_{W_T}\).

The field \(k\) is relatively algebraically closed in \(K\):
an element of \(K\) algebraic over the perfect field \(k\)
belongs to a finite perfect extension of \(k\) inside \(K\), and
so belongs to all \(K^{p^n}\). Consequently \(K\) is linearly
disjoint over \(k\) from every finite algebraic \(k'/k\) in
\(\bar k\); first use intersection for a finite Galois extension,
then pass to a Galois closure. For a \(k\)-basis \(e_i\) of \(k'\),
the \(e_i^{p^n}\) are also a \(k\)-basis since both \(k,k'\)
are perfect. Expanding in this latter basis gives
\[
  T^n((Kk')^d)=T^n(K^d)\otimes_k k'.
\]
Taking the intersection commutes with this fixed finite basis
expansion. Thus \(W_T(Kk')=W_T(K)\otimes_k k'\). Any fixed vector
over \(K\bar k\) lies over such a finite \(k'\), automatically
belongs to its backward core, and conversely a core vector
fixed by \(T\) over \(\bar k\) lies in \(K\bar k\). This gives
(2), including its dimension by the fixed-vector argument.
It does not say the entire fixed-vector representation is constant.

The dual Frobenius is \(T^\vee(\lambda)=(A^{-1})^{\mathsf T}
\lambda^{[p]}\), since
\(\langle T^\vee\lambda,T x\rangle=\langle\lambda,x\rangle^p\).
Its fixed space is the dual \(\mathbf F_p\)-representation:
the fixed values of the pairing lie in \(\mathbf F_p\) and
nondegeneracy follows after scalar extension from the two
fixed bases. Thus its geometric invariant space is dual to the
original geometric coinvariants. For example over
\(K=\mathbf F_p(t)\) with
\(A=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)\),
a fixed point over \(K\bar k\) has \(x_2\in\mathbf F_p\), and
\(x_1^p-x_1=-t x_2\). A rational function with a pole of order
\(m>0\) has an Artin–Schreier difference with pole order \(pm\),
so \(x_2\ne0\) is impossible. The invariant line is
\(\mathbf F_p e_1\); on the dual the invariant line is
\(\mathbf F_p e_2^*\) by the same argument. They pair to zero,
and taking both constant objects does not split this extension.

## 3. Finite pole envelope and bit-time computation

For a valuation as in Theorem B, addition and multiplication
give \(M_\nu(Uv)\le M_\nu(U)+M_\nu(v)\). Thus from
\(x^{[p]}=A^{-1}T(x)\) we have
\[
                   p M_\nu(x)\le M_\nu(A^{-1})+M_\nu(Tx).
\]
On \(W_T\) this pole measure is uniformly bounded by the maximum
over any fixed finite \(k\)-basis, using that the valuation is
trivial on nonzero coefficients from \(k\). Iterate the displayed
inequality along the forward orbit in \(W_T\), divide at each
step by \(p\), and let the number of steps tend to infinity.
This gives (3), since all valuations are integral. For \(d=1\)
and \(A=u/u^p\) the stable space is \(u k\) and
\(A^{-1}=u^{p-1}\), so the bound is attained at every pole of
\(u\). In contrast the raw intersection in (1) need never be
reached after a finite number of steps: take \(A=1\) over
\(\mathbf F_p(t)\).

For the algorithm let \(K=\mathbf F_q(t_1,\dots,t_s)\) with
\(s\) fixed. The perfect core is \(\mathbf F_q\): every
irreducible-polynomial valuation must vanish on elements with
arbitrarily many \(p\)-roots, hence any such nonzero element
is a constant, by unique factorization. Along with these finite
valuations use the total-degree valuation at infinity
\(\nu_\infty(P/Q)=\deg Q-\deg P\), which is a discrete
valuation for any \(s\ge1\). Compute a common polynomial denominator
\(D\ne0\) of \(A^{-1}\), writing \(A^{-1}=N/D\) with a polynomial
matrix \(N\). There is no need to factor \(D\) or reduce individual
fractions. Finite places show that each denominator of \(x\in W_T\)
divides \(D\). Put
\[
 L=\deg D+
   \left\lfloor\frac{\max(0,\max_{i,j}\deg N_{ij}-\deg D)}{p-1}\right\rfloor,
 \qquad
 E=\{ P/D:\ P\text{ a column of polynomials of degree at most }L\}.
 \tag{4}
\]
Here a zero polynomial does not increase the maximum. By (3)
at infinity \(E\) contains \(W_T\). For \(s=0\) work directly
over \(\mathbf F_q\), where \(W_T=K^d\). The size of a dense
basis of (4) is \(d\binom{L+s}{s}\).

Starting at \(E_0=E\), perform the finite descending iteration
\(E_{i+1}=E_i\cap T(E_i)\) on \(\mathbf F_q\)-linear subspaces.
Their images are indeed linear over \(\mathbf F_q\), whose
Frobenius is onto. They contain \(W_T\) by induction. When a stage
stabilizes, its space is contained in its \(T\)-image and has the
same dimension by injectivity, so it equals its image. It
then has arbitrarily deep preimages, proving it is exactly
\(W_T\). There are at most \(\dim E\) strict steps.

Here are bit details that matter when \(p\) is large. Clear the
original denominators to write \(A=B/E_A\) for a polynomial
matrix \(B\). For example take the product of all denominators.
Then \(A^{-1}=E_A\operatorname{adj}(B)/\det(B)\); the necessary
polynomial determinants and minors are computed by a
division-free polynomial-operation determinant algorithm.
For fixed \(s\) all dense degrees there are polynomial in
the explicit input size and \(d\), hence the dense bit size
of \(E\) is polynomial too. In an intersection step, to
compare \(Q/D\) and \(T(P/D)\), use
\[
                      E_A D^p Q = D B P^{[p]}.                \tag{5}
\]
Use the \(P,Q\) from the basis of the previous space when
building two linear images, and solve the equality of their
linear combinations over \(\mathbf F_q\). This works even
though \(T\) is semilinear: the images of basis elements
span the image and Frobenius permutes scalar coefficients.
In (5) the only high polynomial powers are pure Frobenius
powers \(D^p\) and \(P^{[p]}\); store their exponents in binary
multiplying the old indices by \(p\), without expanding a
dense array in the new degree. Each product on either
side has only a bounded number of factors of polynomially
bounded support cardinalities. Taking their termwise
products and collecting coefficients gives polynomially
many rows with polynomial bit lengths of exponents.
Row reduction over the explicitly given finite field
then gives the intersection in the original \(P/D\) basis.
This includes the degree of the finite field and \(\log p\)
in the bit bound. It uses neither rational function
factorization nor a solution of \(T(x)=x\) in a larger field.

To report the arithmetic Frobenius action, write the matrix
of \(T|_{W_T}\) in its computed basis as \(C\), let \(q=p^f\),
and form
\[
                    J=C\,C^{[p]}\cdots C^{[p^{f-1}]}.
\]
The arithmetic generator \(z\mapsto z^q\) on \(\bar k\)
acts on the solutions \(x=C x^{[p]}\) by \(J^{-1}\),
because \(x=J x^{[q]}\). A fixed-vector basis over
\(\mathbf F_p\) is also a basis over \(\bar k\), so this
matrix over \(\bar k\) is similar to the original
\(\mathbf F_p\)-linear arithmetic action. Its monic
invariant factors computed over \(\mathbf F_q\) therefore
already belong to \(\mathbf F_p\): invariant factors
are unchanged by field extension, for example from
the monic determinantal gcds of \(XI-J^{-1}\).
Computing them by polynomial matrix or rational
canonical form algorithms over \(\mathbf F_q\) gives
the exact \(\mathbf F_p\) conjugacy class. The arithmetic
generator here is not its inverse, and its order need
not be computed. For a function field presented
with applicable finite Riemann–Roch spaces, the pole
estimate still applies at each available valuation;
no complexity claim for those presentations is needed.

## 4. A minimal recurrence defines a fully descended state space

Use the Hahn notation of Theorem C and set \(F=K((B))\). For
\[
                    y=\sum_{n\ge1} c_n t^{\,b/p^n}
\]
the exponents are strictly increasing and all are outside \(B\).
We use the established single-ray criterion: the series is
algebraic over \(F\) if and only if for all sufficiently large \(n\)
the coefficients satisfy a nonzero linearized recurrence
\[
                 \sum_{j=0}^r a_j c_{n+j}^{p^j}=0              \tag{6}
\]
over \(K\), with \(a_r\ne 0\). For example, the necessity
comes from comparing the globally least nonzero term of a
Hahn-coefficient additive relation against large negative
exponents of exact order \(p^n\) modulo \(B\). This is proved
for this general chart in [WR, §2]; the rank-one antecedent is
the Vaidya criterion cited by Kedlaya. The sufficiency here
also follows directly by applying the corresponding linearized
polynomial and observing that only finitely many outside-\(B\)
coefficients can survive. A finite prefix is purely inseparable
over \(F\).

Take (6) of least eventual order and normalize \(a_r=1\).
If its smallest occupied index were \(e>0\), the equations
in the coefficients \(a_j\), with the leading-one constraint,
would all have entries in \(K^{p^e}\). A finite basis of their
row space has the same solutions, and consistency over \(K\)
implies consistency over \(K^{p^e}\) by Gaussian elimination.
Taking \(p^e\)-th roots of a solution and shifting the starting
index now gives an eventual recurrence of order \(r-e\), a
contradiction. Thus \(a_0\ne0\). The zero-tail case is \(r=0\).
Otherwise extend the recurrence backwards to \(n=1\) by
solving for \(c_n\) in terms of \(c_{n+1},\ldots,c_{n+r}\),
using no field extension. Write \(z\) for the repaired ray
and \(h=y-z\) for its finite purely inseparable head. If the
original \(y\) is separable, then \(h\), as a difference of
separable elements, is both separable and purely inseparable
and hence in \(F\). Its support is outside \(B\), so \(h=0\).

Write \(c_n\) now for the repaired coefficients. Define
\[
 v_n=(c_n,c_{n+1}^{p},\ldots,c_{n+r-1}^{p^{r-1}})^{\mathsf T},
 \qquad
 T=M\circ(\ \cdot\ )^{[p]},\qquad
 M=
 \begin{pmatrix}
  -a_1/a_0&-a_2/a_0&\cdots&-a_r/a_0\\
  1&0&\cdots&0\\
   &\ddots&\ddots&\vdots\\
  0&&1&0
 \end{pmatrix}.                                                 \tag{7}
\]
In dimension one only the first row is used.
This invertible companion gives \(v_n=T(v_{n+1})\), hence
every \(v_n\in W_T\). The \(v_n\) span \(K^r\); a nonzero row
annihilating the whole series would give a smaller eventual
recurrence. Theorem A implies \(\dim_k W_T=r\). In a \(k\)-basis
matrix \(P\in\mathrm{GL}_r(K)\) of \(W_T\), therefore,
\(P^{-1}M P^{[p]}\) is an invertible matrix over \(k\), and
the coordinates \(w_n=P^{-1}v_n\) lie in \(k^r\).

For each coordinate \(a\), the scalar sequence \(w_{n,a}\)
itself has a linearized recurrence over \(k\). In fact write
\(w_n=T_0^j(w_{n+j})=M_j w_{n+j}^{[p^j]}\), with
\(M_j\in\mathrm{GL}_r(k)\), \(M_0=I\). Then the outputs
\(w_{n+j,a}^{p^j}\) are the evaluations of the row
\(e_a^{\mathsf T}M_j^{-1}\) on \(w_n\). The first \(r+1\)
rows have a nonzero \(k\)-linear relation, which gives the
claimed recurrence. Consequently \(z\) is the \(K\)-linear
combination, with the entries of the first row of \(P\),
of these algebraic core series; they are algebraic already
over \(k((B))\). If \(k\) is finite, the sequence of states
is periodic, being the iteration of a bijection of a finite
space, so the original \(y\) is eventually periodic. In the
other direction, over **any** \(K\) a periodic tail is a
\(K\)-linear combination of \(\mathbf F_p\)-valued residue
class indicator sequences. Each indicator is a ray satisfying
a recurrence by shifting by the period and applying the
corresponding Frobenius power. Thus eventual periodicity
implies algebraicity. Finiteness of the perfect core cannot
be dropped from the converse characterization for all fields:
over \(K=\mathbf F_p(u)^{\mathrm{perf}}\), the nonperiodic
sequence \(u^{p^{-n}}\) gives the algebraic Artin–Schreier
root \(y^p-y=u t^b\).

There is a useful effective version that does not assume a
supplied companion is minimal. Given (7) and a lifted rational
state \(v_1\), an infinite backward orbit exists if and only if
\(v_1\in W_T\), and if it exists it is unique. The subdiagonal
rows in (7) ensure the orbit corresponds to a stream, with
\(c_n\) the first coordinate; the subsequent lifted coordinates
are forced to be the stated Frobenius powers. Inside the
computed \(k\)-space take the span \(X\) of the orbit, obtaining
it by repeatedly applying \(T^{-1}\) to the starting vector
until the span stops growing. Because \(T^{-1}\) is
semilinear over the automorphism \(u\mapsto u^{1/p}\) of \(k\),
the first stabilized span contains the entire orbit and is
stable under both directions. Every tail has the same span.
By Theorem A its \(K\)-span has the same dimension \(a\).
If \(a<r\), the first \(a+1\) coordinate rows of \(v_n\)
are linearly dependent on this span. If any leading-order
relation had smaller order \(b<a\), shifting it by \(j\)
steps and raising to \(p^j\) would successively put every
one of the \(r\) rows in the span of the first \(b\),
contradicting rank \(a\). A relation of order \(a\) is
therefore minimal, and normalized coefficients are obtained
from the first \(a+1\) rows by linear algebra. If \(a=r\),
the supplied order is minimal by the same lower argument.
If \(a=0\), the stream is zero. Since every tail spans \(X\),
this computes the least eventual as well as full recurrence,
and its first coefficient is nonzero by the descent argument
above. The computation uses the **already lifted** explicit
state, not a dense expansion of early raw coefficients to
powers \(p^{r-1}\) when forming such an input. All operations
are deterministic polynomial bit time in the rational model
of §3, including a membership test by clearing the finitely
represented state denominator. Applying §3 again to the minimal
companion gives the arithmetic action on the minimal translation
space in §5. The finite field degree of its coefficient splitting
field is the order of that action, but an order computation is not
part of the bit-time claim.

## 5. Exact splitting fields for the ray and finite weighted bundles

For the repaired ray \(z\) with least order \(r>0\), write
\(L(X)=\sum_{j=0}^r a_j X^{p^j}\) and \(V=\ker L\) in
\(K^{\mathrm{sep}}\). Let \(F_*= \bar K((B))\) for an algebraic
closure of the coefficients in a common Hahn field.
All roots of \(L(X)-L(z)\) are \(z+\eta\), \(\eta\in V\),
and hence lie in \(F_*(z)\). Its Galois group over \(F_*\)
is a translation subgroup of \(V\). If this subgroup were
proper, its vanishing polynomial would be monic linearized
of smaller order. To see the linearized claim directly,
adjoining an independent vector \(a\) to an additive
subspace with vanishing polynomial \(L_0\) replaces it by
\(L_0(X)^p-L_0(a)^{p-1}L_0(X)\). The smaller polynomial
would send \(z\) into \(F_*\) by invariance and its off-\(B\)
equations would be linear over \(K\) in the polynomial
coefficients. Passing from the infinite row set to a finite
basis and descending the leading-one equation to \(K\)
would give a smaller recurrence, a contradiction. Thus
the degree over \(F_*\) is \(p^r\), and since the degree
over \(F\) is at most \(p^r\), both equal it.

The fixed vectors of (7) identify with \(V\) by the first
coordinate: the remaining coordinates of a fixed vector
are \((\eta^p,\ldots,\eta^{p^{r-1}})\). Let \(k'/k\)
be the field generated by the entries of the fixed-vector
space of \(P^{-1}MP^{[p]}\) over \(k\); it is a finite
Galois field by the finite étale construction of §2.
Then the field generated by \(V\) over \(K\) is **exactly**
\(Kk'\). This follows in both directions by changing
coordinates \(P\) and by the fact that the remaining
coordinates are Frobenius powers of the first. The
coefficient compositum
\[
                    F(V)=(Kk')((B))
\]
is an equality of fields: decompose any member of the
Hahn field with this finite coefficient extension
termwise in a finite \(K\)-basis, preserving well-ordered
support in each coordinate. Thus the normal closure of
\(F(z)/F\) is \((Kk')((B))(z)\). Over \((Kk')((B))\)
it is the full translation group \(V\) by the
degree result over \(F_*\). The exact sequence splits
canonically by acting coefficientwise on \(Kk'\) and
fixing \(z\), since \(z\) has coefficients in \(K\).
Its group is \(V\rtimes\operatorname{Gal}(k'/k)\);
no restriction that the coefficient group be prime to
\(p\) is asserted. This also describes the normal closure
of the separable part of any one original algebraic ray:
if \(p^e\) is the least power putting \(h^{p^e}\) in \(F\)
then \(y^{p^e}=z^{p^e}+h^{p^e}\) and
\(F(y^{p^e})=F(z)\), since \(z\) is separable.
No smaller power can be separable, as subtracting the
corresponding separable \(z^{p^j}\) would make the
purely inseparable \(h^{p^j}\) separable and therefore
in \(F\). The zero repaired ray has trivial group and
\(k'=k\).

More generally take finitely many different negative
\(p\)-primitive exponents \(b_i\) in the same Hahn
inclusion and nonzero weights \(u_i\in F\). For an
algebraic weighted sum \(\sum_i u_i y_i\) use its known
individual recurrences from [WR, §2] and repair them
over \(K\) as in §4, giving \(z=\sum_i u_i z_i\)
and the purely inseparable head \(h=\sum_i u_i h_i\).
Let \(k'\) be the compositum of the core coefficient
fields just computed for the \(z_i\), and let \(V_i\)
be their translation spaces. The primitive-ray
disjointness result in [WR, §4] gives independent
translation groups after extending to \(\bar K((B))\);
its degree equality implies the same independence
over \((Kk')((B))\). Indeed each smaller-base ray has
degree \(p^{r_i}\), all translations are present,
and the degree of their compositum cannot decrease
on passing from the larger base to the smaller one.
It follows that over \((Kk')((B))\) the conjugates of
\(z\) are exactly
\[
                     z+V(u),\qquad V(u)=\sum_i u_i V_i .
\]
Every addition in this formula occurs, even when
distinct sums coincide. Splitting the conjugates over
\(F\) requires the full common coefficient field:
for each \(i\) and \(\eta\in V_i\) the particular
difference \(u_i\eta\) occurs among the conjugates,
and division by \(u_i\in F^\times\) recovers \(\eta\).
One also obtains all conjugates in \((Kk')((B))(z)\),
since that extension is stable under both the translations
and the coefficientwise lifts with \(z\) fixed.
Hence the exact normal closure of the separable part
is again \((Kk')((B))(z)\), with group
\[
                  V(u)\rtimes\operatorname{Gal}(k'/k).         \tag{8}
\]
The exact least power of the combined head determines
the inseparable part by the same separation argument.
This use of finite weighted bundles is a structural
statement, not a bit-time claim for arbitrary Hahn
weight encodings. It does not assert descent to a finite
coefficient extension for general algebraic series with
unrestricted support.
