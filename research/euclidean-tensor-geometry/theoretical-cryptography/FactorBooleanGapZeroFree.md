# Sparse positive Boolean gaps from an incidence zero-free region

The connected 3-uniform completeness result uses maximum occurrence five. At the opposite end, there is a **rigorous obstruction to negative signed gaps** and a deterministic approximation algorithm in a broader low-incidence region. This is not a lower bound for unrestricted BQP; it shows that some attempts to further lower the occurrence bound cannot work for the same signed promise.

Let \(f(x)=\bigoplus_{e\in\mathcal E}\prod_{v\in e}x_v\) be a reduced Boolean ANF with distinct nonempty monomial supports (and no constant). Let \(d_v\ge1\) be the number of monomials containing each used variable, and define
\[
 R_e=\prod_{v\in e}\sin\frac{\pi}{2d_v},
 \qquad
 q=\max_{e\in\mathcal E}\frac{2^{\,1-|e|}}{R_e}.
 \tag{1}
\]
An empty ANF has positive gap \(2^n\) and can be handled separately. If \(q<1\), then the ordinary signed gap \(\sum_x(-1)^{f(x)}\) is **strictly positive**. If \(q\le1\), it is nonnegative. For fixed upper bounds on the monomial sizes and variable occurrences, there is a deterministic relative FPTAS for the gap on the strict side \(q<1\), polynomial in the explicit input length and \(1/\epsilon\). More generally the algorithm works whenever the monomial intersection graph has bounded degree and an explicit uniform slack \(q\le1-\delta\), with bounded-size exact evaluation of the coefficients on small supports.

In particular, if all monomials have degree at least three and bounded degree above, and every variable occurs at most twice, then \(q\le1/\sqrt2\), so every gap is positive and has a deterministic relative FPTAS. This holds whether or not the support hypergraph is linear. There are also strict cases with occurrence three: a cubic whose three variables have occurrences \((3,2,1)\), for example, has ratio \(1/\sqrt2\); \((3,2,2)\) has critical ratio one. The general criterion can be checked from the monomial list alone.

## 1. An incidence partition function for the sign sum

For a complex family \(\boldsymbol z=(z_e:e\in\mathcal E)\) put
\[
       P(\boldsymbol z)
          =\sum_{S\subseteq\mathcal E}
             \left(\prod_{e\in S}z_e\right)
                2^{\,\sum_{e\in S}|e|-|\bigcup_{e\in S}e|}.
       \tag{2}
\]
At \(c_e=-2^{1-|e|}\) this has \(2^nP(\boldsymbol c)={\rm gap}(f)\). Indeed \( (-1)^{f(x)}=\prod_e(1-2\,1[x_v=1\ \forall v\in e])\), and each product of the indicators has uniform expectation \(2^{-|\bigcup_{e\in S}e|}\). The exponent difference in (2) is a sum of local terms: if exactly \(k\) selected monomials contain \(v\), its contribution is \(\max(0,k-1)\).

Initially make an independent complex coordinate for each incidence \((v,e)\). The local polynomial at a variable of occurrence \(r=d_v\) is
\[
       L_r(z_1,\ldots,z_r)
          =\sum_{S\subseteq[r]} 2^{\max(0,|S|-1)}
                              \prod_{j\in S}z_j
          =\frac{1+\prod_{j=1}^r(1+2z_j)}2 .
       \tag{3}
\]
It is symmetric and multiaffine. Its diagonal roots satisfy \((1+2z)^r=-1\), so the nearest has modulus \(\sin(\pi/(2r))\). The Grace–Walsh–Szegő coincidence theorem in the convex circular domain of that open disk shows that \(L_r\) is nonzero whenever all its incident coordinates lie in the disk. Indeed if it vanished there, its diagonal polynomial would vanish at a point of the same disk. Thus the product of (3) over all used variables is nonzero in the incidence polydisk.

## 2. Contracting each monomial's incidence copies

Here is the disk case of the Asano contraction, with an elementary proof. Suppose a polynomial separately affine in two selected variables is \(A+Bz_1+Cz_2+Dz_1z_2\) and is nonzero for \(|z_1|<r_1,\ |z_2|<r_2\), with other variables fixed in allowed disks. Then \(A+Dz\) is nonzero for \(|z|<r_1r_2\). Scale to \(r_1=r_2=1\); the coefficient of \(z_1z_2\) in the scaled polynomial is \(D r_1r_2\) before this normalization. For fixed \(|z_1|<1\), nonvanishing in \(z_2\) gives
\[
       |C+Dz_1|\le|A+Bz_1|.
\]
Integrate the squared inequality over any circle of radius less than one and let that radius increase to one. It gives \(|C|^2+|D|^2\le |A|^2+|B|^2\). Interchanging the variables gives \(|B|^2+|D|^2\le |A|^2+|C|^2\). Therefore \(|D|\le|A|\), while \(A\ne0\) by evaluating at zero. This proves the claim. It applies pointwise for all values of the other variables in their open disks, so preserves a polydisk zero-free statement.

For each original monomial \(e\), repeatedly contract all of its incidence copies into a single coordinate \(z_e\). This keeps only the terms in which **all** copies were absent or all were present, exactly the desired consistency. Inductively the resulting disk for coordinate \(e\) has radius \(R_e\) from (1). The retained weight from the product (3) is \(2^{\sum_v\max(0,k_v-1)}\); since \(\sum_v k_v=\sum_{e\in S}|e|\) and the number of positive \(k_v\)'s is the size of the union, this is precisely (2). Hence \(P\) is nonzero whenever \(|z_e|<R_e\) for all \(e\).

