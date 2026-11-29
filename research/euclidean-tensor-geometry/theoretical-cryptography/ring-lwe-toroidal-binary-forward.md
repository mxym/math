# Toroidal binary forward Ring-LWE: deterministic evaluation by parity and genus

**Scope.** This is a bit-complexity result for a supplied same-width *forward
distribution*, conditional on a supplied design. Labels are integrated under
their declared uniform law. The algorithm neither estimates nor returns a
label. The model is the binary residue of the standard continuous torus
Ring-LWE experiment in a dyadic power basis (also a specified two-torsion
subfamily at any even modulus). We do not claim that a random design usually
has the presentation below, that full standard decision/search is solved, or
that an oracle or quantum step in a worst-case reduction is removed.

## 1. Statement

Let $n=2^s$, $R_n=\mathbb F_2[X]/(X^n+1)$, and $\varpi=1+X$. Write a binary
element as its $n$ coefficients. For public rows $A_i\in R_n$, rational phases
$y_{ij}\in\mathbb R/\mathbb Z$, and rational $t>0$, the forward Haar density
is
\[
 F=\mathbb E_{S\ {\rm uniform}\ R_n}
  \prod_{i=1}^m\prod_{j=0}^{n-1}
  H_t\big(y_{ij}-(A_iS)_j/2\big),\qquad
 H_t(y)=\sum_{\ell\in\mathbb Z}e^{-t\ell^2+2\pi i\ell y}.                 \tag{1}
\]
We allow $n=1$ and trivial or repeated rows.

Here is a finite structural criterion. Suppose $A_i=C B_i$ in $R_n$ for a
common nonzero $C$ of $\varpi$-valuation $k<n$. Let $L$ be the smallest power
of two at least $n-k$, and put $K=L-(n-k)$. For each nonzero row, $B_i$ must
be a binomial $X^{j_i}(1+X^{h_i})$. Zero rows may take $B_i=0$. Modulo $L$,
the differences $h_i$ belong to
\[
             \{\pm u,\ \pm v,\ \pm(u+v)\}                             \tag{2}
\]
for two common residues $u,v$. If $g$ is a power of two dividing $L$ and all
the used differences, write $K=ag+b$, $0\le b<g$. A nonzero-row difference
is nonzero modulo $L$. Taking $g=1$ is always possible.

**Theorem.** For a presented chart, $\log F$ to absolute error $2^{-P}$ can
be computed in deterministic bit time
\[
       2^{a+b}\operatorname{poly}\big(n,m,\mathcal B,P,1+\lceil1/t\rceil\big),
                                                                         \tag{3}
\]
where $\mathcal B$ is the input bit length. All chart and arithmetic
constants are uniform. A chart minimizing the displayed exponent among
charts of the stated form, or certification that none exists, can be found
in polynomial bit time from the rows alone. Thus deterministic polynomial
time holds whenever $a+b=O(\log n)$ and $1/t$ is polynomially bounded.

There is a further precision guarantee when $t$ is arbitrarily small as a
binary rational. At each factor of (1) keep the available grid bit(s) which
minimize circular distance to the supplied phase, keeping both in a tie.
For a constant zero-row factor only bit zero is available. If the resulting
linear conditions on the supplied forward map are jointly compatible with
its binary image, then (3) holds **without** the dependence on $1/t$. This
compatibility is a binary consistency check from the declared map and
evaluation point; no compatible label need be returned. The all-zero design
is evaluated as a product, with the bit bound for every rational $t>0$.

The factor $2^{a+b}$ is important. One can have $K$ much larger than
$\log n$, even with every block of the resulting graph having growing
treewidth. Also, the original polynomials $A_i$ can be dense even when the
transformed model is a two-direction torus graph.

## 2. Reduction of the sample space and recognition

Multiplication by $C$ sends the uniform prior to the uniform law on
$\varpi^k R_n$; its unit factor is irrelevant. In characteristic two,
\[
 D_L=1+X^L+\cdots+X^{n-L}=\varpi^{n-L},\qquad
 \varpi^k R_n = D_L(\varpi^K R_L).
\]
The map $z\mapsto D_Lz$ from $R_L=\mathbb F_2[X]/(X^L+1)$ to the length-$n$
periodic words is a vector-space isomorphism onto that space and
intertwines the actions of $X$. Its image on $\varpi^K R_L$ is the claimed
ideal, since multiplication through $D_L$ depends only on the residue
modulo $X^L+1$. Let $z$ now be the uniform vector in $C_*= \varpi^K R_L$.
The bit in the response of row $i$ at position $j$ is
$z_{j-j_i}+z_{j-j_i-h_i}$ with indices modulo $L$. Conditional on $z$,
different phase factors remain independent, including repeated copies of
the same pair. Multiply their two-entry tables on each labelled edge.

