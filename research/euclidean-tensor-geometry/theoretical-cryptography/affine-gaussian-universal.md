# Universal affine symmetry and factorization of lattice-Gaussian readouts

A nonintegral half-lattice center can create an independent uniform bit even if the lattice Gaussian has no orthogonal splitting in its supplied coordinates. We classify exactly when any such independence is forced **for every positive definite metric**. We also classify every universal linear identity of a given readout and give an exact arithmetic test for equality of two readouts across the whole metric family.

The objects are distributions of completely specified linear or affine maps of a Gaussian on an integer lattice. There is no estimation from observations, hidden parameter recovery, or application to a particular scheme.

## 1. Statement

Let \(c\in\mathbb R^n\) be fixed and \(X_Q\) have mass on \(x\in\mathbb Z^n\) proportional to
\[
                          e^{-(x+c)^{\mathsf T}Q(x+c)},\quad Q\succ0.
\]
The readouts take values in supplied finite abelian groups, and are homomorphisms on \(\mathbb Z^n\) or translates of them. Their images need not be all of the displayed codomains. The precision can be included in \(Q\); universal means for every positive definite \(Q\), or equivalently for every such shape at any fixed positive precision.

**Linear identities and uniformity.** If \(2c\notin\mathbb Z^n\), the laws of an affine readout span the entire real space of signed measures on its image. If \(z=2c\in\mathbb Z^n\), the image carries the involution induced by \(x\mapsto -x-z\); the span of the laws is exactly the space of measures invariant under that involution. In particular:
* The only universally uniform nonconstant readout is a two-valued one with \(2c\in\mathbb Z^n\) and with nonzero image of \(2c\) under its linear part.
* For a linear readout \(L\), a character on its image has zero expectation for every \(Q\) exactly when \(2c\in\mathbb Z^n\), the character has order two, and its value at \(L(2c)\) is \(-1\).

**Universal independence.** Let \(A,B\) be the linear parts of two affine readouts, and \(G_A,G_B\) their images. The two readouts are independent for every \(Q\) exactly in the following cases:
1. at least one readout is constant; or
2. \(z=2c\in\mathbb Z^n\), one image, say \(G_A\), has order two and \(A(z)\ne0\), and the other image has exponent dividing two and \(B(z)=0\).

In the second case the first readout is the universal uniform bit. For a finite list of readout blocks to be mutually independent for every \(Q\), it must have at most one nonconstant block, or exactly two nonconstant blocks satisfying case 2. This includes a partition of many original labels into larger blocks by taking the joint readout within each block. There is no equivalent assertion here for a fixed exceptional Gram matrix.

If neither case holds, at every fixed positive precision independence occurs in a closed, Lebesgue-null subset of the positive definite cone with empty interior, and for almost every shape the independent precisions, if any, form a discrete subset of \((0,\infty)\). In particular, requiring independence throughout any nonempty open metric family already forces the same two alternatives. If the joint image is not the Cartesian product of the two images, the readouts cannot be independent at any metric at all, by full support on the joint image.

**Equality across the family.** Two supplied affine readouts \(L_1,L_2\) with a common target have the same law for every \(Q\) iff they agree pointwise when \(2c\notin\mathbb Z^n\). When \(z=2c\in\mathbb Z^n\), the condition is instead
\[
       \{L_1(x),L_1(-x-z)\}=\{L_2(x),L_2(-x-z)\}
              \quad\text{as multisets, for every }x\in\mathbb Z^n.
  \tag{1}
\]
For rational \(c\) and finite abelian groups given in invariant-factor coordinates, all three universal tests are deterministic bit-polynomial in the supplied data. Neither this time bound nor the symmetry criterion uses evaluation of Gaussian masses.

## 2. Separating every linear identity by varying the metric

