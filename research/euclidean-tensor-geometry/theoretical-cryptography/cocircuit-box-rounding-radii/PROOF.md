# Exact box-rounding radii from elementary dual supports

## 1. Two radii and the formula

Let K⊂R^m be a rational linear subspace and Λ=K∩Z^m. Let a_i,b_i>0 be fixed lower and upper coordinate widths. For x∈K and r≥0 set

    I(x,r) = ∏_i [x_i−r a_i, x_i+r b_i],
    J(x,r) = ∏_i [ceil(x_i−r a_i), floor(x_i+r b_i)].

An interval with reversed endpoints is empty. The **integer radius** ρ_int is the infimum of r such that every x∈K has a point of Λ in I(x,r). The **rounded-box LP radius** ρ_LP is the infimum of r such that K intersects J(x,r) for every x∈K. Always ρ_LP≤ρ_int because the integer points of I and J coincide. With a_i=b_i=1, ρ_int is the usual sup-norm covering radius of Λ inside K. The same radii apply on any affine translate by an integer anchor, by subtracting the anchor.

A coordinate i is active if some x∈K has x_i≠0. A primitive oriented elementary vector of K^⊥ is a nonzero integer vector y in K^⊥ whose support S is inclusion-minimal among nonzero vectors in K^⊥ and whose nonzero coefficients have gcd 1; include both signs. Such a support has a one-dimensional space of vectors of K^⊥ supported there, and these rational lines give finitely many primitive oriented vectors. Write

    L(y)=Σ_{y_i>0} |y_i| a_i + Σ_{y_i<0} |y_i| b_i.

**Theorem 1 (exact radius).** With maxima of empty sets taken as zero,

    ρ_LP = max{ max_{i active} 1/(a_i+b_i),
                 max_{y primitive oriented elementary in K^⊥}
                     (||y||_1−1)/L(y) }.                       (1)

This radius is always attained as a universal feasible radius. If K is the kernel of a totally unimodular integer matrix, then ρ_int=ρ_LP, and every elementary y in (1) is a signed 0,±1 cocircuit of that matrix. Thus the second numerators are |supp y|−1. For K={0} the value in (1) is zero.

This theorem gives the exact LP relaxation for arbitrary rational K, not an exact integer radius in the nonregular case. For example on the line K=span(1,M), with integer M≥2 and unit widths, ρ_LP=M/(M+1), whereas ρ_int=M/2. In the first formula the two oriented dual generators are ±(M,−1); in the second the integer lattice is the set of integer multiples of (1,M).

## 2. Proof of the sharp universal formula

We recall the elementary dual box test. Whenever J is a nonempty closed bounded box, it meets K if and only if min_{z∈J} y·z≤0 for every oriented elementary y of K^⊥. This is the closed finite-interval case of Rockafellar's elementary-vector existence theorem. For completeness, if J misses K, its orthogonal projection to K^⊥ is a compact convex set not containing zero, so some y∈K^⊥ is strictly positive throughout J. In the orthant of y (with its zero coordinates fixed to zero), the intersection with K^⊥ is a pointed polyhedral cone. Each extreme ray is elementary: a nonzero vector with strictly smaller support would allow small perturbations in both directions preserving the orthant. Decomposing y into those rays is a conformal sum, i.e. its terms never disagree in coordinate sign. For such a sum the box minimum is the sum of the individual box minima, because a common optimizing coordinate endpoint can be chosen. Hence one elementary ray has positive minimum. Rationality and support-minimality permit its primitive integer normalization.

Let R be the right side of (1). If r≥R, each active coordinate interval in I(x,r) has length at least 1, hence its rounded coordinate interval is nonempty. Inactive coordinates have x_i=0 and admit zero. Write the integer endpoints of J as l_i,u_i. For a primitive oriented elementary y, using x∈K and the strict inequalities ceil(t)<t+1 and floor(t)>t−1 gives

    min_{z∈J} y·z
     = Σ_{y_i>0} y_i(l_i−x_i) + Σ_{y_i<0} (-y_i)(x_i−u_i)
     < ||y||_1 − r L(y) ≤ 1.

