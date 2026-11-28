# The cone of uniform-submodule convolution factors

Some fully given forward laws can be built as sums of independent terms, each either zero or uniform on a specified subgroup. The natural coordinates of such a law are not its point probabilities. The convolution logarithm gives an additive, nonnegative subgroup-incidence vector. In those coordinates we classify the irreducible rays for submodules over **every finite ring**, including noncommutative rings, and give an exact deterministic polynomial-time comparison of two supplied factorizations even when the ambient additive group is exponentially large.

There are no observed samples, hidden parameters, targets, or scheme-specific claims.

## 1. The additive coordinates

Let \(G\) be a finite abelian group written additively, and let \(U_H\) be the uniform probability on a subgroup \(H\). A factor is
\[
         F_{H,\rho}=\rho\delta_0+(1-\rho)U_H,\qquad 0\le\rho\le1 .
\]
A law presented by a list is a supplied translate of the convolution of its factors. The groups may for example be \(R\)-submodules of an already given finite left module, but no multiplication structure is needed for the equality algorithm below.

First take \(0<\rho\le1\). At every character \(\chi\), the Fourier transform of \(F_{H,\rho}\) is \(1\) if \(\chi|_H=1\), otherwise \(\rho\), so it is strictly positive. The unique real logarithm at all characters is the Fourier transform of the signed measure
\[
               (-\log\rho)(U_H-\delta_0).
\]
It has total mass zero. For a product of such factors, its logarithm adds, and on \(G\setminus\{0\}\) the resulting function is
\[
 v(x)=\sum_i \frac{-\log \rho_i}{|H_i|}\, h_{H_i}(x),
 \qquad h_H(x)=1_{\{x\in H\}},\quad x\ne0.                         \tag{1}
\]
It is nonnegative. Its value at zero before restriction is reconstructed as \(-\sum_{x\ne0}v(x)\), so the function in (1) determines the full unshifted law exactly, by Fourier inversion and exponentiation. Conversely every nonnegative linear combination of the \(h_H\)'s is realized by such factors with real retain probabilities \(e^{-|H|c_H}\). This is the familiar compound-Poisson logarithm for an idempotent subgroup measure; our questions concern the cone and the complexity of comparing sparse descriptions in its coordinates.

