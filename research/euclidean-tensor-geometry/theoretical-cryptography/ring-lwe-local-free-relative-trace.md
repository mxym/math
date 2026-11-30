# Modular relative bases remove a global freeness assumption from the trace interface

Peikert–Pepin's [Theorem 6.1 and Corollary 6.2](https://web.eecs.umich.edu/~cpeikert/pubs/structured-lwe.pdf) write the upper order as a **free module with a known integral basis** over the base order before applying relative trace. The scalar trace interface only needs a basis of a finite module. Local freeness at the support of the given modulus is necessary and sufficient for the corresponding free, linear coordinate chart. It is automatic over a maximal base order, even when the upper maximal order has no relative integral basis. There is a deterministic polynomial-bit construction from the two supplied absolute bases and the ideal modulus, without a class-group computation, a relative integral basis, or a factorization supplied. It keeps the original trace noise and sample count. A separate finite-grid condition is needed if the base order is nonmaximal; we identify it exactly.

This is an algebraic preparation and an equality of known forward experiments. In particular it does not supply the target Module-LWE decision/search oracle of the source theorem, the MP-LWE oracle of a different reduction, or the quantum step of a worst-case hardness reduction.

## 1. Supplied objects and the finite freeness test

Let $F\subseteq E$ be number fields, $r=[E:F]$, and let $R$ and $T$ be orders in $F$ and $E$ with $R\subseteq T$. Supply absolute integral-coordinate bases (that is, $\mathbb Z$-bases of these orders), their multiplication tables or equivalent field arithmetic, the inclusion, and a $\mathbb Z$-basis for a proper nonzero integral $R$-ideal $Q$. One may instead supply a positive integer $q\ge2$ and set $Q=qR$. Put
\[
 A=R/Q,\qquad B=T/QT,\qquad
 D=R^\vee,\quad D'=T^\vee,\qquad
 D_A=D/QD,\quad D'_B=D'/QD'.
\]
The duals here are absolute trace duals, so $D$ and $D'$ are the codifferent modules of their **supplied** orders, with no Gorenstein premise. Since $D'$ is a $T$-module, $(QT)D'=QD'$.

The following two conditions are equivalent:

1. $B\simeq A^r$ as an $A$-module.
2. $T_{\mathfrak m}\simeq R_{\mathfrak m}^r$ for each maximal ideal $\mathfrak m$ of $R$ containing $Q$.

For (2)$\Rightarrow$(1), each Artinian local factor of $A$ sees this same free rank; a basis on each independent factor gives a basis over the product. Conversely, (1) gives dimension $r$ modulo each $\mathfrak m$ over $Q$. Nakayama then gives a surjection $R_{\mathfrak m}^r\to T_{\mathfrak m}$; over $F$ it is an isomorphism, so its kernel is torsion and is a submodule of a torsion-free module, hence zero. This also proves the exact scope of the freeness test without needing to compute the local factors. If $R=\mathcal O_F$, each such localization is a discrete valuation ring and the finite torsion-free $R_{\mathfrak m}$-module $T_{\mathfrak m}$ is free. This includes $T=\mathcal O_E$ and every $Q$, regardless of ramification or the Steinitz class. For a nonmaximal $R$, the same implication holds at least for moduli supported away from its conductor, but the two-condition equivalence applies at every modulus.

Here is a constructive test and extraction, including the nonmaximal case.

* Write $f_i$ for a $\mathbb Z$-basis of $R$ and $v_j$ for one of $T$. Take one formal $R$-generator $v_j$ per upper basis vector, with relations $f_i v_j-\sum_k m_{kij}v_k$, where $m_{kij}$ is the integer multiplication table for this action. These relations present $T$: they reduce any formal expression to a $\mathbb Z$-linear combination of the $v_j$, whose images are independent. Reducing the presentation modulo $Q$ presents $B$. Additive quotient operations for $A$ and $B$ and solving integer linear congruences in the supplied coordinates are polynomial-bit Smith/Hermite computations.
* Work over a nonzero idempotent component $eA$, initially $e=1$. For any tested entry $x\in eA$, let $h=\lceil\log_2 |A|\rceil+1$. The descending chain of principal ideals $(x^j)$ has stabilized by $h$, because each strict step decreases its finite cardinality by at least a factor of two, and equality persists under multiplication by $x$. Thus $x^h=c x^{2h}$ for some $c\in eA$. This one multiplication equation in the unknown $c$ is **additively** linear; solve it using the presentation of $eA$ (or solve in $A$ and multiply $c$ by $e$). With $f=cx^h$, we have $f^2=f$ and $f x^h=x^h$. The entry $x$ is a unit on $fA$ since $fx^h$ has inverse $fc$ there, and $(e-f)x$ is nilpotent on $(e-f)A$. No decomposition of $A$ into maximal-local factors is taken.
* If $f=e$, use $x$ as a unit pivot in the rectangular relation matrix and peel off an identity row and column. Row operations are tracked on the generators. If $0\ne f\ne e$, split the current state into $fA$ and $(e-f)A$, by entrywise projection; if $f=0$, the entry may not be used as a pivot. Once all remaining entries are nilpotent, their images in every residue field of that component vanish. Thus if $s$ rows remain, the quotient has dimension $s$ in each such residue fiber. For free rank $r$, necessarily $s=r$. With that row count, the remaining $s\times u$ relation matrix must be zero: a nonzero image makes the additive cardinality strictly smaller than $|eA|^r$. Conversely a zero matrix with $r$ rows gives the desired free basis. This tests the rank even for nonzero nilpotent relations and does not treat them as zero.
* Recombine matching positions of the $r$ basis columns on the disjoint nonzero components by summation. Use the tracked row operations to express them in the original generators, and choose arbitrary lifts $u_1,\ldots,u_r\in T$. The inverse coordinate map on $B$ is exact; equivalently, for the resulting basis its linear congruence system has a unique solution in $A^r$.

