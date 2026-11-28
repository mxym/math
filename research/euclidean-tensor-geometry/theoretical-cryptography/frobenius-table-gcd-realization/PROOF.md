# Which Frobenius tables are polynomial gcd supports?

## 1. Classification

Fix a finite Galois extension K/Q with G=Gal(K/Q), and a positive integer r. For each sigma in G prescribe a set S(sigma) in Z_{>=0}^r, unchanged on conjugacy classes. A polynomial realization consists of finite nonempty groups of nonzero polynomials f_{ij} in Z[T_1,...,T_m], each group having no common nonconstant factor over Q. Its finite local support at p is

    V_p = { (min_j v_p(f_{ij}(t)))_i : t in Z_p^m,
                                             all entries finite }.

We call such a realization primitive, referring to the absence of a common polynomial factor within each group, not to any scalar normalization of coefficients. There is a realization with V_p=S(Frob_p) outside finitely many rational primes if and only if:

1. For every sigma, S(sigma) is a nonempty finite union of finitely generated additive submonoids of Z_{>=0}^r. In particular zero lies in it; the singleton {0} counts as a monoid.
2. S(sigma) is contained in S(sigma^a) for every sigma and integer a>=1.

The permitted operations in (1) are a finite union of monoids, not an additive closure across the union. Condition (2), with conjugacy invariance, equivalently makes the table inclusion-reversing on conjugacy classes of cyclic subgroups ordered by subgroup inclusion. In particular it does not allow arbitrary Chebotarev conditions for a nonzero exponent without also allowing them at the identity.

Given decompositions in (1) with at most D nonzero generators per monoid, the construction uses at most D+1 parameters. A bound on D is a bound on this construction, not always an exact minimum. There is one sharp general dimension obstruction:

> If at some table entry a fixed ordered selection of k of the output coordinates can attain successively separated positive valuations, then every primitive realization has m>=k+1. Here successively separated means that for every C>0 there is e in that entry with last selected coordinate positive and each earlier selected entry e_j>C sum_{i>j} e_i, where only the selected coordinates are compared.

In particular a full orthant Z_{>=0}^k on k outputs needs exactly k+1 parameters. A stated table need only occur at good primes: no exact prescription at excluded primes is claimed. Every realization of the table also satisfies the same description over unramified extensions: for all sufficiently large p and all f>=1 the support over the integer ring of the degree-f unramified extension of Q_p is S(Frob_p^f).

## 2. Necessity: modes from the intersection strata

For each group let I_i be its ideal over Q, put I=product_i I_i, and log-principalize I on smooth affine m-space over Q (see [W]). Take a proper sequence of blowups isomorphic off V(I) and a strict simple normal crossings divisor supporting the total transform, with smooth Q-irreducible labels E_j. Each I_i becomes invertible as a factor in an invertible product: locally AB=(d) in a domain gives A the fractional inverse d^{-1}B. Write

    I_i O_Y = O_Y(-sum_j N_ij E_j),     N_j=(N_ij)_i != 0,
    E_J^o = (intersection_{j in J} E_j) minus (union_{j notin J} E_j).

Empty J means the open complement, and its coefficient sum is zero. Spread the proper map, ideal identities, open isomorphism, and smooth strict normal crossings data out away from finitely many primes. Enlarge a finite Galois extension L'/Q to separate the geometric components of every smooth intersection and open stratum. Those components are geometrically integral and disjoint within their smooth strata. Their spreading out agrees with the induced Frobenius permutations at every retained prime after another finite exclusion. These uses of spread-out are for finitely many varieties and geometric decompositions.

Over a retained p, or its unramified extension of residue field F_q with q=p^f, a parameter with all entries finite lifts first to the open Y over the local field and then to its integer ring by properness. Its reduction belongs to a unique stratum E_J^o(F_q). Strict normal crossings give separate étale coordinates z_j around each such reduction point, and all other local divisor equations are units. The ideal identities give exactly

    e = sum_{j in J} a_j N_j,  a_j=v(z_j)>=1.

Conversely, any prescribed a_j>=1 can be achieved at that reduction point by setting the corresponding coordinates to p^{a_j}, choosing lifts of the other coordinates, and using formal étaleness. Thus the local support is the union of precisely these sets of positive sums. This is the usual positive-term support of the local normal-crossings norm formula; compare [VZ, Vo]. This proof uses no averaging over local volume.

For sufficiently large p, E_J^o(F_q) is nonempty if and only if the Frobenius power at q fixes a geometric component of E_J^o. The forward direction follows from disjointness. For the converse apply Lang--Weil [LW] to the fixed geometric family for each positive-dimensional component defined over F_q, or note that a fixed geometric point is rational in dimension zero. The threshold can be uniform in f because q>=p and there are only finitely many components of bounded complexity. The empty-J complement is nonempty at these primes, since it is a nonempty open subset of geometrically integral Y.