Set \(Z(s)=P(s\boldsymbol c)\). Then \(Z(0)=1\), and \(Z\) has no zero in \(|s|<1/q\). If \(q<1\), \(Z(s)\) is a real positive continuous function along \([0,1]\), since it starts at one and never vanishes there. If \(q=1\), continuity gives \(Z(1)\ge0\); strict positivity is not guaranteed there: the quadratic triangle \(xy+xz+yz\) has ratio one and gap zero. This proves the sign claims without relying on a numerical root finder.

## 3. A deterministic approximation with exact coefficient work

Write \(m=|\mathcal E|\). Suppose \(q\le1-\delta<1\) with fixed slack. The analytic logarithm equal to zero at \(s=0\) is well defined on the zero-free disk. Factoring \(Z\) into its at most \(m\) roots and expanding each \(\log(1-s/\alpha)\), its Taylor tail at \(s=1\) beyond degree \(k\) has absolute value at most
\[
       \frac{m q^{k+1}}{(k+1)(1-q)} .
\]
Thus take \(k=O_\delta(\log((m+1)/\epsilon))\). The analytic branch agrees with the real logarithm at \(1\).

The coefficients to that order can be found with a connected-support computation. For \(T\subseteq\mathcal E\), let \(Z_T(s)\) be (2) restricted to monomials in \(T\), with all other variables set to zero in the multivariate selector polynomial. Define the formal logarithm contribution of a support \(S\) by
\[
     L_S(s)=\sum_{T\subseteq S}(-1)^{|S|-|T|}\log Z_T(s).
\]
Boolean-lattice inversion gives \(\log Z(s)=\sum_S L_S(s)\). A formal multivariate expansion shows \(L_S\) has no term of degree below \(|S|\): it gathers exactly the monomials in the logarithm with support \(S\). If \(S\) is disconnected in the monomial intersection graph, \(L_S=0\), since the partition function on a union of disjoint components is multiplicative, and the logarithm additive, with every component contribution cancelled by the inclusion-exclusion over the other component. Hence the needed Taylor coefficients use only connected sets \(S\) of size \(\le k\).

For maximum intersection degree \(\Delta\), all such sets can be enumerated, with duplicates discarded, using depth-first tree walks of length \(2(|S|-1)\) starting at any vertex. Each set has a spanning tree and a traversing walk, and there are at most \(m\max(1,\Delta)^{2(|S|-1)}\) such walks for any size. For a fixed \(S\), enumerate subsets \(T\) and the terms of each \(Z_T\) directly using (2), taking \(2^{O(k)}{\rm poly}(N,k)\) work. Determine each truncated logarithm, for example, by formal division of \(Z'_T\) by \(Z_T\) (constant term one) and integration. Coefficients are exact rationals. With bounded arities the dyadic weights have exponent \(O(k)\) on each monomial of \(Z_T\); truncating expansions at order \(k\) therefore needs polynomially many bits for each exact coefficient, including the small integer denominators of the log. Combining over all connected sets increases bit lengths only polynomially. If arity and occurrence are fixed then \(\Delta\) is bounded, and the list of possible ratios in (1) is finite, so \(q<1\) automatically supplies fixed positive slack depending only on those bounds.

After computing the truncated real logarithm, exponentiate with adequate rational precision and multiply by \(2^n\). A guaranteed logarithmic error \(O(\epsilon)\) yields a relative error \(O(\epsilon)\), with constants adjusted as needed. The exact logarithm at \(1\) has magnitude \(O_\delta(m)\) by the root expansion; exponential evaluation or range reduction therefore needs only polynomially many bits. This gives the asserted deterministic FPTAS of the positive ordinary gap, and normalization by \(2^{-n/2}\) gives the same relative guarantee if desired.

## 4. Comparison with the occurrence-two Ising special case

If every variable occurs at most twice, a variable in two monomials is an edge in the monomial intersection multigraph, and one in a single monomial causes no pair interaction. Then (2) is the ferromagnetic lattice-gas form with weight \(2^{|E(S)|}\); equivalently
\[
        2^{|E(S)|}
            =2^{\sum_{e\in S}\deg(e)/2}\, (2^{-1/2})^{|\partial S|}.
\]
The multivariate Lee–Yang disk after this rescaling already yields the same sufficient radius in that pair-interaction case. Formula (3) and the contraction give a single proof that applies also to higher variable occurrence when the incidence product bound is sufficient. For zero-free interpolation of a different Boolean-cube polynomial family in the small-parameter regime see [Barvinok](https://arxiv.org/abs/1503.07463). The algorithmic connected-support method is the standard Barvinok–[Patel–Regts](https://arxiv.org/abs/1607.01167) approach; the proof here identifies this signed Boolean incidence polynomial and its explicit zero-free region, not a new general Taylor algorithm.

For the coincidence theorem see, for example, [Borcea–Brändén, Pólya–Schur master theorems](https://annals.math.princeton.edu/2009/170-1/p14). This result does not claim that outside (1) negative gaps must occur or that inside the critical boundary relative estimation remains efficient. In particular it does not settle all pure cubic instances of variable occurrence three or four.

Run `python3 verify_factor_boolean_gap_zero_free.py` normally. Its tests compare the direct Boolean sign sum, subset expansion and incidence contraction, and independently reconstruct low logarithm coefficients from connected supports.