There can be at most $\log_2|A|$ nonzero disjoint components at once; at each split the number of prospective nonzero leaves increases by one. On each root-to-leaf path there are at most as many unit pivots as initial rows. Component arithmetic, unit inversion on a component (again a multiplication equation), and row operations are on bounded representatives of the original quotient. Thus the above constitutes deterministic polynomial bit complexity in the explicit input, including binary modulus length. The idempotents can, of course, expose some already public decomposition; the statement is that no factorization is **required** or performed to completion as a subroutine. This argument is an adaptation of usual dynamic evaluation to finite rings with nilpotents and uses ordinary integer linear algorithms; neither technique itself is new.

## 2. Trace duality and the exact forward law

Write $\tau=\operatorname{Tr}_{E/F}$. The $R$-bilinear pairing is $\langle a,z\rangle=\tau(az)$ from $T\times D'$ into $D$. In fact
\[
 D'\longrightarrow \operatorname{Hom}_R(T,D),\qquad
 z\longmapsto(a\longmapsto \tau(az))
\tag{1}
\]
is an isomorphism. A homomorphism extends to an $F$-linear functional on $E$ and hence has this form with a unique $z\in E$. Its values are in $D$ exactly when $\operatorname{Tr}_{E/\mathbb Q}(f a z)\in\mathbb Z$ for every $f\in R,a\in T$, equivalently $z\in D'$ because $T$ is an $R$-module and $1\in R$. The isomorphism with the modular dual,
\[
 D'_B \ \xrightarrow{\ \sim\ }\ \operatorname{Hom}_A(B,D_A),
\tag{2}
\]
follows by base change in (1) **where $T$ is free locally**, namely at all $\mathfrak m$ over $Q$. To see global validity, localize the natural map at all maximal ideals of $A$; in each case this is base change for a finite free source, with no flatness hypothesis on $D$. A map of finite modules that is an isomorphism at every such localization is an isomorphism.

Consequently for the chosen basis of $B$, evaluation gives the exact chart
\[
 \begin{split}
 \bar a=\sum_i a_i\bar u_i,\qquad
 \overline{z}\longmapsto(\overline{\tau(u_i z)})_{i=1}^r
       &\in(D_A)^r,\\
 \overline{\tau(az)}&=\sum_i a_i\,\overline{\tau(u_i z)}.
 \end{split}
\tag{3}
\]
Both coordinate maps are bijective, including when $D_A$ itself is not free over $A$. Here (3) concerns supplied finite labels or the formal parametrization of a known model; no label is inferred. Versus the source theorem, the necessity asserted in Section 1 is specifically for the free $A$-linear input chart, not a no-go result for other possible reductions.

The real-linear relative trace sends $QD'$ into $QD$ and is onto on the real spaces. The induced map
\[
 E_{\mathbb R}/QD'\longrightarrow F_{\mathbb R}/QD
\tag{4}
\]
is a continuous surjective homomorphism of compact tori, so it preserves normalized Haar. A stipulated noise law $\nu'$ on $E_\mathbb R$ is pushed to $\tau_*\nu'$; equality (3) gives the translated law (4) for each stipulated label and coefficient. A uniform coefficient stays uniform under the bijection on $B$, and in rank $k'$ the same identities are applied to each of the $k'$ blocks. Thus this is the very same rank-$k'r$ identity-bilinear forward model and relative-trace error law as in Peikert–Pepin §6, without a global relative basis. On batches the maps are coordinatewise deterministic. If a width is given once as a latent draw, conditional independence is preserved but extra unconditional independence is not claimed.

Under the canonical real norm that counts both members of a complex pair, the adjoint of $\tau$ is the inclusion $F_{\mathbb R}\subset E_{\mathbb R}$: summing over extensions of each embedding gives the inner product identity. Hence $\tau\tau^*=r I$. In the convention with continuous Gaussian density proportional to $\exp(-\pi\|e\|^2/s^2)$, spherical input width $s$ becomes width $\sqrt r\,s$; more generally the shape matrix is $\tau\Sigma'\tau^*$. This needs no conditioning estimate for the matrix that supplies the modular coordinates. The arithmetic relative trace, absolute trace dual bases, and the two finite coordinate maps use rational matrices of polynomial bit size (trace matrices use the supplied multiplication tables). Rational torus representatives can be mapped exactly, or to any requested absolute output-coordinate precision in polynomial bit complexity. This last observation by itself is **not** a total variation claim between continuous and quantized distributions.

