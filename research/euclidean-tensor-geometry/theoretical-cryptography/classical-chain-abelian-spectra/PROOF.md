# Abelian subgroups of symplectic and unitary groups over finite chain rings

## 1. Results

Let R be a finite commutative chain ring of length e≥1, uniformizer π, and residue order q of odd characteristic p. Write e=2h+o with o∈{0,1}, and let V be free of rank 2n with a perfect alternating R-bilinear form. Its automorphism group preserving the form is Sp(V). All abelian-subgroup orders below are cardinalities of groups, not orders of individual elements. Define
~~~text
 S(n) = h n(2n+1) + o n(n+1)/2,
 G(m) = h (m²+1) + o (floor(m²/4)+1) − 1,
 ν(m) = floor(m/2)² + [m≥3 and m odd],
 U(m) = h (m²+1) + o (1+ν(m)) − 1.                         (1)
~~~
The symbols S,G,U depend also on e; n,m≥1. In particular, for e=1 they are n(n+1)/2, floor(m²/4), and ν(m). The field exponent ν is due to W. J. Wong.

**A. Global extrema and equality.** The largest abelian p-subgroup of Sp(V) has order q^{S(n)}; its largest unrestricted abelian subgroup has order 2q^{S(n)}. Every largest unrestricted subgroup has prime-to-p part {±I} and is the direct product of this group with a largest abelian p-subgroup. Write K_j for the group acting as the identity modulo π^j, and use Cayley coordinates X=(g−I)(g+I)^{-1} for p-subgroups.

- If e=2h, the unique largest abelian p-subgroup is K_h.
- If e=2h+1≥3 and n≥2, all largest abelian p-subgroups are obtained by taking within K_h the full Cayley preimage of one residual Lagrangian subspace L: require π^{-h}X modulo π to belong to the space of skew-adjoint maps killing L and with image in L. The expression π^{-h}X modulo π means the canonical leading layer, not division in R.
- If e=2h+1≥3 and n=1, replace that residual subspace by an arbitrary line in the three-dimensional residual Lie algebra.
- At e=1 the known field classification gives one largest abelian p-subgroup per residual Lagrangian, including n=1.

Thus the numbers of largest subgroups, either p-subgroups or unrestricted, are 1 for even e, q²+q+1 for e≥3 odd and n=1, and ∏_{j=1}^n(q^j+1) otherwise. At e=1 we recover the odd-characteristic field result, not a new classification of finite-field symplectic groups.

**B. Specified prime-to-p part.** Let T≤Sp(V) be a specified embedded abelian subgroup of order prime to p. Its scalar algebra R[T] is a product of unramified chain extensions. The form adjoint permutes its local factors. In the orthogonal decomposition by adjoint orbits there are the following blocks:

| Type | Algebra and module | Half-rank cost | Maximum p-exponent in base q |
| --- | --- | ---: | ---: |
| symplectic | R acts on a symplectic module of rank 2m | m | S(m) |
| split pair | two mutually dual factors of residue degree f, each of module rank m | fm | f G(m) |
| unitary | one factor of residue degree 2f, with nontrivial adjoint on scalars, module rank m | fm | f U(m) |

If E_T is the sum in the last column, the largest abelian subgroup whose prime-to-p part is exactly T has order |T|q^{E_T}; every intermediate order |T|p^j up to it is attained. The unitary formula is sensitive to the nonsplit form, not just to the base extension of its Lie algebra: an odd rank m=2r+1≥5 has true maximum residual commuting dimension r²+2, which is smaller than the split dimension r(r+1)+1.

**C. Order spectrum.** Take any multiset of the three types in the table, with their displayed cost summing to n; for the latter two types choose any f≥1, and for all types take m≥1. Set
~~~text
 W = 2^{number of symplectic blocks}
      ∏_{split blocks}(q^f−1) ∏_{unitary blocks}(q^f+1)
      · q^{sum of the last column}.                           (2)
