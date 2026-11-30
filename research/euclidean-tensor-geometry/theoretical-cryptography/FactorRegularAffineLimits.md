# Affine quadratic-leaf obstruction on regular cubic phases, with a checked one-bit IQP output

This anatomizes two different limitations of a **specified cubic representation**, discussed in the [regular echo stress](FactorRegularEchoStress.md). A phase can require exponentially many affine leaves if the leaves must become quadratic by restriction alone, yet a concrete decision observable can have an easy deterministic evaluation even when *every* full outcome has exponentially small mass. Neither result is a lower bound for general BQP simulation.

## 1. A weighted obstruction to pure affine conditioning

Let \(f\) have degree at most three, \(\Delta>0\) be its maximum cubic incidence, and \(c_i\) its counts of unique opposing pairs, as in the earlier stress note. If the restriction of \(f\) to an affine space \(x+W\) is quadratic, then the third polarization \(T\) vanishes on \(W\times W\times W\). Conversely this condition characterizes disappearance of the cubic part under restriction. This follows by taking third derivatives in any basis of \(W\); translating the base point does not change those derivatives.

Write \(c=\operatorname{codim}W\). For any \(u\in W\), its derivative polar \(B_u=T(u,\cdot,\cdot)\) vanishes on \(W\times W\), and hence has rank at most \(2c\): in a basis extending \(W\) it has a zero \((n-c)\)-square block, so its rows in \(W\) have rank at most \(c\) and there are only \(c\) other rows. Choose \(n-c\) coordinate positions on which the projection of \(W\) is invertible. There is some \(u\in W\) equal to one on all these positions. The unique-pair rank bound of the stress note yields
\[
        \sum_{i:\,u_i=1}c_i \le 4\Delta^2c .
\]
Therefore, sorting the counts as \(c_{(1)}\le\cdots\le c_{(n)}\), every affine quadratic leaf obeys
\[
                       \sum_{i=1}^{n-c}c_{(i)}\le4\Delta^2c.    \tag{1}
\]
The necessary condition can be checked directly on an explicit cubic without finding any special affine subspace. In particular, for linear 3-regular 3-uniform hypergraphs, \(c_i=3,\Delta=3\), so \(c\ge\lceil n/13\rceil\).

In a complete adaptive affine test tree partitioning the original cube, each quadratic leaf has size at most \(2^{n-\lceil n/13\rceil}\), so at least \(2^{\lceil n/13\rceil}\) leaves are needed in that regular class. No nonzero direction is in the original common cubic radical in this class, because every active bit exposes at least one unique opposing pair. Neither assertion covers branches with early approximate stopping, combining signed leaves, nonlinear substitutions, adding auxiliary variables, or integrating variables before making the restriction. The independent-subspace-to-Gauss branching idea is explicit in [*Verifiable quantum advantage based on polynomials with planted structures*, Theorem 41](https://arxiv.org/html/2609.39918v1#Thmtheorem41); the additional point here is the deterministic quantitative obstruction for these sparse input/residual families.

There is also a direct application of (1) to the exactly pinned regular-echo residual with 69 variables from [the nine-wire stress circuit](FactorRegularEchoStress.md). Its 24 cubic terms have unique opposing pairs, maximum incidence two, and every variable has at least one such pair. Thus its **arbitrary affine** quadratic restrictions have codimension at least five, not just those from the tested greedy four coordinate pivots. This is not at odds with [exact signed width-based contraction](FactorCubicConditionalInterfaces.md), a different operation on the same circuit.

## 2. Diffuse full outcomes are not automatically difficult one-bit decisions

For the IQP experiment \(H^{\otimes n}D_fH^{\otimes n}\) let \(C(a)\) be its output parity correlation at mask \(a\). The exact identity
\[
            C(a)=\mathbb E_x(-1)^{f(x+a)+f(x)}
\]
gives an individual binary quadratic Gauss value. The rank bound for linear 3-regular hypergraphs implies \(|C(a)|\le2^{-|a|/12}\), also when an arbitrary quadratic is added. Inverting binary Fourier series gives for every full output \(y\)
\[
              \Pr[Y=y]\le
                 \left(\frac{1+2^{-1/12}}2\right)^n .
\]
This is exponential smallness, not verification hardness or sampling hardness.

Now use *no* lower phase terms, and pick a set \(S\) of vertices at pairwise distance at least three in the graph joining vertices that share a hyperedge. The degree of this graph is six and a greedy choice obtains \(|S|\ge n/37\), by removing each chosen vertex's distance-two ball. For any parity supported on \(S\), each hyperedge contributes to the derivative only when it contains one shifted vertex, and then contributes the product of the other two bits. The three opposing pairs around a shifted vertex are disjoint by linearity, and those for different shifted vertices are disjoint by the distance condition. Each independent quadratic product has Gaussian expectation \(1/2\). Therefore the mixed parity correlations on \(S\) are exactly \((1/8)^{|a|}\). By Fourier uniqueness the corresponding output bits are **independent**, with \(\Pr[Y_i=0]=9/16\).

Append a reversible classical computation of whether the zero fraction in \(S\) is at least \(17/32\), into one output bit. The acceptance probability is the exact binomial tail for \(|S|\) independent bits with zero probability \(9/16\); for uniformly random bits it is the same polynomial-time binomial calculation with \(1/2\). Their difference tends to one as \(|S|\to\infty\) by the elementary exponential concentration bound for independent Bernoulli variables. This is a physically compiled decision observable that stays easy to evaluate despite the diffuse full outcome distribution. It does not simulate the full IQP output, and says nothing about arbitrary interleaving echoes with other decisions.

## 3. Exact small compiled check

`python3 verify_factor_regular_affine_limits.py` uses the listed 16-vertex fixture and all 65,536 derivative shifts. It verifies the binary Hessian gradient/wt rank inequalities, compares the quadratic Gauss magnitudes and zeros against exact full Fourier correlations, then chooses \(S=\{0,4\}\) and compiles the final threshold into a genuine extra output wire by two negative controls of a Toffoli. The exact acceptance is \(81/256\); independently evolved 17-wire amplitudes give the actual \(Z\) flag bias \(47/128\). The same script reconstructs the 69-variable deep residual and checks the five-codimension obstruction by the weighted rule. Strong claims above apply only to the stated branch representation or the stated IQP statistics, not to ordinary \(P\) vs \(BQP\).