## 3. When the finite Haar reference also transfers

For a positive integer mesh denominator $b$ consider the same exact trace (4) on $(b^{-1}D')/(QD')$ with target grid $(b^{-1}D)/(QD)$. Its image, expressed in the isomorphic integral-label grid $D/(bQD)$, is $(H+bQD)/(bQD)$, where $H=\tau(D')\subseteq D$. Under the local freeness condition of Section 1, put $C=D/H$. Then
\[
                  |C|=[T\cap F:R],
 \qquad
   \text{trace onto the target mesh}
       \ \Longleftrightarrow\ \gcd(b,|C|)=1.
\tag{5}
\]
Indeed, the inclusion $R\subseteq T$ on additive lattices has saturation $T\cap F$. Its $\mathbb Z$-dual restriction is precisely $\tau:D'\to D$, so a Smith diagonal of the inclusion gives the equality of sizes and finiteness. For every $\mathfrak m$ over $Q$, $1$ is unimodular in the free module $T_{\mathfrak m}$: its image in the nonzero unital algebra $T_{\mathfrak m}/\mathfrak m T_{\mathfrak m}$ cannot vanish. By (1), evaluation at $1$ is therefore onto $D_{\mathfrak m}$, so $C_{\mathfrak m}=0$. Thus $C/QC=0$ and $bQC=bC$. The mesh map is onto precisely when $bC=C$, proving (5). Since it is a group homomorphism, its uniform finite reference pushes to uniform on the target grid exactly in that case. In particular a maximal base order has $C=0$ (the trivial group, of order $1$), so all positive integer mesh denominators are allowed. If $R$ is nonmaximal, a dyadic mesh can fail even at an odd $Q$ where the algebraic chart is valid. This is a statement about exact finite grids and the **pushforward** noise, not about commutation with an independent rounding convention.

## 4. Explicit nonvacuity and scope

Take $F=\mathbb Q(x)$ with $x^2=-5$, $E=F(u)$ with $u^2=2$, and $R=\mathbb Z[x]$. The ideal $\mathfrak p=(2,1+x)$ has $\mathfrak p^2=2R$ and norm $2$; it is nonprincipal because $a^2+5b^2=2$ has no integer solution. The lattice $R\oplus\mathfrak p^{-1}u$ is an order: $2(\mathfrak p^{-1})^2=R$, so it is closed under multiplication. It has absolute basis $1,x,u,(1+x)u/2$ and discriminant $6400$. This is the full ring of integers: the classical biquadratic formula ([Williams, Theorem 3](https://doi.org/10.4153/CMB-1970-094-8)) gives discriminant $(-20)\cdot8\cdot(-40)=6400$. The checker also certifies the index independently, by testing the characteristic polynomials of all possible nonzero saturation cosets at $2$ and $5$, the only primes dividing this candidate discriminant. The determinant module of this maximal upper order over $R$ is $\mathfrak p^{-1}$, hence it is not free; nevertheless the finite chart applies, even when $Q$ is supported at $2$. This is a genuine maximal-order input not covered by the known-relative-integral-basis hypothesis.

For a nonmaximal example, use $R=\mathbb Z[2i]\subset T=\mathbb Z[i]$ in the same field, with $r=1$. For $Q=2R$, the nonzero element $2i\bmod 2R$ kills $T/2T$, so a free rank-one chart does not exist despite the two quotient sets having the same size. For $Q=3R$, the chart exists, but $[T:R]=2$, so even mesh denominators fail (5). These are algebraic examples, not scheme parameters.

**Sources and overlap.** Peikert–Pepin, [Algebraically Structured LWE, Revisited, §§4.3, 6](https://web.eecs.umich.edu/~cpeikert/pubs/structured-lwe.pdf), is the source of the relative trace, identity contraction and Gaussian widening, not of a new error law here. The contribution above is the sharp local premise, its factorization-free implementation from absolute data, and the extra exact mesh test. Contrast the repository's earlier relative codifferent path bases, which use an integral basis to map in the opposite direction, and rank-one ideal clearing, which concerns an invertible fractional ideal and keeps the original response torus. Kannan–Bachem [polynomial integer normal forms](https://doi.org/10.1137/0208040) provide the integer primitives. Kreuzer–Walsh [finite $\mathbb Z$-algebra algorithms](https://arxiv.org/abs/2308.02610) and the [dynamic evaluation literature](https://doi.org/10.5802/ahl.97) are related algebraic background; we only split on encountered entries, not by computing all associated primes. No first-in-literature priority is claimed. The accompanying standard-library check is exact on the small algebraic fixtures, not an implementation of an LWE oracle or a proof by enumeration of the general theorem.