If the translate is \(b\) and transforms are strictly positive before translating, \(b\) is uniquely determined by the law: equality of two transformed laws makes each phase \(\chi(b-b')\) positive real, hence one, and the characters separate points.

## 2. Extreme rays over a general finite ring

Let \(M\) be any finite unital left module over a finite associative ring \(R\) with \(1\). Form the pointed cone
\[
            \mathcal K_R(M)=\operatorname{cone}\{h_H:0\ne H\le_R M\}.
\]
Let \(J=\operatorname{Jac}(R)\). For a finite ring, \(J\) is nilpotent and the semisimple quotient \(R/J\) is a product of matrix algebras over finite fields. The size of the matrices matters.

**Extreme-ray theorem.** The only nonzero submodules \(H\) whose \(h_H\) is not extreme are precisely those for which \(JH=0\) and the representation on \(H\) factors through a **single field component** of \(R/J\) with \(\dim_{\mathbb F_q}H\ge2\). In that case \(h_H\) is the sum of the indicators of its one-dimensional submodules on \(M\setminus\{0\}\). Every other \(h_H\) spans a distinct extreme ray.

In particular, for additive subgroups of a finite abelian group the sole exception is an elementary abelian \(p\)-subgroup of rank at least two. This concerns even **fractional** decomposition into proper subgroups, not only disjoint partitions.

**Proof.** By nonnegativity a decomposition of \(h_H\) can use only submodules of \(H\). A nontrivial one would give, after removing any \(h_H\) term and rescaling, a fractional positive cover
\[
                h_H=\sum_{0\ne K<H} w_K h_K,\qquad w_K\ge0.
\]
Every \(K\) with \(w_K>0\) is forced to satisfy the following root-saturation property:
\[
        x\in H,\ a\in R,\quad ax\in K\setminus\{0\}
                \quad\Longrightarrow\quad x\in K.               \tag{2}
\]
Indeed for \(x,ax\ne0\), all summands at \(x\) are bounded by the corresponding ones at \(ax\), because \(K\) is stable under \(R\). Both sums are exactly one. Thus each positive summand is equal at the two points. This is the extra constraint that allows one to classify fractional covers.

- If \(JH\ne0\), take \(a\in J\) that acts nontrivially, and let \(b\) be its largest nonzero acting power. Then \(b^2H=0\). Fix \(y=bx_0\ne0\). If a saturated \(K\) contains \(y\), (2) puts \(x_0\) and \(x_0+u\) into \(K\) for every \(u\in\ker(b:H\to H)\). Here kernels and images are taken for the underlying additive map, which suffices even if \(b\) is noncentral. Thus \(K\) contains \(\ker b\) and therefore \(\operatorname{im}b\). Every \(x\) with \(bx\ne0\) now belongs to \(K\) by (2); the others are already in \(\ker b\). Hence no proper saturated \(K\) covers \(y\).
- Suppose \(JH=0\) and \(H\) has at least two nonzero semisimple components. A nonzero saturated \(K\) contains a nonzero element \(x\) in one component, by applying a central idempotent. For an arbitrary \(y\) in a different component, the first idempotent sends \(x+y\) to \(x\), so (2) puts \(y\) into \(K\). Using a nonzero such \(y\) returns the same conclusion for every element in the original component. All other components are handled identically. Thus \(K=H\).
- Suppose \(H\) is supported on just one component \(M_k(\mathbb F_q)\) with \(k\ge2\). Model the \(d\) copies of its simple module as \(k\times d\) matrices under left multiplication. Its submodules correspond to the allowed row spaces \(U\le\mathbb F_q^d\): matrix units move any one row to any row, and hence generate all matrices with rows in their common span. If a nonzero saturated \(K\) contains the matrix with nonzero row \(u\) in position one, put \(u\) and any desired \(v\in\mathbb F_q^d\) in rows one and two of \(X\). Multiplying \(X\) by \(E_{11}\) gives the specified element of \(K\setminus\{0\}\). Saturation implies \(X\in K\), hence \(v\) is allowed. Thus \(K=H\).
- The remaining case is a field component \(k=1\), with \(H\) a vector space. In dimension one there are no proper nonzero submodules. In higher dimension the nonzero vectors partition into lines. Their indicators give the claimed positive decomposition.

All extreme rays of the finitely generated cone occur among the \(h_H\)'s. They are distinct because distinct nonzero submodules have distinct supports and the indicators are not positive multiples of one another. This proves the classification. In the abelian case take \(R=\mathbb Z/\operatorname{exp}(G)\) acting by integer multiplication; a semisimple field component then acts through \(\mathbb F_p\).

## 3. Span, identifiability, and a sign formula for chain rings

Let \(\mathcal C_R(M)\) denote the nonzero cyclic submodules. Every function in the span of the \(h_H\)'s is constant on the equivalence classes of nonzero \(x\) with the same generated submodule \(Rx\). The indicators \(h_C\) for nonzero cyclic \(C\) form a basis of this space: their coordinate matrix on the cyclic classes is the upper-triangular incidence matrix \(1_{\{D\le C\}}\), with ones on the diagonal under a linear extension of inclusion. Thus
\[
             \dim\operatorname{span}\mathcal K_R(M)=|\mathcal C_R(M)|.
\]
Each cyclic submodule is extreme: a chosen generator is in no proper submodule. Together with Section 2, this gives an exact criterion for simpliciality: every **noncyclic** nonzero submodule must be a vector space over a single field component with the other components and radical acting trivially. In the simplicial case the irreducible factor strengths in (1) are unique; in the nonsimplicial case the cone has more extreme rays than its dimension. A linear dependence among the extreme generators has signs of both kinds by nonnegativity, so some laws admit different positive descriptions even using only extreme factors. This notion of identifiability does not count replacements by the nonextreme field-subspace factors.

For a product of finite commutative chain rings there is a simpler whole-module criterion (for \(M\ne0\)): the cone is simplicial precisely if \(M\) is cyclic, **or** \(M\) is supported on just one component and killed by its maximal ideal. If \(M\) is cyclic then each of its submodules is cyclic, by the ideal lattice of a product of chain rings or of its quotients. The second case is a single vector space. If neither holds, \(M\) itself is a noncyclic extreme submodule by the theorem, so the cone is not simplicial. Over a general finite ring a cyclic module can have noncyclic extreme submodules; one example is the ideal \((X,Y)\) in the cyclic module \(R=\mathbb F_2[X,Y]/(X,Y)^3\), which is neither cyclic nor killed by the radical.

Here is an explicit formula for the unique cyclic expansion, even when some of its coefficients are negative. Over a finite commutative chain ring with uniformizer \(\pi\) and residue size \(q\), let \(H\ne0\), and let \(C\le H\) be nonzero cyclic. Write \(b_C(H)\) for the coefficient of \(h_C\) in the formal expansion of \(h_H\) using all nonzero cyclic submodules. Then
\[
 b_C(H)=
 \begin{cases}
       1,&C\not\subseteq\pi H,\\
       1-|H[\pi]|/q,&C\subseteq\pi H .
 \end{cases}                                                       \tag{3}
\]
Coefficients outside \(H\) are zero. To see this, invert the upper incidence relation on cyclic submodules. The interval \([C,D]\) is a chain whenever \(D\) is cyclic, so its Möbius value is \(1\) for \(D=C\), \(-1\) for an immediate cyclic supermodule, and \(0\) otherwise. An immediate supermodule satisfies \(\pi D=C\); count it by lifting a fixed generator \(c\) of \(C\) under multiplication by \(\pi\). If lifts exist there are \(|H[\pi]|\), each generates its cyclic supermodule, and any such supermodule accounts for \(q\) lifts. If \(\pi=0\), the second case for nonzero \(C\) is empty, as it should be.

For a product of chain rings, include \(C=0\) in each local incidence computation, where \(b_0(H)=1-(|H[\pi]|-1)/(q-1)\) for nonzero \(H\) and \(b_0(0)=1\). This uses the count of one-dimensional subspaces of \(H[\pi]\). The product interval has Möbius value the product of the local ones. Consequently the cyclic coefficient for any nonzero tuple \(C\) is the product of the local coefficients, with zero if any \(C_j\) lies outside \(H_j\). Restricting to nonzero group elements drops only the coefficient of the all-zero subgroup. The formula makes clear why replacing these factors indiscriminately by cyclic ones can require negative strengths.

## 4. Exact equality without enumerating the ambient group

**Equality theorem.** Present \(G\) by additive invariant-factor coordinates \(\prod_{i=1}^{d}\mathbb Z/n_i\), with \(n_i\) binary encoded. Each subgroup in two factor lists is given by generators in these coordinates, the retain probabilities \(\rho\in[0,1]\) are rational in binary, and shifts are given. The equality of the two complete forward laws is decidable in deterministic time polynomial in the input bit length, with no factoring of the moduli or of the retain probabilities and no enumeration of the group, its characters, or its subgroups.

For each list let \(J_0\) be the sum of all subgroups whose factor has \(\rho=0\). Their uniform measures convolve to \(U_{J_0}\), so the Fourier support of the law is **exactly** \(J_0^\perp\): all other factors have strictly positive transforms. Equality first requires the same \(J_0\), an additive subgroup equality test. In that case both laws are uniform on each coset conditional on the quotient value. In \(G/J_0\), retain only the positive-\(\rho\) factors, replacing each \(H\) by \((H+J_0)/J_0\). Check shift equality modulo \(J_0\) and reduce to comparing the two unshifted laws in that quotient. The phase argument of Section 1 proves necessity of that shift check.

Let \(H_i\) now denote the combined list in the quotient \(G'\). Difference of the two functions (1) has the form \(v=\sum_i s_i h_{H_i}\), where
\(s_i=\epsilon_i(-\log\rho_i)/|H_i|\) and \(\epsilon_i=1\) or \(-1\) according to the list. Use the Gram matrix
\[
       B_{ij}=\langle h_{H_i},h_{H_j}\rangle
                         =|H_i\cap H_j|-1.
\]
The equality \(v=0\) is equivalent to \(Bs=0\): one direction is taking inner products, the other uses \(v\) in the span of the tested vectors (or \(s^{\mathsf T}Bs=\|v\|_2^2\)). Thus only quadratically many subgroup sizes and intersections of pairs are needed, even if many listed subgroups are noncyclic or the indicators linearly dependent.

Every \(|H_j|\) divides \(|G'|\), so the \(i\)-th row condition is the rational power identity
\[
       \prod_j \rho_j^{\,\epsilon_j |G'| B_{ij}/|H_j|}=1.          \tag{4}
\]
Changing all signs does not affect validity. These exponents are integers of polynomial bit length, but one must **not** explicitly expand their powers. Compute a gcd-free base for the positive numerators and denominators once. For completeness, maintain each input as a product of powers of distinct current bases \(>1\); if two bases \(u,v\) have gcd \(d>1\), replace them by \(d,u/d,v/d\), discard \(1\) and merge equal bases, updating their exponent columns. The product of the distinct bases decreases by at least a factor \(d\), so there are at most the initial sum of binary sizes many refinements. Bases and representation exponents have polynomial bit length, and the final bases are pairwise coprime. Equation (4) can then be checked by testing whether each accumulated signed exponent is zero: coprimality separates them by unique integer factorization, without computing any prime factor. [Bernstein](https://cr.yp.to/lineartime/dcba-20040404.pdf) gives faster general refinement, but this elementary version suffices for the bit bound.

All subgroup orders and tests are available using integer Hermite or Smith normal form. In the original coordinate presentation the inverse image of a subgroup in \(\mathbb Z^d\) is the full-rank lattice generated by the modulus diagonal and lifts of its generators. Its index, obtained by polynomial-time integer normal form, gives the subgroup size in \(G\). Pair intersections are computed from \(|H||K|/|H+K|\). Quotient operations can even be bypassed: replace \(H_i\) by \(H_i+J_0\) in \(G\), compute orders and intersections there, and divide by \(|J_0|\). Membership of a shift in \(J_0\), and equality of two versions of \(J_0\), are likewise determined by the size of adjoining the relevant generators. These are standard [Kannan–Bachem](https://doi.org/10.1137/0208040) operations on integer matrices of polynomial size. This proves the deterministic polynomial-time statement.

For a fixed already supplied list of distinct nonzero subgroup factors after removing pure uniform factors, the same Gram matrix also decides whether **all** strictly positive strengths in (1) are uniquely identified within that list: it is equivalent to nonsingularity. If it is singular, a nonzero rational kernel vector gives perturbations of any positive strength vector preserving the law. Distinct rational retain parameters with the same law can also be constructed: use a nonzero integer kernel vector and two different positive integer strength lists differing by it, multiplied by a common \(\log 2\). Then the corresponding retain probabilities are powers of \(2^{-1}\) by the factor \(|H|\) in (1). This last claim is an existence statement and does not say those rational probabilities always have short binary encodings.

## Sources and replay

- [Rudin, Idempotent measures on Abelian groups](https://msp.org/pjm/1959/9-1/pjm-v9-n1-p19-s.pdf) gives the standard Fourier/idempotent setting, not a positive fractional cone classification. The compound-Poisson transform in Section 1 is standard.
- [Huczynska–Paterson, Theorem 4.19](https://www.sciencedirect.com/science/article/pii/S0012365X18303984) states the classical elementary-abelian classification of disjoint nontrivial subgroup partitions for finite abelian groups. The root-saturation argument addresses fractional covers and works for modules over arbitrary finite rings, where a semisimple matrix block is different from a field block.
- The earlier [CRT forward approximation](crt-ideal-forward-approximation.md) works with ideals over products of chain rings and focuses on approximate point probabilities. This result compares the **whole** law of arbitrary supplied subgroup factors and classifies extreme positive factors, with no implication for approximating an individual point.
- Run **verify-submodule-shock-cone-identity.py** for subgroup, chain, semisimple matrix-block, and exact finite convolution comparisons. The finite examples are independent checks of the algebraic identities, not a proof of the structural classification.