For any bounded function \(f\) of an input point, a linear identity of its probabilities can be put in the form
\[
           \sum_{x\in\mathbb Z^n}f(x)e^{-(x+c)^{\mathsf T}Q(x+c)}=0
           \quad \text{for every }Q\succ0.
  \tag{2}
\]
In all applications \(f\) is a bounded test of finitely many supplied readout labels. The matrices \((x+c)(x+c)^{\mathsf T}\) for two different points agree exactly when \(x'+c=-(x+c)\). If \(2c\notin\mathbb Z^n\), this never happens. Otherwise it describes precisely the orbit partition of the involution, including a possible singleton at \(x=-c\).

Choose a single positive definite \(Q_0\) outside the countable union of proper hyperplanes equating any two unequal such matrices. The energies at \(Q_0\) are distinct across the orbits, tend to infinity, and have only finitely many points below any bound. In (2) use \(Q=tQ_0\). The coefficient at the least energy equals zero by multiplying by its leading exponential and letting \(t\to\infty\). The omitted higher terms converge to zero by domination by any fixed positive scalar Gaussian. Iterate in the well-ordered energy list. In this way (2) holds exactly when the sum of \(f\) on **each orbit** is zero. This also proves sufficiency, without passing to a limit, by grouping the actual masses of equal-energy points.

For a readout \(L(x)=a+A(x)\) this says that all linear identities come from antisymmetry under the induced reflection \(y\mapsto 2a-y-A(z)\) on its image, or from the identically zero test when \(2c\notin\mathbb Z^n\). The claimed span follows by annihilators in a finite-dimensional space. A uniform measure is forced across the family iff the orbit partition on the readout image has only one orbit; a nontrivial involution of this type then swaps two labels. For a character \(\chi\) of a linear image, the condition \(\chi(y)+\chi(-y-A(z))=0\) for all \(y\) gives \(\chi(-A(z))=-1\) at zero and then \(\chi(y)=\overline{\chi(y)}\); this is precisely the stated order-two exception. Taking \(f(x)={\bf1}\{L_1(x)=y\}-{\bf1}\{L_2(x)=y\}\) for every target label gives the equality test (1).

The union condition in (1) is compact: the direct and reversed assignments each impose two affine congruence equations on \(x\) in the common finite target, so each feasible assignment is either empty or a coset of a subgroup modulo the target exponent. They cover all inputs exactly when their two sizes minus the size of their intersection equals the whole size. Kernel sizes and consistency of these systems are computed by integer Hermite or Smith form on the supplied invariant factors, without factoring the modulus or iterating through target labels. The same integer linear algebra computes the images and exponents in the other tests. In the no-reflection case pointwise agreement is checked on the offset and on the coordinate generators.

The equality case is not restricted to a single global reflection of the input. For example take \(n=2\), \(c=(0,\tfrac12)\) and target \(\mathbb Z/4\times\mathbb Z/2\). The maps
\[
         L_1(x,y)=(x,y),\qquad L_2(x,y)=(3x,y+x)
\]
agree on even \(x\), and \(L_2=L_1\circ I\) on odd \(x\), where \(I(x,y)=(-x,-y-1)\). Both parity classes are \(I\)-invariant, so (1) holds. Neither choice holds globally.

## 3. One-dimensional witnesses and affine slices

Here are two observations used to make the independence necessity constructive.

First, suppose a primitive integral vector \(v\) has both \(A(v)\ne0\) and \(B(v)\ne0\). Any one-dimensional Gaussian on its integer coefficients with fixed shift \(\tau\), and with sufficiently large precision, makes the two readouts dependent. If the closest integer to \(-\tau\) is unique, take the two events that the respective labels differ from that of the closest point. The next energy shell consists of one or both immediate neighbours; their labels differ for both readouts. At precision \(t\), both event probabilities are \(O(e^{-t\Delta})\), while the intersection is at least a positive constant times \(e^{-t\Delta}\), with \(\Delta>0\) the one-dimensional energy gap. If there are two closest integers, they are consecutive; the limiting equally weighted pair has both labels changing and is dependent. These same arguments work when restricting to a translate of the line, since readout offsets do not affect independence.

Second, such primitive common directions always exist when neither readout is constant. Either a coordinate basis vector works, or take the sum of one basis vector detected by \(A\) and one detected by \(B\); if neither is common alone, the other image in each summand is zero. If an arbitrary primitive direction \(v_0\) has been prescribed and does not already work, extend it to an integer basis and perform the same construction in that basis. A common basis vector other than \(v_0\), or the constructed sum, extends together with \(v_0\) to an integer basis. This is because its projection on the remaining coordinates contains a coefficient \(1\). More generally the same construction works for any two nonzero homomorphisms restricted to the free complement of \(v_0\).

We use block diagonal metrics in selected integer coordinates, with the precision on unused directions tending to infinity. If the shifted sublattice in those directions has a unique minimizer, the independent mass there tends to a point, so its only effect on the selected readouts is a translation. Any strict dependence in the limiting selected law persists for a finite metric, because the set of product laws on two finite alphabets is closed. One can also compare conditional laws on events of positive mass in the limit, by continuity. In the arguments below involving a rare but positive label, we first find a finite metric on the selected plane producing the strict inequality and only then increase the precision on unused dimensions.

### Centers not at half-lattice points

For rational \(c\), write it, after an integer translation, as \(\tau v_0\) for a primitive integer vector \(v_0\), with \(\tau\) not a nonintegral half-integer. This follows by taking a primitive direction along an integer numerator for \(c\); for an integer center take \(\tau=0\). If both maps see \(v_0\), concentrate on that line as above. Otherwise take a common direction \(v\) that extends with \(v_0\). In an integer basis beginning with \(v_0,v\), increasing the precision on \(v_0\) freezes its coefficient at its unique closest integer. All other unused directions are centered. Choose the Gaussian along \(v\) with the first observation above and keep its precision fixed while freezing the other directions. Dependence follows.

For irrational \(c\) and \(n\ge2\), there is at most one rational line direction \(v\) with \(2c\in\mathbb Rv+\mathbb Z^n\). Otherwise write \(2c=t_1v_1+u_1=t_2v_2+u_2\) for two independent integer directions and integer \(u_i\). A nonzero two-by-two minor solves \(t_1,t_2\) rationally, forcing \(c\) rational. There are infinitely many primitive common directions: from one such direction \(v\), extend it to a basis and use \(v+kMw\), where \(w\) is another basis vector and \(M\) is a common multiple of the exponents of the image groups. These remain primitive and preserve the readout increments. Choose one avoiding the exceptional line. In integer coordinates starting with this \(v\), the remaining offset \(c_\perp\) has \(2c_\perp\notin\mathbb Z^{n-1}\). For a generic positive transverse metric all its shifted point energies are distinct by the same argument as in §2, hence the transverse Gaussian has a unique closest point. Freeze it and apply the line witness at fixed axial precision. In dimension one take the line itself. This proves that a non-half center never forces independence between two nonconstant readouts.

## 4. Classification in the half-lattice case

The integer-center case was covered by the rational line argument with \(\tau=0\). For a nonintegral half center, after an integer translation and basis change take \(c=v_0/2\) with \(v_0\) primitive. Indeed if \(2c=g v_0\) with \(g\) the positive gcd of its coordinates, \(g\) is odd, so the difference from \(v_0/2\) is in the lattice. We consider nonconstant readouts.

If both maps detect \(v_0\), the two adjacent minima on this axial line already give dependence. If both kill it, use a common supplementary direction \(v\), freeze the directions outside the resulting plane, and use a block diagonal metric there. The \(v_0\) coordinate does not affect either readout and the Gaussian along \(v\) gives dependence. There is thus only the case \(A(v_0)=a_0\ne0\), \(B(v_0)=0\), up to interchanging the two labels.

Take a supplementary \(v\) with \(B(v)=b_0\ne0\), and use the \(v_0,v\) plane with diagonal metric first. In coordinates \(k,l\) along \(v_0,v\), the first \(A\)-component \(k a_0\) tends to the uniform law on \(\{0,-a_0\}\) as its precision increases. Conditional on the \(B\)-label zero, a narrow centered Gaussian in \(l\) has \(l=0\) with probability tending to one. Conditional on \(B=b_0\), its nearest possibilities are \(l=1\) only if \(b_0\) has order greater than two, and \(l=1,-1\) with equal probabilities if its order is two. These limits follow by comparing the discrete one-dimensional energy gaps within each residue class. In the first case the conditional \(A\) baseline is translated by \(A(v)\), and in the second it is the mean of translates by \(A(v)\) and \(-A(v)\). Equality with the original baseline is impossible if \(A(v)\) does not preserve the set \(\{0,-a_0\}\): at least one of the translated sets has a point outside it, with positive mass. Thus such a \(v\) gives a strict difference between conditional laws for finite, sufficiently large selected precisions. Here \(B=b_0\) may have small mass; its conditional limit on the plane is taken with \(B\) explicitly fixed, and we keep a finite plane precision exhibiting the difference before freezing any other coordinates.

The translation stabilizer of the two-point set is trivial unless \(a_0\) has order two, in which case it is \(\langle a_0\rangle\). If \(a_0\) has order greater than two, replace \(v\) by \(v+jv_0\) for a suitable integer \(j\) to make \(A(v)\ne0\), without changing \(B(v)\) or primitivity of the supplementary pair. If \(a_0\) has order two but \(G_A\) is larger, use the second observation in §3 on the free complement of \(v_0\), with the nonzero maps \(B\) and \(A\bmod\langle a_0\rangle\). It produces a supplementary \(v\) with both \(B(v)\ne0\) and \(A(v)\notin\langle a_0\rangle\). Thus universal independence requires \(G_A=\langle a_0\rangle\) of order two.

If \(G_B\) now contains an element of order greater than two, some supplementary basis vector \(v\) has \(B(v)\) of order greater than two, since \(B(v_0)=0\). Instead of a diagonal metric, use on the plane the positive quadratic energy
\[
                t(k+\tfrac12+l/2)^2+T l^2 .
  \tag{3}
\]
Conditional on the \(B\)-labels \(b_0\) or \(-b_0\), the minimal \(|l|\) is attained uniquely at \(1\) or \(-1\). For fixed \(t\) these conditional laws concentrate on those values as \(T\to\infty\): the additional summed factor over \(k\) is one of only two positive one-dimensional Gaussian sums, by parity of \(l\). At \(l=1\) the \(k\)-law has integer center \(-1\); at \(l=-1\) its center is zero. Their parities are opposite with probability tending to one as \(t\to\infty\), whereas \(lA(v)\) is the same bit for \(l=1,-1\). Thus the conditional \(A\)-laws are different for finite choices of both precisions. Universal independence therefore also requires that every element of \(G_B\) have order dividing two.

These necessary conditions are sufficient because the actual involution \(x\mapsto -x-2c\) is a measure-preserving map for every \(Q\). It flips the \(A\)-bit and fixes all the \(B\)-labels. Consequently each \(B\)-label splits its mass equally between the two bits, which is precisely uniformity and independence. Expressed invariantly, the conditions are \(A(2c)\ne0,B(2c)=0\), since every relevant image in the sufficient case has exponent two and \(2c\equiv g v_0\) with \(g\) odd, up to twice a lattice translation. For the multi-block consequence, any two nonconstant universally independent blocks must satisfy this criterion, with exactly one of the two detecting \(2c\); three nonconstant blocks cannot satisfy it for all three pairs. This proves the classification.

## 5. Scope of genericity and relation to other independence criteria

For fixed \(c\), the finite label probabilities are real analytic on the cone of positive definite \(Q\), by normally convergent Gaussian series on neighbourhoods with positive-definite real part and positive normalization. Independence is the vanishing of finitely many joint-minus-product coordinates. If it is not universal, at least one of these functions is not identically zero on the cone. Its zero set has empty interior and Lebesgue measure zero (see [Mityagin](https://arxiv.org/abs/1512.07276) for the elementary real-analytic zero-set fact). At any one fixed precision (for example \(1\)), outside this null set it is also not an identically zero analytic function of scalar precision, so its scalar zeros are isolated in \((0,\infty)\). This proves the stated generic assertions; there is no claim ruling out individual exceptional metrics or giving a metric-uniform numerical gap.

[Agostini and Améndola, Proposition 3.9](https://arxiv.org/abs/1801.02373) characterize independence of unwrapped Gaussian coordinate blocks; they are not considering finite-group pushforwards over all metrics. The [centered sublattice equality theorem](lattice-sublattice-independence.md) and [modular shear frontier](gaussian-modular-shear-frontier.md) treat geometrically restricted fixed centers and fixed metrics. In contrast the statement here varies the whole positive-definite cone to determine universal identities at every real shift. Its basic mechanisms are separation of the sign-paired energies, forcing an affine slice, and the exact sign reflection. It makes no uniformity claim under a restricted symmetry class of metrics in which the anisotropic witnesses might not be allowed.

**Replay.** Run `node verify-affine-gaussian-universal.js`. The non-independence checks use exact dyadic sums on rational plane witnesses: reindex by the displayed squared variables, truncate their box, and bound the tail by the sum over all omitted integer pairs. Each one-dimensional tail beyond radius \(R\) is at most \(4\cdot2^{-a(R+1)^2}\) for integer square coefficient \(a\ge1\), so the strict joint-minus-product test is certified as an integer inequality. The remaining checks are exact finite reflection and congruence identities. These tests do not replace the arbitrary-dimensional argument.