The left side is an integer, so at most zero. The elementary dual test proves feasibility for every x at r=R.

Conversely, if r<1/(a_i+b_i) at an active coordinate, choose x_i so that the entire interval [x_i−r a_i,x_i+r b_i] lies strictly between consecutive integers. This is possible because its length is less than 1 and projection of K to that coordinate is R. Thus J can be empty. To prove each other lower bound, fix a primitive oriented elementary y with support S and let r_y=(||y||_1−1)/L(y). The case r_y=0 is automatic. Set c_i=|y_i| and let a'_i=a_i for y_i>0 and a'_i=b_i for y_i<0. Choose integers k_i, i∈S, with Σ c_i k_i=1 by primitivity. Then

    t_i = k_i − 1 + r_y a'_i
    satisfies Σ_{i∈S} c_i t_i=0.                              (2)

The projection of K to its S coordinates is exactly the hyperplane y_S·x_S=0. In fact the orthogonal complement of that projection comes from dual vectors supported in S; these are precisely multiples of y. If there were a second independent vector supported there, a linear combination with y would have smaller nonempty support. Thus (2), after signing coordinate i by sgn(y_i), extends to some x∈K. For r<r_y, any z∈J(x,r) must have

    sgn(y_i) z_i ≥ ceil(t_i−r a'_i) ≥ k_i    (i∈S),

because the inside argument is strictly greater than k_i−1. This inequality applies to real points of the rounded box J, not just integer points. So y·z≥Σ c_i k_i=1, contradicting z∈K. This realizes the lower endpoint of every dual support contribution. There is no need to assume r_y a'_i≤1; the signed construction uses unrestricted real coordinates of K, not fractional parts constrained to [0,1].

If K=ker A for a totally unimodular A, the system Az=0, l≤z≤u has an integral vertex whenever nonempty: the stacked equality and coordinate-bound constraint matrix is totally unimodular, and the right hand side integral. Thus ρ_int=ρ_LP. For the coefficient assertion, first retain independent rows of A, with rank s. A support-minimal row-line y with support S annihilates exactly a rank-(s−1) column space on S^c, as argued by its one-dimensional annihilator. Choose s−1 independent columns there and a column j of S to complete a column basis; its determinant is ±1. Normalize y_j=1. By Cramer's rule the coefficient in basis direction j of any column is ±1 or zero and is precisely y_i. This gives the primitive signed cocircuit. It also proves the statement for every rank, with no cocircuit if the rank is zero.

## 3. Graphic interpretation and two different computational problems

Orient a connected loopless multigraph arbitrarily and take A to be its vertex-edge incidence matrix, which is totally unimodular. Its row space consists of signed edge differences of vertex potentials. The support-minimal nonzero such vectors are exactly the oriented bonds: cuts whose two shores induce connected graphs, including single-edge bridges. One proof is to use a level cut of any nonconstant potential, supported in its nonzero differences, and then minimize the contained cut; conversely a nonzero edge-difference vector supported on a bond must have the potential constant separately on the two connected shores. Such a primitive row vector has magnitude 1 on its support. The active coordinates of the kernel are the nonbridge edges. If the graph has a cycle, a nonbridge edge belongs to a bond of size at least two (for example via a spanning tree containing that edge and its fundamental cut). If the graph is a tree the kernel is zero. With unit widths it follows for every connected loopless graph with at least one edge that

    ρ_int = 1 − 1/B(G),      B(G)=largest bond cardinality.    (3)

For disconnected graphs take the maximum over components; for a loop add the unconstrained coordinate contribution 1/2. The row cocircuit and the graph cycle play different roles: (3) is a largest-bond identity, not a largest ordinary cut identity. For instance a simple even cycle has largest bond two, despite a much larger alternating-shore cut.

Computing the worst radius from a varying graph is hard even in this totally unimodular situation. Duarte, Eto, Hanaka, Y. Kobayashi, Y. Kobayashi, Lokshtanov, Pedrosa, Schouery, and Souza prove NP-completeness of Largest Bond on planar bipartite subcubic graphs (Theorem 3; see UPSTREAM for full names). By (3), B(G)≥k is exactly ρ_int≥1−1/k for integer k≥2 in that class (disconnected cases can be read componentwise). Membership in NP is the bond certificate. More generally for a TU matrix with rational positive widths, a certificate for a positive lower threshold is either an active coordinate or a signed row cocircuit; support minimality is certified by the rank of the restriction explicitly used above.

On the other hand, for a **specified rational x∈K**, the exact smallest r and a nearest integer solution of the box problem are deterministically computable in polynomial bit time on a TU matrix and rational widths. At a proposed r, use LP with the integer rounded endpoints and obtain an integral vertex if feasible. With r_0=max_i{1/a_i,1/b_i} the rounded box contains x, so r_0 is a valid upper bound (skip the zero-dimensional ambient case). All nonnegative thresholds at which an endpoint changes have forms (x_i−k)/a_i or (k−x_i)/b_i with k integral. Their denominators divide q_i times the appropriate width numerator, with x_i=p_i/q_i in lowest terms. The product of all such q_i and width numerators (using q_i once for each width is also fine) is a common denominator D of polynomial bit length. Nested boxes change only at these thresholds, include the boundary when growth first permits an integer endpoint, and the finite interval [0,r_0] contains finitely many thresholds. Exact binary search over the grid j/D between zero and ceil(r_0D)/D therefore finds the optimum. A finite LP after fixing the optimum yields the integer point, for example an integral vertex by successive coordinate minimization. This proof does not enumerate the exponentially many possible threshold values.

## 4. Why bounded row mass is a stronger property

For a rational subspace K define m_row(K) as the minimum, over all finite lists of integer vectors in K real-spanning K, of the maximum over coordinates i of their total absolute mass Σ_j |v_{ji}|. It is zero for K=0. Such a list gives ρ_int≤m_row(K)/2 at unit widths by rounding real list multipliers. The converse has no absolute constant even for totally unimodular kernels.

There is a direct interpretation when K=ker A for TU A: m_row(K) is the minimum element congestion of any **real** basis of signed elementary vectors in K. Their primitive representatives have entries 0,±1, by Cramer's rule on a minimally dependent column set (including a zero column as support one). For any nonzero integer vector in K, choose a conformal elementary vector by the sign-cone argument of §2 and subtract its primitive oriented 0,±1 vector. The subtraction preserves each coordinate sign or sets it to zero, stays in K∩Z^m, and decreases the sum of absolute coordinates. Repeating decomposes the vector into elementary vectors with no cancellation at any coordinate. Replacing each column in any spanning list by this decomposition preserves the row mass, then selecting a real basis can only decrease it. The opposite inequality is immediate by using the real basis itself as the list. No assertion is made that a real circuit basis is always an integral lattice basis.

For a connected cubic graph of girth g, every nonzero integer circulation has support at least g (its nonzero-edge subgraph has no degree-one vertex). Its real cycle rank is |E|−|V|+1 ≥ |E|/3. A spanning list therefore has total absolute mass at least g |E|/3, and m_row(K)≥g/3. Erdős–Sachs provide connected cubic examples with g arbitrarily large and order O(2^g) at the requested girth; the resulting row mass is Ω(log |E|). Yet their integer sup radius is strictly less than 1 by (3). This lower bound is the same support count used for the binary cycle-basis congestion lower bound, here valid for every real-spanning integer frame.

Conversely Knauer's logarithmic basis-number theorem for regular matroids gives m_row(K)=O(log(2+m)) for all TU kernels with m columns. Indeed the column matroid of A is represented over F_2 by reduction of A, since all nonzero minors are ±1. Take a low-congestion binary circuit basis and sign its circuits as real elementary vectors. Those signed columns reduce to the same binary basis, so a full-size minor remains nonzero over Q, and the real dimension agrees with the binary nullity. The logarithmic result is a cited theorem, not a new congestion upper bound here. Combined with the preceding examples, log order is tight for the worst possible row-mass certificate size on regular kernels, despite all their integer sup radii being below 1.
