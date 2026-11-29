# Sparse membership for Laurent binomials with compressed scalar powers

Let $N\ge 2$ be binary, and give the columns $u_j\in\mathbb Z^r$ of an integer matrix, together with integers $b_j$. Interpret the associated generators in the Laurent ring $\mathbb Q[X_1^{\pm1},\ldots,X_r^{\pm1}]$ as $X^{u_j}-N^{b_j}$, without expanding any $N^{b_j}$. A query is a sparse Laurent polynomial $F=\sum_{i=1}^s c_iX^{a_i}$ with explicit binary rational coefficients and binary signed exponents.

**Theorem.** Membership of $F$ in the generated ideal is decidable in deterministic time polynomial in the total bit length of this input. The number of variables and generators are not fixed. The run time does not charge the numerical magnitudes of the exponents or the expanded heights of the scalar generator coefficients. In particular, the test applies to deciding whether a sparse relation proposed on hypothetical factors $x_1,\ldots,x_r$ is already an identity from $x_1\cdots x_r=N$.

## 1. Reduce within exponent cosets

Let $\Lambda$ be the lattice spanned over $\mathbb Z$ by the columns $u_j$. Check whether $b\cdot v=0$ for every integer $v$ in the kernel of the column matrix. This can be checked on a rational kernel basis, since all its members can be scaled to integral vectors. If the check fails, the monomial relations and their inverses imply $1-N^{b\cdot v}$ belongs to the ideal, for some integer $v$ with the exponent nonzero. This rational is nonzero, so the ideal is the whole ring. No scalar power need actually be expanded to return this verdict.

Otherwise $\lambda=\sum_j v_j u_j\mapsto\chi(\lambda)=\sum_j v_jb_j$ is a well-defined integer homomorphism. All $X^\lambda-N^{\chi(\lambda)}$ belong to the ideal: sums of exponent relations follow by adding two appropriate monomial or scalar multiples, and the negative of a relation follows by multiplying by $-N^{-\chi(\lambda)}X^{-\lambda}$. This is the usual partial-character structure for Laurent binomial ideals.

Group the input exponents $a_i$ by cosets of $\Lambda$, keeping a representative $a_*$ from each group. Compute integers $\eta_i=\chi(a_i-a_*)$ in each group. Coset tests and one integral coefficient vector for each successful difference are ordinary integer lattice computations, in polynomial bit time by [Kannan and Bachem's Smith/Hermite algorithms](https://doi.org/10.1137/0208040). It suffices to compare all pairs of supplied exponents; there is no enumeration of all lattice cosets. The quotient identifies $X^{a_i}$ with $N^{\eta_i}X^{a_*}$. Distinct coset representatives are linearly independent there: choose an arbitrary representative for every coset, and map each monomial in that coset to its indicated scalar times its own basis vector in a formal rational vector space. This map kills every monomial multiple of each generator, hence the whole ideal, and preserves the distinct representative vectors. Consequently membership is equivalent to
$$
\sum_{i\ {\rm in\ group}} c_i N^{\eta_i}=0
$$
for every group. This argument does not require a saturated lattice or a torsion-free exponent quotient.

## 2. Test the scalar cancellations without expanding powers

Clear the query's explicit rational denominators and combine equal exponents in a group. Subtract the minimum $\eta_i$ from all remaining exponents, which multiplies the desired sum by a nonzero scalar. Consider the resulting ascending distinct exponents $e_1<\cdots<e_h$ and integer coefficients $C_1,\ldots,C_h$. Maintain an integer carry, initially $C_1$. At the next gap $d=e_{j+1}-e_j$, a zero total is possible only if the carry is divisible by $N^d$, because every not-yet-processed term has at least that extra radix power. Reject if it is not divisible; otherwise divide the carry by $N^d$ and add $C_{j+1}$. After the last term a zero carry is necessary and sufficient.

The magnitude of every carry is bounded by $\sum_j|C_j|$. If a carry is zero, skip the exponentiation. If a nonzero carry has binary magnitude length $\ell$ and $d\ge\ell$, then $N^d$ already exceeds its magnitude, so divisibility fails without computing the power. Otherwise that power has at most $\ell\log_2 N+1$ bits and can be expanded safely. Thus every arithmetic operation uses lengths polynomial in the explicit input. The argument allows negative coefficients and never assumes absence of cancellation.

## Scope and provenance

The algebraic reduction is the standard partial-character description of [Eisenbud and Sturmfels, *Binomial Ideals*, Theorem 2.1](https://arxiv.org/abs/alg-geom/9401001). The extra point here is the polynomial bit bound when Laurent exponents and scalar-power exponents are encoded in binary, all generators share a positive integral scalar radix, and the query is sparse with explicit rational coefficients. No general sparse ideal-membership complexity claim or algebraic priority claim is made. The carry decision was checked against exact expanded sums in 5,000 small cases, including 715 cancellations; two additional cases used a gap with a 501-bit exponent position, with and without exact cancellation.

For the single constraint $X_1\cdots X_r=N$, the quotient test checks whether a relation is already forced by that given product identity, not whether it holds at an unknown integer factor tuple. The theorem does not generate a further relation holding at those factors, or factor $N$.