Crucially the visibility criterion is hereditary under dropping labels. Let a geometric component C of E_J^o be fixed by an element of Gal(L'/Q), and take J' contained in J. The unique geometric component C' of the full smooth intersection for J' containing C is fixed as well. By strict normal crossings, C' is not contained in any divisor not among J': if such a divisor meets that component, its intersection has larger codimension. Therefore C' meets E_{J'}^o in a nonempty open dense part, itself a fixed geometric component of E_{J'}^o. This argument also covers the full ambient space for J' empty. It follows that adding the points with some a_j=0 contributes no new exponents: they come from the visible subset of labels with nonzero coefficients. Hence the good-prime formula can be written exactly as

    V(sigma) = union over J with sigma fixing a component of E_J^o
                           of sum_{j in J} Z_{>=0} N_j.         (1)

It is a union of finitely generated additive monoids, generally not one monoid. Moreover any component fixed by sigma is fixed by sigma^a, giving V(sigma) contained in V(sigma^a).

If the original table was specified in a different Galois extension K, pass to the composite KL'. For every element of its Galois group, Chebotarev supplies good rational primes in that conjugacy class, so the prescribed and the computed tables agree when both are pulled back. The projection to G is surjective. Apply (1) and its power containment to a lift of each sigma to get both necessary conditions on the given table. As the equality now holds on every element of the composite group, evaluating it on Frobenius powers proves the claimed compatibility over all unramified extensions. This argument concerns good primes only; an isolated exceptional local support need not have this form.

## 3. Sufficiency: disjoint root loci with independent valuations

For each conjugacy-class representative sigma, choose a union decomposition of S(sigma) as in (1) of the statement. For each nonzero monoid in that decomposition create one block indexed by ell, labeled by sigma. Let M_ell be its monoid and use nonzero generators v_{\ell,1},...,v_{\ell,k_ell}, with k_ell<=D. Let F_ell(T) be the monic integer minimal polynomial of an integral primitive element of the intermediate field K^{<sigma>}. The roots are the G-set G/<sigma>. Therefore at a good prime F_ell has a simple root modulo p exactly when Frobenius is conjugate to an element of the cyclic subgroup <sigma>. This is the classical fixed-point criterion for a polynomial root, including the case of a linear polynomial when the fixed field is Q (Lagarias, [Lag, Lemma 2.3 and proof of Theorem 1.1]).

Translate the finitely many primitive elements by integers, if needed, so that root sets of different F_ell are disjoint over Qbar. One can choose these translations successively, because only finitely many differences of roots could give equality at each step. Translation preserves the G-set and integrality. Exclude the finitely many ramified or discriminant primes and primes dividing the nonzero pairwise resultants. For every remaining p, the reductions have simple roots and any residue T belongs to the root sets of at most one block. These statements remain true over any finite extension of F_p.

Use parameters T,Y_1,...,Y_D, reusing the Y variables for different blocks. In group i take the natural polynomial generators of the integral ideal

    I_i = product_ell product_{1<=j<=k_ell}
                         (F_ell(T), Y_j)^(v_{\ell,j,i}).        (2)

If all exponents there are zero use the single generator 1. This is a finite explicit list: products of power generators of the two-element ideals. Each group has no common nonconstant factor over Q, since among its generators one can choose the product using only F's and also the product using only Y's. These lie in disjoint variable sets. If every monoid is zero, just use unit groups on one parameter.

The valuation of an ideal evaluated at a point is the minimum of the valuations of its generators. Evaluating (2) gives the sum, with the displayed multiplicities, of min(v_p(F_ell(T)),v_p(Y_j)): valuation of an evaluated ideal product adds, as one can independently choose minimum-valued generators. If T reduces away from all roots, all entries are zero. If it reduces into block ell, all other blocks have zero contribution and the finite output lies in M_ell. Conversely any visible block has a p-adic exact root by the simple-root Hensel lemma. At T equal to that root take each Y_j=p^{a_j}, with any a_j>=0. The exponents are finite and arbitrary in M_ell, with no contribution from other blocks. The zero vector is also always achieved at these primes by using all Y_j units. This proves the exact local support, not just the existence of specialized values with some components divisible by a prime.

At a Frobenius element tau, the visible blocks correspond precisely to labels sigma with tau conjugate into <sigma>. Every such M_ell is contained in S(sigma), hence in S(tau) by power containment and conjugacy invariance. For the reverse inclusion the representative of the class of tau is itself visible, supplying every monoid in its decomposition. Thus the support is exactly S(tau). The same construction works over each unramified extension with Frob_p^f in place of Frob_p. No inverse Galois problem is invoked: K was part of the specification, and the fixed fields used are inside it.

## 4. Dimension obstruction from a flag of coordinate scales

Work with a primitive realization having m parameters and whose exact good-prime support has the separation from the statement in k selected coordinates. Relabel only these coordinates as 1,...,k. In its resolution data each N_j has a projected vector in these k coordinates, possibly zero. For a nonzero projected vector, call its last index the greatest coordinate index where it is positive. Among all the finitely many projected vectors there is a constant C_0 such that, for each index i and each projected vector n whose last index is greater than i,

    n_i <= C_0 sum_{j>i} n_j.

Fix a good prime realizing the relevant table entry (Chebotarev permits it arbitrarily large), and choose e there with e_k>0 and e_i>C_0 sum_{j>i}e_j for each i<k, increasing C_0 if needed to make it positive. Choose an actual stratum producing that e via the positive sums before (1). The term for index k requires a vector with last index k. For each i<k the combined contribution to e_i from all vectors with last index>i is at most C_0 sum_{j>i} e_j, by nonnegativity. Vectors with last index<i contribute zero. Thus at least one of the stratum's actual divisors D_i has last index i. These D_i are distinct. The producing stratum is nonempty already over Qbar by the spread-out of its geometric components, so the selected divisors have a common geometric point in characteristic zero.

Use the geometric components of the D_i through that point. For j=1,...,k let Z_j be the unique geometric irreducible component of the smooth intersection D_1 intersect ... intersect D_j containing the point, and let C_j be the Zariski closure of its image in affine m-space over Qbar. These are nonempty irreducible closed sets, nested as j increases. The image C_1 lies in V(I_1) because D_1 has positive I_1 multiplicity, and dim C_1<=m-2: a common codimension-one zero component of the primitive tuple would be a common polynomial factor. The gcd-one property stays valid after passing to Qbar, since every conjugate of an alleged common irreducible factor would divide all generators and their product would descend to a common nonconstant factor over Q.

For j>=2, C_j lies in V(I_j) since D_j has positive I_j multiplicity. But C_{j-1} is not contained in V(I_j). Indeed the generic point of Z_{j-1} lies on none of the other divisor components, by strict normal crossings and the definition of a full intersection component. The selected D_1,...,D_{j-1} all have I_j multiplicity zero by their last indices, so the transformed I_j is a unit at that generic point. Its image therefore lies off V(I_j). Consequently C_j is a proper closed subset of the irreducible C_{j-1}, and the dimension drops by at least one each time. Thus

    0 <= dim C_k <= m-2-(k-1),

proving m>=k+1. The obstruction only assumes the existence of the separated valuations, not that the coordinate ratios vary on a Euclidean open cone of outputs. One can apply it also after any nonnegative integral map of the output exponents, since such a map is formed by taking additional products of the same primitive ideals.

For a full orthant on k outputs, take e=(R^k,R^{k-1},...,R) with R large to obtain separation, and use the monoid construction in k+1 parameters to attain the lower bound. More explicitly the ideals (T,Y_i) for i=1,...,k suffice. This obstruction is separate from the simpler at-most-m-divisors bound, which alone would give only m>=k for this case.

## 5. Examples and scope

**Two Frobenius-selected cones that do not combine.** Take K=Q(sqrt(2),sqrt(3)). Let M_A be generated by (1,0),(1,1) and M_B by (0,2). Prescribe M_A where Frobenius fixes sqrt(3), M_B where it fixes sqrt(2), the union where both are fixed, and {0} where neither is fixed. This table is realized by

    F_A=T^2-3,  F_B=T^2-2,
    I_1=(F_A,Y_1)(F_A,Y_2),
    I_2=(F_A,Y_2)(F_B,Y_1)^2.

The reduction root sets of F_A and F_B are disjoint. Even at a split prime, (1,0) and (0,2) occur while (1,2) does not. The cone M_A supports arbitrarily separated positive first and second coordinates, so three parameters really are necessary for this particular two-output table.

**A semilinear support that is not realizable.** The set {0} union {(a,b):a>=1 and b>=1} is semilinear and closed under multiplication of each vector by nonnegative integers. But it is not a finite union of finitely generated submonoids: every nonzero generator would have both coordinates positive, so the ratio a/b of every nonzero element would be bounded above by the maximum of the finitely many generator ratios. Thus such a set is impossible at any fixed good table entry. This is stronger than mere semilinearity or dilation-closure of the support.

This is a classification for good primes at a given fixed Galois field and for polynomial tuples primitive in each group. It does not identify the smallest number of parameters for a general table, nor classify the finite excluded primes. If one wants the global attainable positive-integer vectors of such a realization, the separate local-to-global criterion from the polynomial gcd census applies, but the local table alone does not prescribe the excluded primes needed for that global set.