Recognition needs no search over all possible factors $C$. If not all rows
are zero, fix a row $A_*$ of minimum finite valuation $w$. Enumerate its
at most $n(n-1)$ possible binomial descriptions $B_*$. For each, let
$d_*=\nu_\varpi(B_*)\le w$ (otherwise reject it), and set $k=w-d_*$. The unit
part of $C$ is forced by
\[
 C/\varpi^k \equiv (A_*/\varpi^w)/(B_*/\varpi^{d_*})
                                      \pmod{\varpi^{n-w}}.             \tag{4}
\]
The ordinary polynomial divisions preceding the modular unit division use
the given representatives, and the latter uses the extended Euclidean
algorithm. All choices for $C$ differ by a multiple of $\varpi^{n-d_*}$.
In a valid chart every nonzero row has a binomial of valuation at least
$d_*$, since no nonzero product is truncated and $A_*$ is a minimum.
Multiplying any such binomial by a changed lift of $C$ gives the same row
in $R_n$. Also $X^LC=C$, so testing representative offsets and differences
modulo $L$ loses nothing.

For each guessed anchor choose any unit lift in (4) and multiply by
$\varpi^k$. Try the $L^2$ pairs $u,v$ and each power of two $g\mid L$.
Check the anchor against (2) and the divisibility by $g$ using its guessed
offset and difference reduced modulo $L$. For each other nonzero row,
check the finitely many offset/difference possibilities in (2) divisible
by $g$ and compare the product with the supplied row. These tests are
independent by row once the common factor and directions are chosen.
Monomial lifts do not change a successful equality. For example the
valuation of $1+X^h$ for $0<h<L$ equals $2^{\nu_2(h)}<L$, so reducing a
nonzero difference modulo $L$ preserves this valuation. Record successful
charts and minimize $a+b$ over them. These loops are polynomial even using
schoolbook binary polynomial arithmetic.

## 3. Topology replaces treewidth

Put a spin $\sigma_j=(-1)^{z_j}$ on each vertex. A nonconstant factor is an
edge table $w_e(0), w_e(1)$ depending only on $z_x+z_y$. After multiplying
parallel tables on the **same geometrically labelled edge**, write
\[
    w_e(z_x+z_y)=A_e+B_e\sigma_x\sigma_y,\qquad
    A_e=(w_e(0)+w_e(1))/2,\quad B_e=(w_e(0)-w_e(1))/2.                 \tag{5}
\]
Keeping geometrically different parallel edges is harmless. A reversal
of a difference changes only the base vertex of that edge, not its table.

The plane square lattice with northeast diagonals maps by
$(p,q)\mapsto up+vq\bmod L$. Each coset of the range is a separate
component of the *ambient* graph. In one component divide $L,u,v$ by
$\gcd(L,u,v)$ and denote the quotient data by $N,U,V$ with
$\gcd(N,U,V)=1$. Let
\[
 \mathcal K=\{(p,q)\in\mathbb Z^2: Up+Vq=0\bmod N\}.
\]
This graph is the image of the plane drawing on the flat torus
$\mathbb R^2/\mathcal K$. Distinct open edges of the original drawing do not
cross and translation by $\mathcal K$ preserves the plane graph. Thus the
quotient gives an embedding, including parallel edges in small quotients.
Delete loops after absorbing their known bit-zero factors. Deleting unused
directions or restricting to a residue class modulo $g$ takes subgraphs
of these torus graphs. No extra handle is needed, even if the drawn
subgraph is disconnected or its complement is not cellular. Components
of the ambient graph on different tori will be evaluated separately.

