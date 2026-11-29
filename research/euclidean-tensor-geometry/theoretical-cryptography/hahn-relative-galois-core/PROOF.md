# The Galois core of a Hahn inclusion

Let \(K\) be any field of characteristic \(p>0\), \(B\le A\) ordered
abelian groups, and \(F=K((B))\subset G=K((A))\) the coefficient- and
monomial-preserving Hahn inclusion. A series has well-ordered support.
There is no rank or convexity hypothesis. Let \(R\) be the compositum
inside \(G\) of all finite Galois extensions of \(F\) contained in \(G\).
For any field inclusion \(L\subset M\), denote by \(W_p(L,M)\) the
compositum in \(M\) of the finite Galois extensions of \(L\) with
\(p\)-group Galois group. All groups of an infinite Galois extension
carry the Krull topology.

Define the perfect coefficient core and the infinitely divisible
exponent core by
\[
 k=\bigcap_{j\ge0}K^{p^j},\qquad A_\infty=\bigcap_{j\ge0}p^jA,
 \qquad C=B\cap A_\infty .
\]
There is a unique \(p\)-th root of a field element, or a \(p\)-division
of a group element, whenever it exists. These operations show that
\(k\) is perfect and \(A_\infty\) is \(p\)-divisible. For \(C'\le A_\infty\),
the notation \(C'[1/p]\) means the subgroup obtained by taking all
these \(p\)-divisions **inside \(A_\infty\)**.

For \(a\in A/B\) of finite prime-to-\(p\) order, call \(a\) available
if \(K\) contains all roots of unity of order dividing \(\operatorname{ord}(a)\).
The available elements form a subgroup \(T_\mu\) of \(A/B\). Let \(H\)
run through its finite subgroups, including \(0\). In the statements
below put
\[
 \begin{gathered}
 B_H=\{b\in A:b+B\in H\},\quad F_H=K((B_H)),\quad
 C_H=B_H\cap A_\infty,\quad D_H=\operatorname{Hom}(H,K^\times),\\
 U_H=\left\{\sum_{b\in S_H}u_b t^b:\ u_b\in k,\ 
      \operatorname{supp}(u)\text{ well ordered}\right\},
 \qquad S_H=(C_H\setminus pC_H)\cap\{b:b<0\}.
 \end{gathered}
\]

## 1. Results

**Theorem A (exact wild core).** Write \(W_H=W_p(F_H,G)\) and
\(P_H=\operatorname{Gal}(W_H/F_H)\). There is an equality of subfields
inside \(G\):
\[
 W_H=F_H\, W_p\big(k((C_H)),\, k((C_H[1/p]))\big).                 \tag{1}
\]
Restriction from \(P_H\) identifies it canonically with the Galois group
of the second factor over \(k((C_H))\). The group \(P_H\) is free pro-\(p\),
and \(H^1(P_H,\mathbf F_p)=U_H\) under the Artin–Schreier
identification with the indicated class representatives. Its rank is
\(\dim_{\mathbf F_p}U_H\), with no finiteness assumption. Thus any finite
subextension of \(W_H/F_H\), also if not normal, has a unique subfield
of the core Galois extension giving it by compositum with \(F_H\).
This last clause
is only about subfields of \(W_H\), not arbitrary elements of \(G\).

**Theorem B (relative normal closure).** The fields \(F_H/F\) are
finite Galois with group \(D_H\), and
\[
 R=\bigcup_H W_H,\qquad
 \operatorname{Gal}(R/F)=P\rtimes D,\quad
 P=\varprojlim_H P_H,\quad D=\operatorname{Hom}(T_\mu,K^\times).   \tag{2}
\]
Here \(D\) has the topology of pointwise convergence with each set of
possible values discrete, and \(P\) is free pro-\(p\) with
\(H^1(P,\mathbf F_p)=\bigcup_H U_H\). The ambient maximal tame field
in \(R\) is \(\bigcup_H F_H\), where “tame” here means a compositum of
finite Galois extensions of degree prime to \(p\). The section in (2)
is canonical for the prescribed monomials and coefficients. At level
\(H\), if \(\eta\in D_H\), the section acts on \(H^1(P_H,\mathbf F_p)\)
by
\[
          \sum_b u_b t^b\ \longmapsto\
          \sum_b \eta(b+B)\,u_b t^b.                             \tag{3}
\]
If \(C\ne pC\), the kernel of the global tame action on \(P\)
is the annihilator in \(D\) of \(T_\mu\cap((A_\infty+B)/B)\),
where the intersection is inside \(A/B\). In particular this action
is not determined by the abstract quotient group \(A/B\).

**Theorem C (all finite groups with a marked tame quotient).** Fix
\(H\le T_\mu\) finite and put
\[
  H_0=\operatorname{im}(C_H\longrightarrow H),\qquad
  D_0=\{\eta\in D_H:\eta|_{H_0}=1\}.
\]
Let \(Q\) be a finite \(p\)-group with a prescribed action of \(D_H\)
by automorphisms. A finite Galois \(L/F\) in \(G\) with maximal tame
subfield \(F_H\) and Galois group \(Q\rtimes D_H\) **over the indicated
quotient \(D_H\)** exists exactly as follows.

* If \(C=pC\), only \(Q=1\) is possible.
* If \(C\ne pC\), the only condition is that \(D_0\) act trivially on \(Q\).

The extension can be marked so its tame complement is induced by the
section of (2). Here the normal \(p\)-subgroup in any finite Galois
group under consideration is its unique Sylow \(p\)-subgroup. Thus
Theorem C covers all finite Galois groups in the inclusion with their
tame markings, not only prescribed abelian \(Q\) and not only
elementary abelian layers. In particular, if \(C\ne pC\), every finite
\(p\)-group occurs already with \(H=0\).

## 2. Two general descent lemmas

Let \(\wp(x)=x^p-x\). For any characteristic-\(p\) inclusion
\(L\subset M\), choose separable closures in a common algebraic closure
of \(M\). Restriction from the absolute Galois group \(G_M\) to \(G_L\)
has image fixing precisely \(L^{\rm sep}\cap M\). The relative pro-\(p\)
group is the largest pro-\(p\) quotient of \(G_L\) on which this image
is trivial: finite quotients arise from finite Galois \(p\)-extensions
of \(L\), and they kill the image if and only if their field is
contained in \(M\). By the Artin–Schreier sequence, its character
space is
\[
        \ker(L/\wp L \longrightarrow M/\wp M).                   \tag{4}
\]
Use coefficients \(\mathbf F_p\) with trivial action here. The same
sequence gives \(H^2(G_L,\mathbf F_p)=0\): the higher continuous
cohomology of the additive separable closure is zero, from the normal
basis theorem on finite Galois layers and passage to the direct limit.

First suppose \(L/\wp L\longrightarrow M/\wp M\) is **onto**. Then
\(\operatorname{Gal}(W_p(L,M)/L)\) is free pro-\(p\).
To see this, take a finite lifting problem in which the target map
of finite \(p\)-groups has central kernel of order \(p\). Inflating
the given map to \(G_L\), the vanishing of \(H^2(G_L,\mathbf F_p)\)
gives a lift to the upper finite group. On \(G_M\) this lift is a
character into the central kernel, as the original map was trivial
there. By surjectivity on Artin–Schreier classes this character lifts
to \(G_L\). Multiply the first lift by the inverse of that character,
using centrality. The result kills \(G_M\) and descends to the relative
quotient. A nontrivial normal subgroup of a finite \(p\)-group meets
its center nontrivially (apply the class equation to the conjugation
action on the subgroup). Taking a central subgroup of order \(p\)
and inducting proves weak solvability for every finite
\(p\)-group lifting problem. The standard finite lifting criterion
for pro-\(p\) groups yields projectivity and freeness. The argument
does not assume \(M/L\) algebraic, nor that \(M\) is Artin–Schreier
closed.

Second, suppose a square \(L_0\subset M_0\), \(L\subset M\) of fields
has \(L\cap M_0=L_0\) inside \(M\). Let \(W_0=W_p(L_0,M_0)\) and
\(W=W_p(L,M)\). Every finite Galois layer of \(W_0\) remains linearly
disjoint from \(L\) over \(L_0\): for a finite Galois extension the
image of the restriction group after base change has fixed field
equal to the intersection. Thus \(LW_0\subset W\) and restriction
gives a surjection
\[
       \pi:\operatorname{Gal}(W/L)\twoheadrightarrow
                        \operatorname{Gal}(W_0/L_0).
\]
If the group on the right is free pro-\(p\), and pullback by \(\pi\)
is an isomorphism on the character spaces (4), then \(\pi\) is an
isomorphism. Indeed freeness gives a continuous section. The compact
image of the section is closed and has zero annihilator among
continuous characters of the group on the left. Any proper closed
subgroup of a pro-\(p\) group lies in the kernel of a nonzero
continuous \(\mathbf F_p\)-character: detect a proper image in a
finite \(p\)-group quotient, then take a maximal subgroup of that
finite group. Thus the section is onto. This is the part of the
argument that recovers the entire nonabelian extension from a
comparison of two character spaces. An isomorphism on character
spaces **alone**, without projectivity of the target, would not
justify it.

## 3. Hahn character spaces and exact field descent

We recall the single-coordinate Artin–Schreier support argument, to
make (1) self-contained. Work first with \(K((B))\subset K((A))\).
Frobenius multiplies exponents by \(p\) and raises coefficients to
their \(p\)-th power. This follows directly from the Hahn product
and cancellation of the nonconstant cyclic \(p\)-tuples. If \(a_+\)
has positive support, the sum \(-\sum_{j\ge0}a_+^{p^j}\) is Hahn
summable in the same field and has \(\wp\)-image \(a_+\). If \(u\)
has negative support in a Hahn field with perfect coefficients and
a \(p\)-divisible group, \(\sum_{j\ge1}u^{p^{-j}}\) is Hahn summable
and has image \(u\). For example, a strictly decreasing sequence of
negative output exponents \(p^{-j_i}b_i\), with the indices arranged
along a nondecreasing subsequence, would give a strictly decreasing
sequence of source exponents \(b_i\). For fixed output, infinitely
many indices would give the same contradiction. In the positive
case apply the same test to \(b_i=p^{-j_i}\) times the strictly
decreasing positive outputs. These tests show well-ordering and
finite termwise multiplicity, so telescoping is legitimate.

Suppose \(a=\wp x\in K((B))\), \(x\in K((A))\). The constant part of
\(x\) already belongs to \(K((B))\). Its positive part descends by
the preceding positive sum and uniqueness of a solution supported
in strictly positive exponents. On negative exponents, work one
multiplicative \(p\)-orbit at a time in a divisible hull, filling
unavailable terms with zero. With an indexing \(p^j b\) write
\[
                       a_j=x_{j-1}^p-x_j.                     \tag{5}
\]
An orbit disjoint from \(B\) contributes nothing: a nonzero entry
would propagate to every larger \(j\), contrary to well-ordered
negative support. In any other orbit the \(B\)-indices are either
all integers, in which case it has no outside term, or a terminal
ray. In the latter case index its primitive initial exponent by
\(j=0\). At \(j<0\) the \(a_j\) vanish. A nonzero entry there
propagates forward to \(j=-1\), and backward to every smaller
integer. Thus \(b/p^n\in A\) for all \(n\), and \(u_b=x_{-1}^p\)
is in \(k\). The support of the resulting \(u\) is well ordered:
it is \(p\) times a subset of the negative support of \(x\).
It lies in \(C\setminus pB=C\setminus pC\), since if \(b\in C\)
has a \(p\)-division in \(B\), that division is in \(A_\infty\)
and hence in \(C\).

Now
\[
                          w(u)=\sum_{n\ge1}u^{p^{-n}}           \tag{6}
\]
belongs to \(k((C[1/p]))\), has \(\wp\)-image \(u\), and has
exactly the same outside-\(B\) coefficients as \(x\). Its support
consists solely of negative exponents outside \(B\) because the
starting exponents were primitive. Hence \(a-u\in\wp K((B))\).
Every such \(u\) gives a relative class by (6). If nonzero, its
root (6) is outside \(K((B))\), and the only other roots are
constant translates by \(\mathbf F_p\); thus the representative
is unique. This proves (4) is \(U_0\) in the stated Hahn inclusion
and the same argument gives \(U_H\) for \(F_H\subset G\).

Apply the lemmas of §2 to \(L=F_H\), \(M=G\),
\(L_0=k((C_H))\), \(M_0=k((C_H[1/p]))\). The intersection is \(L_0\):
both the coefficient and the exponent constraints are termwise,
and \(B_H\cap C_H[1/p]=C_H\). In the perfect field \(M_0\) all
nonconstant Artin–Schreier classes vanish by the two Frobenius
sums, so the constants from \(L_0\) already surject onto
\(M_0/\wp M_0\). Thus the core group is free pro-\(p\).
Applying the support argument to \(L_0\subset M_0\) computes the
same character space \(U_H\) as in \(L\subset M\). The map on
character spaces sends each representative \(u\) literally to
the same series. The second descent lemma proves (1). For a free
pro-\(p\) group its rank is the dimension of its
\(\mathbf F_p\)-character space, including infinite rank. The
finite-subfield clause follows from Galois correspondence under
the canonical restriction isomorphism; the compositum of a core
subfield with \(F_H\) is fixed by its corresponding subgroup.

## 4. Tame charts and the canonical section

The available elements form a group because roots of unity of
orders \(m,n\) generate those of order \(\operatorname{lcm}(m,n)\).
For finite \(H\) choose monomials representing the cosets of \(B\)
in \(B_H\). Splitting a Hahn support among the finitely many cosets
gives an \(F\)-basis of \(F_H\) consisting of these monomials.
For \(\eta\in D_H\) the map \(t^b\mapsto\eta(b+B)t^b\) acts
coefficientwise as a field automorphism, fixing \(F\).
The necessary roots of unity are present, so \(|D_H|=|H|\).
This proves \(F_H/F\) Galois, including its marked group.

To show all finite Galois fields lie in these charts, take a finite
Galois \(L/F\) inside \(G\). Hahn fields are henselian with their
natural valuation, so the valuation on \(L\) is invariant under
\(\operatorname{Gal}(L/F)\). The residue field of \(L\) is \(K\).
The leading-ratio map
\[
 \operatorname{Gal}(L/F)\longrightarrow
                 \operatorname{Hom}(v(L^\times)/B,K^\times),
 \qquad \sigma\longmapsto\big(v(x)+B\mapsto
                                     \operatorname{res}(\sigma x/x)\big)
                                                                    \tag{7}
\]
is a homomorphism. If two inputs have equal value, their ratio
is a unit whose residue is fixed by \(\sigma\); multiplying
by a base monomial handles equality of cosets. This also proves
multiplicativity in the input, and composition in \(\sigma\)
uses the trivial action on the residue. The value quotient is
finite of size at most \([L:F]\) by linear independence of
different-value-coset elements.

Let \(J\) be the kernel of (7). If \(\sigma\in J\) has order
\(m>1\) prime to \(p\), take \(x\) not fixed by \(\sigma\) and
\(y=x-\sigma x\ne0\). All the \(m\) terms \(\sigma^i y\) have
the same leading term, since \(J\) has trivial leading ratio.
Their sum telescopes to zero, whereas its leading coefficient
is \(m\) times a nonzero coefficient, a contradiction. Cauchy's
theorem implies \(J\) is a \(p\)-group. The image has order prime
to \(p\) since a multiplicative group in characteristic \(p\) has
no nontrivial \(p\)-torsion. Thus \(J\) is the unique Sylow
\(p\)-subgroup. Its fixed field \(M=L^J\) is finite Galois of
degree prime to \(p\). Applying (7) to \(M/F\) gives an injection,
so the inequalities
\[
 [M:F]\ \le\ |\operatorname{Hom}(v(M^\times)/B,K^\times)|
       \ \le\ |v(M^\times)/B|\ \le\ [M:F]
\]
are equalities. The middle inequality follows by finite abelian
decomposition and the bound on the number of roots of a
polynomial.

For \(a\in v(M^\times)\) choose \(x\in M\) of value \(a\) and
leading coefficient \(c\in K^\times\). If \(m=\operatorname{ord}(a+B)\),
the principal unit \(x^m/(c^m t^{ma})\) has an \(m\)-th root \(z\)
with residue 1 in \(M\), by henselianity. Then \(x/(cz)\) has
\(m\)-th power \(t^{ma}\) and leading coefficient 1. In \(G\) it
is \(t^a\): the ratio is an \(m\)-th root of unity with residue 1
and is therefore 1 by the simple-root uniqueness in Hensel's
lemma. Thus \(M\) contains the monomials of its value quotient.
Each \(t^a\) has minimal polynomial \(X^m-t^{ma}\) by the
independence of the \(m\) different value cosets. Normality of
\(M/F\) then puts all \(m\)-th roots of unity in \(G\), and hence
in \(K\). Indeed such roots have value 0, and their residues are \(m\)-th roots in \(K\), and the quotient by
the residue is an \(m\)-th root with residue 1, hence 1.
Thus \(H=v(M^\times)/B\) is available, and the degree equality
shows \(M=F_H\). Since \(L/F_H\) is Galois with \(p\)-group,
\(L\subset W_H\).

For the converse, (1) places \(W_H\) in \(K((B_H+C_H[1/p]))\).
Every \(\eta\in D_H\) extends uniquely from \(B_H\) to a
character on \(B_H+C_H[1/p]\) with values in
\(\mu_{\exp(H)}(K)\), by
\[
       b+c/p^j\ \longmapsto\
           \eta(b+B)\,\eta(c+B)^{p^{-j}}
       \quad (b\in B_H,\ c\in C_H).                              \tag{8}
\]
The inverse Frobenius on the roots of unity is a bijection.
For well-definedness, compare two decompositions over a common
denominator and divide the equality of the character values
by the indicated \(p\)-power in this group of roots of unity.
This uses \(B_H\cap C_H[1/p]=C_H\). The formula then gives a
multiplicative character and hence a coefficientwise Hahn
automorphism. It preserves \(W_H\): it preserves \(F_H\) and
maps each of its Galois \(p\)-layers to another Galois \(p\)-layer
in \(G\). All automorphisms of \(F_H/F\) lift in this way. As
\(W_H/F_H\) is normal, this proves \(W_H/F\) Galois. The lifts
are a homomorphic section of the restriction by (8).
Thus \(\operatorname{Gal}(W_H/F)=P_H\rtimes D_H\) canonically.

For \(H\subset H'\), base change of finite Galois \(p\)-layers
shows \(W_H\subset W_{H'}\). Since \(F_{H'}/F_H\) has degree
prime to \(p\), its intersection with the pro-\(p\) extension
\(W_H/F_H\) is \(F_H\). This gives surjective restrictions
\(P_{H'}\to P_H\). The tame characters and their lifts restrict
compatibly by (8), so the union and inverse limits give (2).
Their topologies agree: any restriction to a finite subextension
of \(R\) takes place inside a single \(W_H\). The wild kernel
\(P\) is free by the same finite lifting criterion as before.
Indeed a continuous map from \(P\) to a finite group factors
through some \(P_H\): by compactness, its open kernel contains
the kernel of a stage projection, using directedness to combine
finitely many stages. As the stage projection is onto, solve
the lifting problem there. Similarly the character spaces
form the direct limit of the \(U_H\). In fact the transition
maps are literal inclusions: if \(b\in B_H\) is not divisible
by \(p\) there, it cannot become \(p\)-divisible in \(B_{H'}\)
because the quotient \(B_{H'}/B_H\) has prime-to-\(p\) order.
The support criterion therefore gives \(\bigcup_H U_H\).

For \(u\in U_H\), its character on \(P_H\) is
\(\chi_u(g)=g(w(u))-w(u)\). If \(\sigma\) is the lift of
\(\eta\), the character of \(\sigma u\) is
\(\chi_u(\sigma^{-1}g\sigma)\). In fact \(\sigma w(u)\) is
a root for \(\sigma u\), and \(\sigma\) fixes \(\mathbf F_p\).
The action on \(u\) follows from (8) at depth zero, giving (3).

## 5. Exactly which mixed actions occur

First \(C_H=pC_H\) for every \(H\) if \(C=pC\). For \(c\in C_H\)
there is an integer \(m\) prime to \(p\) with \(mc\in C\), and
Bézout expresses \(c/p\) as an integral linear combination of
\(c\) and \((mc)/p\in C\). Conversely \(C\) is \(p\)-pure in
\(C_H\), as the quotient has prime-to-\(p\) order. Hence nonzero
wild character space is the same condition \(C\ne pC\) in
every chart. If \(U_H=0\) then \(P_H=1\), either by freeness
or by the finite \(p\)-group character argument in §2.

Now suppose \(C\ne pC\) and fix a negative primitive
\(b_0\in C\). Every \(a\in H_0\) has a negative
representative in \(C_H\setminus pC_H\). To see this,
take \(c\in C_H\) of that class and replace it by
\(c-pm(|c|+|b_0|)\), where \(m=\exp(H)\) (use \(m=1\) if
\(H=0\)). This is negative, with the same tame class and the
same residue modulo \(pC_H\). If it is not primitive, add
\(mb_0\), which remains negative and makes it primitive.
For any such negative primitive \(b\), the exponents
\((1+pmj)b\) for \(j\ge0\) are distinct negative primitive
representatives of \(a\). Their monomials are linearly
independent over \(k\).

Decompose \(U_H\) by the finitely many tame cosets. Over
\(k\) the factor of the \(a\)-coset has the scalar character
\(\eta\mapsto\eta(a)\) of \(D_H\), by (3).
All \(m\)-th roots of unity in \(K\) belong to \(k\), since
Frobenius permutes them. Finite-dimensional simple
\(\mathbf F_p[D_H]\)-modules are indexed by Frobenius orbits
of these scalar characters in the splitting field
\(\mathbf F_p(\mu_m)\): over that field the basis of
character idempotents diagonalizes the group algebra, and
Frobenius permutes the idempotents with descent to
\(\mathbf F_p\). The perfect finite character pairing
identifies these orbits with multiplication-by-\(p\) orbits
in \(H\). The \(D_H/D_0\) simple modules are the orbits in
\(H_0\). Each occurs in \(U_H\) with infinite multiplicity,
as seen by the distinct monomials just constructed, whose
coefficients can carry the finite field generated over
\(\mathbf F_p\) by \(\{\eta(a):\eta\in D_H\}\). No others
occur, because \(D_0\) acts trivially on all of \(U_H\).
Consequently every finite-dimensional \(D_H\)-module
on which \(D_0\) is trivial embeds equivariantly in \(U_H\),
using semisimplicity for a group of order prime to \(p\).

In fact \(D_0\) acts trivially on the group \(P_H\), not only
on its characters. For a \(D_H\)-stable finite quotient \(Q'\)
of \(P_H\), its characters inject equivariantly into those of
\(P_H\), so \(D_0\) acts trivially on \(Q'/\Phi(Q')\). The
kernel of \(\operatorname{Aut}(Q')\to
\operatorname{Aut}(Q'/\Phi(Q'))\) is a \(p\)-group.
Indeed it acts freely on the set of lifts of any fixed ordered
basis of \(Q'/\Phi(Q')\), all of which generate \(Q'\) by the
finite \(p\)-group maximal-subgroup argument. That set has
size \(|\Phi(Q')|^{\dim Q'/\Phi(Q')}\). Therefore a prime-to-\(p\)
element acting trivially on the quotient acts trivially on \(Q'\).
The \(D_H\)-stable quotients detect every element, by intersecting
the finitely many conjugates of each open normal subgroup,
which proves the assertion. Conversely each tame character
not in \(D_0\) acts nontrivially on a monomial in \(U_H\), so
\(D_0\) is the exact action kernel when wild classes exist.
The onto projections to every \(P_H\) identify the global
kernel as the annihilator of the union of the \(H_0\), which
is exactly \(T_\mu\cap((A_\infty+B)/B)\). This gives the necessity in
Theorem C for any quotient inducing the given tame marking.
Even if the chosen complement were not induced by the section,
its image would differ by conjugation by a member of the finite
normal \(p\)-group, by Schur–Zassenhaus, which does not affect
triviality of the action.

For sufficiency, take \(Q\) as in the theorem. Let
\(V=Q/\Phi(Q)\), an \(\mathbf F_p[D_H]\)-module, and place its
dual equivariantly in \(U_H\) by the preceding argument.
Dualizing the injected finite-dimensional character space
gives a continuous equivariant surjection \(P_H\to V\);
independence of the selected characters guarantees surjectivity.
It extends to a homomorphism
\[
         P_H\rtimes D_H\longrightarrow V\rtimes D_H
\]
fixing the \(D_H\) coordinate. We lift it through
\(Q\rtimes D_H\to V\rtimes D_H\). In fact every finite discrete
\(p\)-primary module \(N\) for \(P_H\rtimes D_H\) satisfies
\(H^2(P_H\rtimes D_H,N)=0\): the free pro-\(p\) group \(P_H\)
has \(p\)-cohomological dimension at most one, and averaging
over the prime-to-\(p\) group kills its higher cohomology on the
\(p\)-primary rows of the Hochschild–Serre spectral sequence.
Use a finite filtration of \(\Phi(Q)\) given recursively by
\(N_{i+1}=N_i^p[Q,N_i]\), starting at \(N_0=\Phi(Q)\).
Each term is characteristic in \(Q\), each successive factor
is elementary abelian, and the sequence terminates because
it is inside the finite descending lower \(p\)-central series
of \(Q\). To see this last termination directly, use a central
series of \(Q\) with order-\(p\) factors: iterating takes each
product of powers and commutators one step down that series.
At each quotient stage, the obstruction to lifting is the
pulled-back extension class in \(H^2\) with that elementary
abelian kernel module. It vanishes by the preceding calculation;
this permits the nontrivial \(D_H\)-action in the kernels.

The final homomorphism onto \(Q\rtimes D_H\) induces the
same map to \(V\rtimes D_H\). Its image of \(P_H\) surjects onto
\(Q/\Phi(Q)\) and thus equals \(Q\), and it is onto \(D_H\).
If needed conjugate the lift by an element of \(Q\) so that
its section agrees with the prescribed complement, by
Schur–Zassenhaus. This leaves the marked tame quotient fixed.
Its kernel cuts out the required field. Conversely every
finite Galois extension was shown in §4 to lie in its own
\(W_H\), so the finite marked criterion is exhaustive. Given \(H_0\), the
finite character-pairing table, the truth of \(C=pC\), and the
finite action table, the criterion is decidable by scanning the
tables; the test takes at most \(|D_H|(|H_0|+|Q|)\) scalar or
group equality checks. This does not assert an algorithm to find
\(A_\infty\) from an arbitrary implicit presentation, or produce
an explicit defining polynomial for each realization.

## 6. Same quotient, different groups

Take \(p=3\), \(K=\mathbf F_3\), \(B=\mathbb Z e_1\oplus
\mathbb Z e_2\) in the lexicographic order. Consider the two
coordinatewise ordered extensions
\[
 A_\parallel=\tfrac12\mathbb Z[1/3]e_1\oplus\mathbb Z e_2,
 \qquad
 A_\perp=\mathbb Z[1/3]e_1\oplus\tfrac12\mathbb Z e_2 .
\]
Both exponent quotients are abstractly \(C_{3^\infty}\oplus C_2\).
Both have \(C=\mathbb Z e_1\), so even the relative base
Artin–Schreier space \(U_0\) is the same. In both, the only
nonzero available tame subgroup is \(H=C_2\). Its primitive
wild core projects onto \(H\) in \(A_\parallel\) and trivially
in \(A_\perp\). Thus the full wild/tame groups in (2) can have
different actions, detected by the finite quotient \(S_3\).
For \(A_\parallel\) there is the explicit field
\(F(r,\xi)\) with
\[
 r=t^{e_1/2},\qquad
 \xi=\sum_{n\ge1}t^{-e_1/(2\cdot3^n)},\qquad
 \xi^3-\xi=r^{-1}.
\]
The latter has degree three over \(F(r)\) by §3; its
translations by \(\mathbf F_3\) and the lift
\((r,\xi)\mapsto(-r,-\xi)\) give \(S_3\).
For \(A_\perp\), any \(S_3\) Galois extension would have tame
group \(C_2\) and nontrivial action on \(C_3\), which is
excluded by Theorem C. This example makes no assertion about
nonnormal cubics. The obstruction is the actual image of the
infinitely divisible subgroup in the tame coordinate, not a
property of the abstract quotient alone.

The same comparison detects an action on a **nonabelian** wild
group. Take \(p=2\), \(K=\mathbf F_4\), the same \(B\), and
replace \(1/2,\mathbf Z[1/3]\) above by \(1/3,\mathbf Z[1/2]\).
Now the tame group is \(C_3\). It acts on the quaternion
group \(Q_8\) by cycling \(i,j,k\) (and fixing the central
sign). The marked group \(Q_8\rtimes C_3\) is realized in
the parallel case by Theorem C, but cannot arise in the
transverse case. This uses the nonabelian lift provided by
§5, not a conclusion about whether an individual trace
polynomial supplies a chosen \(Q_8\)-generator.