~~~
The set of abelian subgroup orders of Sp(V) is exactly the union of the positive divisor sets of these W. In particular the largest prime-to-p order is (q+1)^n. The profile formula does not assert a polynomial-time enumeration or a classification of all abstract group types.

**D. Full unitary groups.** Let R_2/R be the unramified quadratic chain extension, and let U_n be the full group preserving a perfect Hermitian form of rank n over R_2 (not a special or projective group). The analogue of B and C uses two types:
~~~text
   self-dual:  f odd, cost fm, scalar factor q^f+1, p-exponent f U(m);
   paired:    f≥1,  cost 2fm, scalar factor q^{2f}−1, p-exponent 2f G(m).
~~~
For an embedded abelian prime-to-p T, the centralizer blocks of these types give the maximum |T| times the q-power from the p-exponent sum. For the order spectrum, take all profiles of cost n and all divisors of the product of scalar factors and the q-power. The largest prime-to-p order is (q+1)^n. The unrestricted maximum order is
~~~text
       (q+1) q^{U(n)}                       if e≥2;
       (q+1)^n                             if e=1 and n≤3;
       (q+1) q^{n²/4}                       if e=1 and n≥4 is even;
       (q+1)^2 q^{(n−1)²/4}                 if e=1 and n≥5 is odd.       (11)
~~~
In e≥2 every maximizer has the full scalar norm-one prime-to-p part. The field prime-to-p and p-part inputs should not be confused with the unrestricted maximum; in odd field rank n≥5 the latter combines an even-rank block and a rank-one block.

## 2. Field linear algebra and a strict two-subspace inequality

For a field K of odd characteristic use the defining trace pairing tr(XY) on g=sp_{2n}(K). It is nondegenerate: in symplectic coordinates X=(A,B;C,−A^t) with B and C symmetric, the pairing is twice the usual trace pairing on the unrestricted A block, with the two symmetric blocks paired oppositely. The trace pairing on symmetric matrices is nondegenerate (the off-diagonal terms have coefficient 2). Thus for any subspace D⊂g, the annihilator of [g,D] under trace is the centralizer C_g(D), by cyclicity and invariance of trace. For gl_m, the same assertion uses the nondegenerate defining trace pairing without a characteristic restriction.

For a commuting subspace D≠0 of g, we claim the strict inequality
~~~text
             dim D + dim C_g(D) < dim g.                      (3)
~~~
Extend to an algebraic closure, which preserves all relevant dimensions since centralizers and brackets come from linear maps. The semisimple elements of D are simultaneously diagonalizable. The form pairs the joint eigenvalue spaces of weight λ and −λ, with a symplectic restriction on weight zero. This puts all semisimple elements of D in one diagonal Cartan t_0. More explicitly, one may choose finitely many spanning semisimple elements, diagonalize their commuting actions, and choose mutually dual bases in opposite weight spaces and a symplectic basis in the zero space.

Conjugate t_0 by the symplectic shear (I,I;0,I) in this basis, giving t_1 with t_0∩t_1=0: conjugation gives an extra off-block ±2A on a Cartan element (A,0;0,−A), and 2 is a unit. Take x∈t_1 regular diagonal in its conjugate basis, with n distinct nonzero eigenvalues no two opposite. Its centralizer in g is t_1. Every element of t_1 is semisimple, so D∩t_1=0. Hence ad(x) is injective on D and dim[g,D]≥dim D. If there were equality then [g,D]=[x,D], whose elements all pair to zero with x. Invariance and nondegeneracy of trace would force x to commute with D, contradicting injectivity and D≠0. This proves (3); for D=0 one has equality in the weak version.

For gl_m one can use two diagonal Cartans intersecting exactly in the scalar line. For example conjugate the diagonal Cartan by I+Σ_{j>1}E_{1j}; the resulting off-diagonal entries for a diagonal D vanish exactly when D is scalar. We obtain
~~~text
 dim D + dim C_gl(D) ≤ m²+1; if D∩K I=0 the bound improves to m².    (4)