Here is an exact rational subroutine for any one of these torus subgraphs
$G=(V_G,E)$. With arbitrary indicated spin insertion set $D\subseteq V_G$,
\[
 \mathbb E_{\rm iid\ spins}\left[
          \prod_{x\in D}\sigma_x\prod_{e=xy}(A_e+B_e\sigma_x\sigma_y)
                            \right]
      =\sum_{\partial F'=D}\ \prod_{e\in F'}B_e\prod_{e\notin F'} A_e . \tag{6}
\]
Here $\partial$ is mod-two incidence. If $D$ is not in its range the value
is zero. Otherwise binary linear algebra gives a single edge set $J$ with
$\partial J=D$, and replacing $F'$ by $J\triangle F'$ swaps $A_e,B_e$ on
$J$ and reduces (6) to the homogeneous polynomial on even subgraphs.
If all $A_e$ after swapping are nonzero, compute it as
\[
      \Big(\prod_e A_e\Big)\,
      Z_{\rm even}(x),\qquad
      x_e=B_e/A_e,\quad Z_{\rm even}(x)=
                       \sum_{\partial S'=0}\prod_{e\in S'} x_e.       \tag{7}
\]
If some $A_e=0$, temporarily replace all these zero entries by a variable
$z$ and interpolate the polynomial at zero using $\#\{e:A_e=0\}+1$
different positive integer values. Negative rational weights in (7) are
permitted because the Kac--Ward identity below is an identity of
polynomials. In particular neither positivity of intermediate signed sums
nor a root-sign inference from floating determinants is needed.

For explicit bit complexity, the flat torus form of
[Cimasoni, Definition 1 and Theorem 2.1](https://arxiv.org/pdf/1004.3158v2)
computes $Z_{\rm even}$ from four Kac--Ward matrices. To construct the
twists, fix a lattice basis of $\mathcal K$ and any integral lift $L_j$
of each vertex, obtained by extended gcd. For an oriented edge from $i$
to $j$ with plane step $d_e$, compute the integer coordinates
$c_e$ of $L_i+d_e-L_j\in\mathcal K$. For $\lambda\in\mathbb F_2^2$ the
nonbacktracking transition $e\to e'$ has weight
\[
    x_e\exp\big(\mathrm i\,{\rm turn}(d_e,d_{e'})/2\big)
                              (-1)^{\langle\lambda,c_e\rangle}.       \tag{8}
\]
It is zero on every other transition. A different lift gives the same
loop holonomy. The constant-vector-field spin structure has value one
on either straight basis curve (zero winding), hence Arf invariant one;
twisting by $\lambda$ changes the two values by its two coordinates.
Thus the coefficient of the untwisted square root is $-1/2$ and that
of each of the other three is $+1/2$, as in Cimasoni's flat torus example.
The twist along edges in (8) gives the prescribed change of spin
holonomy on each closed walk, by summing the lifted displacements.
All turns are integer multiples of $\pi/4$, so the entries are in the
constant-degree field $\mathbb Q(\zeta_{16})$.

Writing $T_\lambda$ for (8), take the square root as a polynomial in a
formal variable $z$ of $\det(I-zT_\lambda)$ with constant coefficient
one. Its degree is at most $|E|$. One convenient exact implementation is
the truncated identity
\[
 c_0=1,\qquad
 c_j=-{1\over 2j}\sum_{\ell=1}^j
       \operatorname{tr}(T_\lambda^\ell)c_{j-\ell},\quad 1\le j\le |E|.
                                                                         \tag{9}
\]
This is obtained by logarithmic differentiation. The square root
contribution is $\sum_j c_j$; the result of summing the four weighted
contributions is rational. With a common rational denominator $D_0$
for the $x_e$, the matrices $D_0 T_\lambda$ have cyclotomic integer
coefficients. Running (9) for this scaled matrix has coefficients of
polynomial bit size: traces are sums of at most $(2|E|)^{\ell+1}$
products, and the coefficients of the corresponding twisted
even-subgraph polynomial are sums of at most $2^{|E|}$ products of
scaled edge weights. Equivalently the square-root coefficients also
admit the same bounds via the recurrence with rational arithmetic.
After computing them use $\sum_j c_j D_0^{-j}$. Equation (7) and the
integer-node interpolation increase bit sizes only polynomially.
This proves an exact rational evaluator for every (6) needed here.

## 4. Localizing the repeated-root checks

Write $Y=X^g$. The larger code
\[
 C_0=\varpi^{ag}R_L=(1+X^g)^a R_L
     =\bigoplus_{r=0}^{g-1} X^r (1+Y)^a R_{L/g}                       \tag{10}
\]
is a direct product over the $g$ residue classes. Each local factor
has codimension $a$ in the full class. The equality follows by expanding
a polynomial in these residue classes; multiplication by $(1+Y)^a$
acts separately in every class. Since used differences are divisible
by $g$, the product of edge factors splits as $\prod_r f_r(z_r)$.
Choose $b$ independent linear checks on $C_0$ whose common kernel is
$C_*=\varpi^{ag+b}R_L$. Their uniform syndrome on $C_0$ gives
\[
 \mathbb E_{z\in C_*}\prod_r f_r(z_r)=
 \sum_{\rho\in\mathbb F_2^b}\ 
   \prod_r\mathbb E_{z_r\in (1+Y)^a R_{L/g}}
                  [\,(-1)^{\rho\cdot H_r z_r} f_r(z_r)\,].            \tag{11}
\]
In particular there is **no** factor $2^{-b}$ in (11): it cancels
against conditioning on a syndrome of probability $2^{-b}$. Likewise each
local expectation is a sum of $2^a$ unrestricted-spin expectations
with insertions, not their average. Each local check extends linearly
to the class's full binary space and its character just marks vertices
in that class. Equation (6) handles any such insertion, including odd
insertions per connected component. If a class touches several
ambient tori, unrestricted iid spin expectations factor across them.
Thus (11) uses $O(g2^{a+b})$ polynomial-time rational calculations.
Signed cancellation does not compromise a bit bound: the distinct
monomials in the original table entries have a common denominator
equal to the product of their entry denominators, times the known
power-of-two normalizer. One can also bound intermediate denominators
by keeping those common denominators for every subblock when summing
the character terms. Consequently (11) does not hide an exponential
bit cost in addition to its number of terms.

## 5. Certified output precision

Let $M=mn$, ignoring zero dimensions; $M=0$ has $F=1$. If $t\ge1$,
$1/5 < H_t(y) < 2$ uniformly, by
$\sum_{\ell\ge1}e^{-t\ell^2}\le e^{-1}/(1-e^{-3})<2/5$.
The Fourier series evaluates the scalar tables to $Q$ absolute bits
in time polynomial in $\mathcal B+Q$ (linear truncation length in
$Q+1$ is already sufficient). Exponents too negative for this target
precision can be clipped before calling the scalar exponential routine.

For $0<t\le1$, Poisson summation gives the separated expression
\[
 H_t(y)=\sqrt{\pi/t}\ \exp[-\pi^2d(y)^2/t]\ W_t(y),\quad
 W_t(y)=\sum_{z\in\mathbb Z}
        \exp[-\pi^2((y+z)^2-d(y)^2)/t],                               \tag{12}
\]
where $d(y)=\operatorname{dist}(y,\mathbb Z)$. Centering $y$ gives
$(y+z)^2-d(y)^2\ge z^2-|z|$, and hence $1\le W_t(y)<4$. Choose in
every scalar table $d_{\min}^2$ to be the minimum squared distance
over its available bit(s), factor out
$\sqrt{\pi/t}\exp[-\pi^2 d_{\min}^2/t]$, and evaluate each remaining
entry to $Q$ absolute bits by (12). This takes polynomial time in
$\mathcal B+Q$ even if $1/t$ is numerically exponential: evaluate
bounded exponentials with absolute precision, and discard terms whose
exponents are provably too small. The difference of squared distances
is a nonnegative rational calculated **before** multiplying by $\pi^2/t$.
If evaluating the exponential at bounded arguments, the required
precision in $\pi$ and arithmetic is polynomial in $\mathcal B+Q$.
The tail of $W_t$ after $O(Q+1)$ terms is smaller than the target
uniformly in $t\le1$.

Let $V$ denote the normalized expectation after taking out the known
scalars. Its entries are at most 4. For $t\le1$, without compatibility
one always has $V\ge\exp[-\pi^2M/(4t)]$ because every individual remaining
entry has this lower bound with $M$ replaced by 1. In the compatible
case one admissible binary vector (of mass at least $2^{-L}$) has all
exponent penalties zero and all residual factors at least 1, so
$V\ge2^{-L}$. The certificate is consistency of a binary linear system:
a strict minimizer fixes an output bit, a tie imposes no condition,
and membership in the image is checked via the known map. For $t\ge1$,
the unscaled lower bound $(1/5)^M$ suffices. If the scalar absolute
error is at most $\delta$ and the clipped rational entries lie in
$[0,4]$, the full positive sum changes by at most $M4^{M-1}\delta$
by telescoping each product and averaging. Constants one factor larger
are also sufficient. Evaluate the rational sum exactly by (11),
so this positive-sum estimate applies despite signed computations.
Choosing $Q=P+O(M+L+M/t+\log(M+1)+1)$ for $t\le1$, omitting $M/t$
under compatibility, and $Q=P+O(M+\log(M+1)+1)$ for $t\ge1$ gives
the claimed log precision with a fixed guard. The log normalizer in (12)
is computed separately using rational distances, with
$O(P+\mathcal B+\log(M+1))$ guard bits for large magnitudes.
This proves (3), including the stated all-heat special case.

## 6. Examples, original definition and limits

1. Set $n=W^2$ for a growing power of two $W$, $C$ any unit, and take
   $B_1=1+X$, $B_2=1+X^W$. Both rows can be dense while the graph contains
   the ordinary $W\times W$ grid (discard horizontal and vertical
   wrap edges). In fact for a uniform unit $C$ its bits have the uniform
   odd-parity law. For $n\ge16$ any four specified bits are independent.
   Each coefficient of $CB_i$ is the parity of a pair and the distinct
   positions use distinct pairs (the step is not $n/2$); two such pair
   parities are pairwise independent even if they meet. Thus each row
   weight has mean $n/2$ and variance $n/4$ and both lie in
   $[n/3,2n/3]$ with probability at least $1-18/n$. The grid has
   treewidth at least $W-1$: all crosses (the union of a row and a
   column) pairwise meet, so their connected bag-subtrees in any tree
   decomposition have a common bag. A set of fewer than $W$ vertices
   misses some row and some column, hence misses a cross. This is not a
   bounded-treewidth or sparse-original-row argument.
2. Set $n=W^4$, $g=W^2$, $C=\varpi^g$ and use steps $g$ and $gW$.
   Then $L=n$, $K=g$, and $a=1,b=0$. Each of the $g$ quotient components
   contains a $W\times W$ grid; the direct global parity expansion
   costs $2^K$ terms, but (11) pays only two terms per component.
3. For a fixed $m\ge2$ the chart condition itself is not typical under
   independently uniform rows in $R_n$. A simple upper count is
   $2^n n^2(6n+1)^m$: choose $C$ then the two directions (modulo its
   $L\le n$) and a zero row or one of at most $6n$ binomials per row.
   The all-zero case adds at most one. Dividing by $2^{mn}$ gives an
   exponentially small upper bound for fixed $m$. The count need not
   be sharp.

For the canonical connection, in $\mathbb Q(\zeta_{2n})$ the power basis
is orthogonal of common squared length $n$ for the canonical Euclidean
inner product, and the codifferent is $R/n$ (the derivative
$nX^{n-1}$ differs from $n$ by a unit). Normalizing the codifferent torus
in that basis converts a spherical Gaussian of width $\varsigma$ in
the density convention $e^{-\pi\|x\|^2/\varsigma^2}$ to the scalar time
$t=\pi n\varsigma^2$ in (1). The input convention of this theorem is
rational $t$, i.e. a declared heat parameter. A known time supplied
with rational enclosures also fits: (12) and the Fourier series for
$t\ge1$ give $|\partial_t\log H_t(y)|\le C(1+t^{-2})$ uniformly.
Indeed in (12) the derivative of $\log W_t$ is bounded by a constant
times $t^{-2}$ after the same Gaussian tail estimate and $W_t\ge1$.
An analogous bound for $\log F$ is $CM(1+t^{-2})$, since its derivative
is a convex average of the log derivatives of the summands. These give
an explicit conversion guard for an enclosure at a positive time. In the dual torus definition of
[Peikert--Regev--Stephens-Davidowitz, Definitions 2.14--2.15](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf),
conditioning on the rows and averaging the supplied uniform label prior
gives exactly (1) at modulus two. At even modulus $q$, the same formulas
hold on the supplied two-torsion design class $A_i=(q/2)\widetilde A_i$
with $\widetilde A_i$ binary: a uniform label modulo $q$ reduces to
uniform modulo two, and every mean phase is a half-grid translate.
This is a special design even if the ambient modulus is large.

The binary case does not meet the asymptotic $\alpha q=\omega(1)$
condition of their Theorem 6.2. We provide neither an implementation of a
decision oracle for its input distribution nor a replacement for its
outer quantum procedure or for Gaussian stock on arbitrary ideals.
Nor is this a forward evaluation theorem for generic odd moduli:
the two-state expansion (5) is essential.

The bounded-genus Ising formula is **prior art**, not a new Ising
algorithm. The new scoped step is the recognized common-multiplier
chart in the supplied Ring-LWE map, its exact repeated-root parity
localization and the bit-precision treatment for actual wrapped scalar
densities. The earlier repository notes on the
[systematic two-row graphic chart](./ring-lwe-negacyclic-graphic-chart.md)
and [forward bit precision](./ring-lwe-forward-bit-precision.md) address
different structures: graphicness of a systematic representation and
a short-dual-shell enumeration, respectively. Neither implies the
high-treewidth chart above at arbitrary admissible heat.
[Pham, Theorem 2.3](https://arxiv.org/pdf/2003.02967v1) gives a related
terminal-graph Pfaffian form, but is not needed for the proof.

The adjacent standard-library checker only evaluates tiny supplied
rational models: it verifies the exact torus spin signs, insertion and
zero-coefficient interpolation against direct sums, period quotients,
anchor congruences and the two-layer character identity. It is not a
Ring-LWE inference experiment or an implementation for deployment.
