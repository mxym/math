# Which coefficient bits survive unit-separated unramified evaluations?

Ordinary integer evaluations can lose target-coefficient precision, as quantified in the [ordinary-evaluation note](https://github.com/mxym/math/blob/b826a28be07cd7497ba4734277940b40fa678de3/research/euclidean-tensor-geometry/theoretical-cryptography/ordinary-evaluation-squarefree-coefficient-precision.md). The [Boolean contraction manuscript's arithmetic subsection](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex) avoids that issue for its local Lagrange step by evaluating in an unramified coefficient algebra at nodes with pairwise unit differences. This note examines two questions about that distinction in a self-contained finite input model: the sharp residue-field size for **one** coefficient at unchanged precision, and whether extension values may be replaced by their base traces. It does not audit the contraction recursion or the manuscript's separate tapered recovery step.

## 1. Oracle models and exact results

Let \(C=\mathbb Z/2^P\mathbb Z\) for \(P\ge1\), and let \(R=\mathcal O_e/2^P\mathcal O_e\) be the quotient of the integers in the degree-\(e\) unramified extension of \(\mathbb Q_2\). Its residue field has size \(q=2^e\); the embedding \(C\subset R\) is understood. An unknown \(F\in C[X_1,\ldots,X_b]\) has total degree at most \(D\). For a specified \(\beta\in\mathbb N^b\) with \(|\beta|\le D\), the target is the entire residue \(c_\beta=[X^\beta]F\in C\).

There are two distinct oracles. In the **full** model a query at any \(z\in R^b\) returns \(F(z)\in R\). In the **trace-only** model it returns \(\operatorname{Tr}_{R/C}(F(z))\in C\), with no multipliers at the input to the trace. In both cases coefficients and returned values use the same precision \(P\), and the lower bounds allow arbitrarily many adaptive queries to arbitrary points of the whole ring. They are not white-box lower bounds.

Define a folded exponent by
\[
 \theta(a)=
 \begin{cases}
 0 & a=0,\\
 1+((a-1)\bmod(q-1)) & a>0 ,
 \end{cases}
\]
componentwise on multi-indices. Let \(O_\beta\) be the orbit of \(\theta(\beta)\) under the permutation \(\eta\mapsto\theta(2\eta)\), and let \(h_\beta=|O_\beta|\), which divides \(e\).

* **Full values.** The coefficient is determined if and only if \(\beta\) is the only exponent of total degree at most \(D\) in its folded class. For \(\beta\ne0\) this says exactly
  \[
  \max_i\beta_i\le q-1,\qquad D<|\beta|+q-1.              \tag{1}
  \]
  Thus the least sufficient residue-field size is the least power of 2 at least \(\max(\max_i\beta_i+1,D-|\beta|+2)\). The constant coefficient is always obtainable at zero.
* **Trace-only values.** The coefficient is determined if and only if
  \[
  e/h_\beta\ \text{is odd},\qquad
  \{\alpha:|\alpha|\le D,\ \theta(\alpha)\in O_\beta\}
       =\{\beta\}.                                      \tag{2}
  \]
  For a squarefree target with \(s\ge1\) active variables, if \(e\ge2\) this simplifies to \(D<\min(2s,s+q-1)\). Even arbitrarily large \(q\) does not remove the trace-only obstruction at degree \(2s\). For \(e=1\), trace is the identity and (1) applies.

These criteria characterize all \(P\) bits, not how many fewer bits might still be available above the stated degree ranges.

## 2. Unit nodes and the full-value result

The Teichmüller representatives \(T\subset R\) are the roots of \(Z^q-Z\), one in each residue class. The reduction of its derivative is \(-1\), so distinct residue classes have unique lifts and their differences are units. The nonzero representatives form the roots of unity \(\mu_{q-1}\) and inherit the cyclic group of the nonzero residue field. This is standard unramified arithmetic; see [Wan's setup for Teichmüller lifting](https://www.math.uci.edu/~dwan/lift.pdf) and [Hubrechts, *Fast arithmetic in unramified \(p\)-adic fields*](https://arxiv.org/abs/0906.5510).

At these nodes \(z^a=z^{\theta(a)}\) for every exponent \(a\). Thus the polynomial of individual degrees \(\le q-1\) representing \(F|_{T^b}\) has coefficient at \(\eta\) equal to
\[
 c^{\mathrm{fold}}_\eta=\sum_{\alpha:\theta(\alpha)=\eta}c_\alpha .
\tag{3}
\]
Its coefficients are exactly determined at precision \(P\): in one variable the \(q\times q\) Vandermonde has unit determinant, and on the grid the evaluation matrix is a tensor product of these. In particular there is no coefficient lift beyond the \(P\) residue bits. If the class in (3) has only the target exponent among those allowed, this determines \(c_\beta\). Conversely if there is another exponent \(\alpha\) in the class, the difference
\(2^{P-1}(X^\beta-X^\alpha)\) vanishes at **all** points of \(R^b\). Its reduction before scaling is a zero polynomial function on the residue field and each evaluation therefore lies in \(2R\). The two scaled monomials have different target coefficients in \(C\). This argument does not incorrectly assume the folding is an exact identity at non-Teichmüller points.

The explicit bound (1) follows because zero exponents cannot mix with positive ones under \(\theta\). If a target exponent is already at least \(q\), decreasing it by \(q-1\) produces another allowed exponent in the class. Otherwise it is the unique shortest exponent vector in its class, and the smallest other vectors increase one positive exponent by \(q-1\). Distinguishing a specified coefficient need not require the \(D+1\) residue classes sufficient to distinguish every univariate coefficient.

## 3. What the unweighted ring trace forgets

The Galois group of \(R/C\) is generated by the lift of squaring on the residue field; on Teichmüller representatives this acts exactly by squaring. Ring trace is the sum of the \(e\) conjugates and reduces to field trace modulo 2; each individual conjugation fixes the base coefficients. See [Hubrechts](https://arxiv.org/abs/0906.5510) for Frobenius arithmetic and [Fotue Tabue–Mouaha, §§2, 4–5](https://arxiv.org/pdf/1701.08740) for Galois-ring trace conventions and the cyclotomic cosets used in trace representations of codes; the claim here is the equal-precision identifiability criterion for the specified coefficient, not a new trace or coset formula.

On \(T^b\), therefore, \(\operatorname{Tr}_{R/C}(F(z))\) is the evaluation of the folded polynomial
\[
 \sum_{\alpha} c_\alpha\sum_{j=0}^{e-1}X^{\theta(2^j\alpha)}.
\]
Each member \(\eta\) of an orbit \(O\) has the same coefficient
\[
 (e/|O|)\sum_{\alpha:\theta(\alpha)\in O}c_\alpha .
\tag{4}
\]
Unit-separated interpolation gives this weighted orbit sum at precision \(P\). Exactly when (2) holds, it reads out the target by division by an **odd unit**. Necessity follows already from reduction modulo 2: if the multiplier \(e/h_\beta\) is even, the trace of the target monomial is zero as a function on the residue field. If a distinct exponent lies in the same orbit, the two monomial traces agree on the residue field. In either case multiply the difference by \(2^{P-1}\) as above to get indistinguishable trace oracles on the entire ring with different target coefficients.

One can test (2) without listing the degree simplex. For each of the at most \(e\) orbit members \(\eta\), its unique shortest ordinary exponent representative is \(\eta\) itself; the next possible degree is \(|\eta|+q-1\) if \(\eta\ne0\). These tests use polynomial bit work in \(b,e,\log(D+2)\).

For a squarefree target and \(e\ge2\), doubling cycles through the \(e\) distinct positive exponents \(1,2,4,\ldots,2^{e-1}\) simultaneously on all active coordinates; thus \(h_\beta=e\). The earliest distinct ordinary exponent in its orbit has degree \(\min(2s,s+q-1)\): either square the target monomial, or take the first larger exponent folding back to the original target. For example \(X^2\) and \(X\), after scaling by \(2^{P-1}\), are indistinguishable by unweighted traces at all ring points, even for \(q\ge4\), where genuine full values at the same precision distinguish their linear coefficients. A separate minimum-degree example is the constant coefficient, invisible in its top bit under unweighted trace when \(e\) is even.

## 4. Explicit bit width and a distinct weighted-trace interface

For a single folded coefficient no grid table needs to be stored. One may use the standard roots-of-unity filter (see [Cantor–Kaltofen's principal-root formulation](https://kaltofen.math.ncsu.edu/bibliography/87/CaKa87_techrep.pdf)). In one variable, the folded constant coefficient is \(F(0)\). For \(1\le a\le q-1\) the functional is
\[
 \frac{1}{q-1}\sum_{z\in\mu_{q-1}}z^{-a}F(z)
             -{\bf1}_{a=q-1}F(0).                       \tag{5}
\]
The nonzero-node sum counts all powers congruent to \(a\) modulo \(q-1\), including the constant only when \(a=q-1\). Subtracting that constant is essential because the folded class of 0 is separate. For an exponent not divisible by \(q-1\), a generator raised to that exponent differs from 1 by a unit, so the geometric sum is zero; \(q-1\) is odd and its inverse is valid modulo \(2^P\). The tensor product of (5) does the same in all variables. Formula (4) can be read with the same filter on trace-only values.

For a concrete bit model, an explicit monic defining polynomial of extension degree \(e\) with irreducible reduction is given. In its power basis, a full ring scalar occupies \(eP\) bits, not \(P\). With \(s\) active variables, enumerate at most \(q^s\) queries while keeping the current tuple, a product of weights and one accumulator. Schoolbook modular multiplication and monic reduction use \(O(eP)\) scratch bits and polynomial time in \(e,P\). Each node can be lifted on demand, one precision bit at a time from \(Z^q-Z\), using at most \(P\) bits per base coordinate (the \(q\)-th power uses \(e\) squarings). Thus, apart from the given evaluator and ordinary loop/input indexing, live ring data take \(O((s+1)eP)\) bits, and ring work per query is polynomial in \(s,e,P\). No polynomial-in-input-length number of calls or unit-cost extension arithmetic is asserted.

If one were instead allowed a **weighted-trace** query of the form \((z,w)\mapsto\operatorname{Tr}_{R/C}(wF(z))\) with \(w\in R\) chosen per call, then the full projection can be accumulated with only \(P\)-bit replies. Choose \(\xi\in R\) with trace 1; this exists because the field trace onto \(\mathbb F_2\) is surjective, and a lift of a field element of trace 1 has odd trace, which can be normalized by its inverse. Surjectivity can also be seen directly: \(\sum_{j=0}^{e-1}X^{2^j}\) is a nonzero polynomial of degree less than \(q\), and its values on the residue field lie in \(\mathbb F_2\). In the stated model one may compute the trace of a trial lift from the diagonal coefficients of its multiplication matrix, one basis column at a time. Some basis element has odd trace, so this also fits the polynomial bit-work and scratch bounds. If the full filter weights are \(\lambda_z\), take \(w=\xi\lambda_z\) in each query and add the base residues. Since the full sum (3) is already in \(C\), its trace after multiplication by \(\xi\) equals that base scalar. This does not avoid providing the extension nodes and weights; it shows why adding arbitrary **unweighted** trace replies is a different, weaker interface.

The original manuscript's local use of unit differences concerns genuine extension-ring values and may include elements of a truncated polynomial algebra over that extension. The present trace characterization assumes base coefficients and only the stated scalar oracle. In particular, it neither imposes a change on that proof nor converts any residue computation into an exact integer zero test without a separate bound. No factorization or recovery application is asserted.

Finite checks compared the two criteria with explicit evaluation row spaces for 2,034 residue-field cases, and compared (3)–(5) and weighted replies with actual ring arithmetic in 384 higher-precision cases.