~~~
The argument is ad(x) with distinct eigenvalues as above, now with kernel contained in D∩KI. Both conclusions remain valid for commuting subspaces of the skew-Hermitian Lie algebra over the fixed field of a quadratic finite-field extension. Tensoring this Lie algebra to an algebraic closure of the fixed field gives gl_m: the extension field then splits in two factors, and the adjoint exchanges them and determines the second coordinate from the first. Brackets and centralizer dimensions descend. If the original commuting subspace consists of nilpotent matrices, so does its scalar extension, since it is simultaneously strictly triangularizable over the algebraic closure. It therefore misses the scalar line after this base change, too.

We need the abelian dimension in the symplectic Lie algebra:
~~~text
              max dim D = n(n+1)/2.                            (5)
~~~
Over an algebraic closure take the simultaneous generalized weight decomposition of the commuting family. Skew-adjointness pairs weights λ with −λ. To see orthogonality, if λ(X)≠−μ(X) for one member X then X−λ(X) is nilpotent on the first generalized space, and X+λ(X) invertible on the second; adjointness moves a sufficiently high power from one side to the other. On an opposite nonzero pair of dimension 2a the first restriction determines the other; its dimension as a commuting matrix space is at most floor(a²/4)+1 by Schur–Jacobson.

The weight-zero block consists of commuting nilpotents in sp_{2b}. Such a family has a nonzero common kernel and fixes a line L, necessarily isotropic; take its induced action on L^⊥/L. The kernel of this action among operators killing L is the Lie algebra radical of the stabilizer, with coordinates (w,c)∈K^{2(b−1)}⊕K and bracket (0,2⟨w,w'⟩). This can be seen in a basis L,W,L': the operators have block form (0,w^t J,c; 0,0,w; 0,0,0), with J the alternating matrix on W. An abelian subspace of this radical has dimension at most (b−1)+1=b, by isotropy of the w-projection. Induction proves the bound b(b+1)/2. Adding the bounds on all blocks proves (5) by the superadditivity of n(n+1)/2 and floor(a²/4)+1≤a(a+1)/2. The one-block all-nilpotent bound is attained by the upper-right symmetric block, which squares to zero. For n≥2 equality in (5) implies D consists of nilpotents: the superadditivity is strict if there are two positive-size factors, and a single opposite nonzero pair of half-rank n has strict Schur bound for n≥2.

For a finite field, Cayley maps a commuting nilpotent subspace injectively to a commuting set of unipotent isometries. Those generate a finite abelian p-subgroup, since they are simultaneously upper unitriangular over the algebraic closure. Conversely the Cayley images of an abelian p-subgroup span a nilpotent commuting subspace by the same simultaneous triangularization. In particular, the equality classification of residual nilpotent D in symplectic rank 2n follows from Wong, Theorems 5–7: an abelian p-group attaining q^{n(n+1)/2} fixes a Lagrangian pointwise and equals its full pointwise stabilizer. The Cayley image of that group is exactly the upper-right symmetric space for that Lagrangian. One may take r=1 in Wong's statements because a p-group of linear isometries has a nonzero common fixed vector; here commutativity and simultaneous unipotent triangularization suffice. At n=1 this classifies only nilpotent lines, not all lines in (5).

## 3. The nonsplit unitary middle layer

Let k_2/k be a quadratic finite-field extension of odd characteristic and |k|=q. In the Lie algebra u_m of skew-adjoint maps of a nondegenerate Hermitian k_2-space, the maximum dimension of a commuting k-subspace is
~~~text
                   c(m)=1+ν(m).                               (6)
~~~
By Cayley and simultaneous triangularization as just explained, the maximum dimension among commuting subspaces containing only nilpotent maps is the exponent of the largest abelian p-subgroup of the field unitary group. Wong, Theorem 1, gives exactly ν(m), including m=1. Adjoining the one-dimensional anti-fixed scalar line to such a space gives the lower bound in (6).

For the upper bound take a commuting k-subspace D⊂u_m. The k_2-algebra A it generates is a finite-dimensional commutative algebra stable under the semilinear adjoint *. It has a canonical semisimple copy of its quotient by the radical: choose N such that all residue fields of A are subfields of F_{q^{2N}}, and lift all their elements uniquely as roots of X^{q^{2N}}−X via the nilpotent simple-root lemma. These roots form a subring by Frobenius, are stable under *, and map bijectively to A/rad(A). In particular the additive semisimple/nilpotent decomposition in A is *-stable. The primitive idempotents in the copy are fixed or paired by adjoint.

On a fixed-idempotent component, the coefficient field is F_{q^{2f}} over k_2; the induced involution is nontrivial because it is already nontrivial on k_2, so its fixed field has size q^f. The form on the block becomes a nondegenerate Hermitian form over the larger field by balanced trace, exactly as in §5 below (one traces to k_2 and begins with a Hermitian rather than alternating form). The block rank over k_2 is fm_0, where m_0 is its rank over F_{q^{2f}}. The semisimple skew part is scalar, of k-dimension f; the nilpotent skew images commute, and extending their k-span to the fixed field F_{q^f} keeps them commuting and nilpotent. Thus the nilpotent part has k-dimension at most f ν(m_0) by the nilpotent statement. The total bound on this block is f c(m_0).

For two paired idempotents the form pairs the blocks perfectly, and a skew operator on the pair is determined by its action on the first block. The two component fields have equal degree f over k_2, and the two module ranks over their fields are equal, say m_0. The contribution to module rank over k_2 is 2f m_0. Extend the commuting restriction to its coefficient field, and apply Schur–Jacobson there; the k-dimension bound is 2f(floor(m_0²/4)+1).

Now c(1)=1, c(2r)=r²+1 for r≥1, and c(2r+1)=r²+2 for r≥1. These give c(a+b)≥c(a)+c(b): when both a,b≥2, write them 2r+ε,2s+δ; the difference is 2rs−1 if ε+δ≤1, and 2rs+2r+2s−2 if both odd. If one is 1 the inequality follows directly from the same displayed values, including (1,1). Therefore f c(m_0)≤c(fm_0). For paired components, 2(floor(m_0²/4)+1)≤m_0²+1 (including m_0=1), and f(m_0²+1)≤f²m_0²+1=c(2f m_0). Add over blocks and apply superadditivity. This proves (6) over the actual nonsplit field, not just after base extension.

## 4. Cayley and complementary congruence layers

Write g_R for the symplectic Lie algebra over R, or the skew-Hermitian Lie algebra over a quadratic unramified extension of R, considered as an R-module. The former is free of rank n(2n+1); the latter is free of rank m², since the anti-adjoint projection (X−X*)/2 exhibits a direct summand of a free R-module and commutes with reduction. Over the residue field its dimension m² follows also by splitting the extension over the algebraic closure. The same anti-adjoint projection shows that every residual skew-adjoint element has a skew-adjoint lift.

If H is an abelian p-subgroup of the isometry group, reduction of each element is unipotent; thus g+I is invertible and Cayley is defined. Its images are mutually commuting skew-adjoint matrices. Take their R-linear span A⊂g_R, whose length bounds |H| by q^{length_R(A)}. The leading layers A_i are the images of A∩π^i g_R in π^i g_R/π^{i+1}g_R identified with the residual Lie algebra, for 0≤i<e. They are nested and
~~~text
 length_R(A)=Σ_i dim A_i,     [A_i,A_j]=0 if i+j<e.           (7)
~~~
The bracket relation follows by taking lifts and looking at leading degree i+j; nesting follows by multiplication by π. The lowest layer A_0 consists of nilpotents by simultaneous strict triangularization of the residual Cayley images. Other layers are not required to be nilpotent.

Pair i with e−1−i for 0≤i<h. Then A_i is abelian and both layers commute with it. In the symplectic case (3) bounds each paired sum by n(2n+1), strictly if the smaller-index layer is nonzero. At odd length the middle A_h has (5) as a bound. This proves the upper exponent S(n). Equality forces all low layers zero, all high layers full, and the middle, if present, to have maximal dimension. Since the size of the Cayley image equals the cardinality of A at equality, the set is exactly the R-submodule A. At even e this forces A=π^h g_R. At odd e≥3 it is the full inverse image of a maximal commuting residual space in π^h g_R modulo π^{h+1}g_R. At n≥2 use the equality description after (5); at n=1 every line commutes. This accounts for all the cases in assertion A, with e=1 supplied by the field result.

These candidates really give p-subgroups. For even e, the Cayley composition on π^h g_R is addition because products vanish. For odd e≥3 the full inverse image of a middle commuting space is pairwise commuting modulo π^e by (7) read at degree 2h; only the residual commutators of the middle space can matter. For commuting X,Y its group law in Cayley coordinates is (X+Y)(I+XY)^{-1}=X+Y, because XY(X+Y)∈π^{3h}=0 and I+XY is a unit. The image is therefore a p-group of the exact bound and all its members reduce to I. The case e=1 is attained by the square-zero upper-right block.

In the unitary case e=1 use Wong. When e≥2, (4) bounds each pair by m²+1, strengthened to m² for the first pair by nilpotence of A_0. The middle (if odd) is bounded by (6). This gives U(m) as an upper bound. For even e take the Cayley subgroup of π^h g_R, of size q^{hm²}; for odd e≥3 take the full inverse image of a maximal residual commuting space containing the anti-fixed scalar line, of size q^{hm²+c(m)}. These are abelian p-subgroups by the same group law. Multiply either one by the central principal norm-one units. The latter have size q^{e−1}: the scalar Cayley bijection identifies them with π times the free rank-one anti-fixed scalar module. The respective intersections with the chosen deep subgroup have sizes q^h (even) and q^{h+1} (odd), by their scalar leading layers. In the odd case the middle contains the anti-fixed scalar line, so there is no extra restriction. The product proves the claimed upper bounds are attained. Thus over an unramified quadratic chain ring relative to a base of residue q, the formula U(m) holds for every unimodular Hermitian form of rank m.

For split GL_m over a chain ring the exact maximum p-subgroup order is q^{G(m)}. Indeed the homocyclic additive bound D=h(m²+1)+o(floor(m²/4)+1) is a special case of the pinned chain-centralizer theorem. A scalar algebra generated by an abelian p-subgroup is local with scalar residue: each p-element maps to 1 in all residue fields, so the residue maps agree on all generators and on the scalar image. The group order is at most q^{D−1}. The half-split construction of the additive theorem has connected level-one diagonal constraints (choose both sides at e=1 when m≥2), and its off-diagonal part is square-zero. This gives a local extremal algebra with scalar residue, whose principal units attain q^{D−1}. For rank one the scalar chain ring itself gives the same result. This is also the p-part of [the mixed-chain order spectrum theorem](https://github.com/mxym/math/blob/d1598e55d2395f32d759ee4c9f3193349121f199/research/euclidean-tensor-geometry/theoretical-cryptography/chain-module-abelian-order-spectrum/PROOF.md).

## 5. Fixed prime-to-p subgroup and the spectrum

Let T be as in B. Its generated scalar algebra A=R[T] is commutative, and as a finite Artinian ring factors into local factors. A primitive idempotent of A splits the free R-module V into a nonzero direct summand V_i, which is again free over R. On this block R therefore acts faithfully. The factor's residue field extension of k lifts to an unramified chain extension S_i⊂A_i: take a monic lift of its irreducible residue polynomial and solve for a root by Newton correction in the nilpotent radical. The map is injective since a nonzero ideal of S_i contains a nonzero scalar power of π. Here S_i is free over R by the monic presentation, and chain because its maximal ideal is πS_i. Each image of t∈T is a root of X^{|T|}−1 with unit derivative, so the unique lift of its residue already lies in S_i; therefore A_i=S_i. The S_i-module V_i is free as well: every cyclic factor S_i/(π^r) restricts to deg(S_i/R) copies of R/(π^r), and the R-module is free, so all these r equal e.

The form adjoint * maps t to t^{-1}, so it preserves A and permutes its idempotents. Distinct idempotents pair to zero unless they are adjoint partners, since ⟨ε_i v, ε_j w⟩=⟨v,ε_i^*ε_j w⟩. For a two-idempotent orbit the two modules are perfectly dual, over coefficient rings identified by *. An isometry centralizing T is S_i-linear on them, and any invertible S_i-linear map on the first gives its contragredient on the partner. This is the split GL block. On a fixed idempotent where * acts trivially on S_i, the projected t is its own inverse, hence ±1 (2 is a unit and S_i is local). Then S_i=R and the block is symplectic.

On a fixed idempotent with nontrivial adjoint on S_i, its order is two. For unramified rings the residual reduction determines every scalar automorphism by unique lifting of a primitive residue root; so S_i has degree 2f over R and the adjoint reduces to the finite-field involution. Its fixed subring R_0 is the unramified degree-f extension of R. Indeed a monic primitive root for the fixed residue subfield has a unique lift in S_i, fixed by adjoint; it generates R_0. To see that there are no further fixed elements, take any fixed x, subtract the matching residue element in R_0, write the difference as πy, and replace y by (y+y*)/2, which is fixed. Iterate along the nilpotent filtration. The same monic construction over R_0 makes S_i a rank-two unramified chain extension of it.

The trace pairing of an unramified chain extension is perfect: its reduction is the separable finite-field trace pairing, so its Gram determinant is a unit. Write σ for the involution of S_i and use the trace pairing to define B(v,w)∈S_i by
~~~text
       Tr_{S_i/R}(s B(v,w)) = ⟨sv,w⟩    for all s∈S_i.       (8)
~~~
Balanced adjointness gives S_i-linearity in the first argument, σ-linearity in the second, and B(w,v)=−σ B(v,w); the trace is invariant under σ. The form B is unimodular since its kernel would be in the kernel of the R-form on this block. More explicitly its map to the twisted dual is injective on finite modules of the same cardinality, hence bijective. Multiply B by a unit η satisfying ση=−η (lift a nonzero residue anti-fixed element and anti-average) to get a Hermitian form. An S_i-linear map preserves the original R-form exactly when it preserves this Hermitian form, by (8). This gives the unitary block. The same argument with original Hermitian form and trace to k_2 gives the Hermitian pairing cited in §3, with plus rather than minus in the involution identity; in that case trace intertwines the larger involution with conjugation on k_2.

The centralizer of T is the product of these three types. Any abelian subgroup with prime-to-p part exactly T is T×P, with P an abelian p-subgroup of the centralizer, and conversely. Section 4 computes each p-maximum, and all intermediate p-powers exist inside a maximizing abelian group. This proves B.

The projections of T to the scalar factors are prime-to-p and inject after reduction on each image: the principal units of an unramified chain ring are a p-group. On a split pair their combined size divides q^f−1; on a unitary factor it divides q^f+1 by the residual norm-one relation t* t=1; on a sign-symplectic factor it divides 2. Jointly T embeds in the product of these prime-to-p factors. Combine this with B to conclude that any abelian subgroup order divides W in (2).

Conversely every profile can be realized by a direct orthogonal sum. For each symplectic block use a standard symplectic R-form. For a split pair take dual free S-modules of rank m with alternating cross-pairing formed by Tr_{S/R}, where S has degree f. For a unitary block use an unramified degree-2f ring with involution and its fixed degree-f ring, and take the trace to R of a unimodular skew-Hermitian S-form obtained by multiplying a diagonal Hermitian form by an anti-fixed unit. Each is a perfect alternating R-form: in the unitary case trace of an anti-fixed element is zero, and nondegeneracy follows from the perfect trace pairing. The resulting alternating form is equivalent to the given one: over a local ring, choose a vector pairing to a unit, rescale its partner to give a hyperbolic pair and induct on its free orthogonal complement. Put on each block the full scalar prime-to-p group, of size 2, q^f−1 or q^f+1 respectively, commuting with an abelian p-subgroup of the exact block maximum. These scalar groups exist by unique Hensel lifting of roots of X^d−1 of the indicated prime-to-p order d. On the norm-one block σ commutes with the lift and inversion, so the lifted roots retain norm one. This constructs a subgroup of order W. Its positive divisor orders are also attained. Finally q^f+1≤(q+1)^f and every block cost is at least its degree parameter, so the largest prime-to-p order is at most (q+1)^n; n norm-one unitary rank-one blocks attain it. This proves C.

## 6. Unrestricted comparison and counts

For a profile with b blocks of half-ranks a_i totaling n, let s be its number of sign-symplectic blocks and c=b−s. The exponent S(n) is the sum of S(a_i) plus
~~~text
                  (4h+o)Σ_{i<j}a_i a_j.                     (9)
~~~
For a split or unitary block of degree parameter f and rank m, its p-exponent is at most fG(m) because ν(m)≤floor(m²/4). But S(fm)−fG(m)≥f. Indeed S has a convex quadratic term and S(fm)≥fS(m). For e=1 use m(m+1)/2−floor(m²/4)≥1. For h≥1 use
~~~text
  S(m)−G(m)
    = h(m²+m−1) + o(m(m+1)/2−floor(m²/4)−1)+1 ≥ 1.
~~~
Each non-symplectic block's scalar prime-to-p factor is at most q^f+1≤q^f(1+1/q), so the factor q^f is paid by the loss. The ratio W/q^{S(n)} is thus at most
~~~text
         2^s (1+1/q)^c / q^{(4h+o)Σ_{i<j}a_i a_j}.           (10)
~~~
For b≥2, 4h+o≥1 and 3^{binom(b,2)}>2^{b−1}, so (10) is strictly less than 2. For a single non-symplectic block it is at most 1+1/q<2. A single sign-symplectic block requires T⊂{±I}, and equality of group order requires all of {±I}, together with a largest abelian p-subgroup. It is attained from §4. This proves the unrestricted statement including q=3, n=1, and the known length-one case.

For odd length the count of Lagrangians is ∏_{j=1}^n(q^j+1): counting pairs of a line and a Lagrangian containing it, and reducing along the line, gives the recurrence L_n(q)=(q^n+1)L_{n-1}(q). Distinct Lagrangians give distinct maximum skew-adjoint spaces because their common kernel, or sum of images, is the Lagrangian itself. At larger odd length and n=1 the line count in the full residual Lie algebra is q²+q+1. This finishes A and its subgroup counts. All arguments use free modules with a unimodular form and odd residue characteristic. There is no characteristic-two or general torsion-form claim.


## 7. The full unitary profile and its optimization

Apply the factor analysis in §5 with scalar ring R_2 instead of R. Adjoints restrict to its nontrivial involution. A fixed local factor of scalar degree f over R_2 has total residue degree 2f over R, and its adjoint involution is the unique order-two automorphism. This involution restricts nontrivially to the quadratic base if and only if f is odd, as is seen in the cyclic finite-field automorphism group. Its fixed ring has residue size q^f, and trace carries its Hermitian form to the original Hermitian form exactly as in (8), now intertwining the scalar involutions. The paired case uses two unramified degree-f extensions of R_2 and a perfect Hermitian cross-pairing. In the fixed case the centralizer is unitary of rank m over the larger quadratic ring; in the paired case it is GL_m over one degree-f extension of R_2. This gives the costs and p-exponents of D. Prime-to-p scalar bounds, the exact result for a specified T, and the divisibility necessity are as in §5.

Conversely all profiles are realized by Hermitian orthogonal sums using the corresponding trace form or Hermitian cross-pairing. One can identify their orthogonal sum with the given form: choose a vector of unit norm, obtained by lifting an anisotropic vector of the nondegenerate finite-field Hermitian form, split off its line, and induct. Such a residue vector exists, since otherwise polarization using both 1 and a conjugation-anti-fixed scalar would force the form to vanish. Every diagonal unit coefficient is a norm: lift a solution in the residue fields, then correct its norm by a square root in the fixed scalar ring of the remaining principal unit (simple-root lifting using 2). Thus all unimodular Hermitian forms of the same rank are isometric. This proves realizability and completes the full order-spectrum assertion. Since q^f+1≤(q+1)^f and q^{2f}−1≤(q+1)^{2f}, the prime-to-p maximum is (q+1)^n, attained by n rank-one blocks.

Here are the arithmetic details of the unrestricted maximum. In e≥2, compare a paired block of cost a=2fm with a single self-dual f=1 block of the same cost. Its increase in p-exponent is
~~~text
 U(a)−2f G(m) = h(2f−1)(2fm²−1)
                  + o(c(a)−2f(floor(m²/4)+1)) + 2f−1
              ≥ 2f .
~~~
The middle term is nonnegative by §3 and h≥1. The p-exponent gain alone pays for q^{2f}−1. For a self-dual f>1 block, replace it by a single f=1 block of cost a=fm. Its increase is
~~~text
 U(a)−f U(m) = h(f−1)(fm²−1)+o(c(a)−f c(m))+f−1 ≥ f,
~~~
since f≥3. Again the gain together with q+1 strictly dominates the old scalar factor q^f+1. After these strict replacements there are only f=1 self-dual blocks. Merging blocks of costs a,b gains
~~~text
 U(a+b)−U(a)−U(b)=h(2ab−1)+o(c(a+b)−c(a)−c(b))+1≥2,
~~~
which strictly pays for the loss of one factor q+1 because q≥3. A single f=1 block is therefore the unique maximizing profile, yielding the first case of (11) and its statement about T.

For e=1 a paired 2fm block has exponent gain f²m²−2f floor(m²/4) on replacement by a single f=1 block. It is at least 2f if m≥2 (use floor(m²/4)≤m²/4) or if f≥2 and m=1. The case f=m=1 is strictly beaten by two rank-one blocks, since (q+1)²>q²−1. A self-dual f≥3 odd block has gain ν(fm)−fν(m) on the single-block replacement. This is at least f−1. For m=1 this is the inequality (f−1)²/4+1≥f−1; for m≥2 use
~~~text
 ν(fm)−fν(m) ≥ f((f−1)m²/4−m/2)+1/4 ≥ f.
~~~
Here the parenthesis is at least 1. The replacement strictly improves order since (q+1)q^{f−1}>q^f+1. So again only f=1 self-dual blocks need be considered.

When e=1, two f=1 blocks with costs at least 2 gain at least 2 in exponent on merging, since c(a+b)−c(a)−c(b)≥1 for a,b≥2, and ν=c−1. Thus any extremal partition has at most one part a≥2, with the rest ones. For odd a≥3, replacing a by (a−1,1) wins a factor (q+1)/q. Among even a=2r≥2, increasing a by 2 wins a factor q^{2r+1}/(q+1)²>1. If n≥4 the largest even a≥4 already beats the all-ones partition since at a=4 the ratio is q^4/(q+1)^3>1 and it then increases. For n=2,3 the all-ones partition beats the only even candidate a=2 by (q+1)/q. This proves the remaining cases of (11).

Garge–Sharma–Singh, arXiv:2105.12930v1 Example 5.7, print the split exponent floor(n²/4) at odd n≥5 for the unitary unipotent and unrestricted orders. Wong's earlier Theorem 1 already rules out that p-exponent for a full unitary group. In particular the printed order (q+1)q^{floor(n²/4)} cannot even occur as an abelian-subgroup order in this range. Formula (11) supplies the unrestricted replacement in the odd-characteristic field case. This statement is about their finite unitary examples, not their general commuting-probability results.
