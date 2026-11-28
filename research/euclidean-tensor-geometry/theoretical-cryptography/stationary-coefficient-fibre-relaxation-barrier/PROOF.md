# Stationary coefficient fibres beyond the lattice and LP tests

A fixed translation-invariant stencil can have NP-complete finite-box feasibility even when the target is known to be in the integer image lattice and has a point in the real coefficient box. We construct one fixed bank of sparse \(0\)-\(1\) polynomial stencils with a single binary output. Both certificates are elementary and are supplied by the reduction. This separates exact boundary feasibility from the uniform inset lifting possible for fixed-normal windows.

## 1. Statement

There is a fixed list of \(36\) distinct polynomials \(Q_t\in\mathbb Z[X,Y]\), each with \(0\)-\(1\) coefficients and at most seven terms, with the following property. For a complete, explicitly sized rectangular input window \(W\subseteq\mathbb Z_{\ge0}^2\), each input polynomial \(U_t\) has support in \(W\). Define the scalar observation
\[
                  \mathcal C(U)=\sum_{t=1}^{36} Q_t U_t .
\]
With a supplied \(0\)-\(1\) polynomial target \(F\), deciding if the fibre \(\mathcal C(U)=F\) has a \(0\)-\(1\) input is NP-complete, and counting such inputs is \(\#\mathrm P\)-complete under parsimonious reductions, **even on instances with both certificates**
\[
  \mathcal C(U^{\rm int})=\mathcal C(U^{\rm frac})=F,\qquad
  [U^{\rm int}]\subset\{-1,0,1\},\quad
  [U^{\rm frac}]\subset\{0,\tfrac12,1\}.                    \tag{1}
\]
Here the certificates are also supported in the same complete input rectangle; bracket notation lists allowed coefficient values, zero off support. They can be included in the input. This relaxes the box and the integrality conditions separately, not both at once. For formal total languages and counting functions with the certificates included, reject or return zero on malformed or false certificates; both can be checked by exact convolution. Input size includes the window and the padded output array, or equivalently dimensions in unary with full coefficient grids. No succinct rectangle with an exponentially long certificate is being used.

The hardness construction is unchanged if the digit range is \(\{0,\dots,H\}\) for any \(H\ge1\), since a positive common marker bounds every input digit by one whenever the target is binary. This is not a lower bound for every fixed stencil. It is also not a claim about one input polynomial undergoing multiplication by a single nonzero scalar polynomial, which is injective in the polynomial ring.

## 2. Boolean rows and a one-output stationary encoding

Use a 3-CNF with \(n\) named variables and \(m\ge2\) clauses, each with exactly three literals on three distinct variables. Index variables by columns \(i=0,\ldots,n-1\) and clauses by rows \(j=0,\ldots,m-1\). The site type consists of a row flag \(\rho=0,1,2\) (first, interior, last) and a literal flag \(q=0,1,2\) (absent, positive, negative). Let
\[
       g_0(v)=0,\qquad g_1(v)=v,\qquad g_2(v)=1-v
                 \quad (v\in\{0,1\}).
\]
A tile \(t=(\rho,q,v,l)\) has a hidden column bit \(v\) and incoming horizontal bit \(l\). Its outgoing bit is \(r=l\lor g_q(v)\). Its north and south bits are
\[
         a=\begin{cases}0&\rho=0\\ v&\rho\ne0,\end{cases}
 \qquad b=\begin{cases}0&\rho=2\\ v&\rho\ne2.\end{cases}
\]
The two end row flags are never used on the same row. This finite catalogue has \(3\cdot3\cdot2\cdot2=36\) tiles.

Select residues modulo \(M=26\). Use marker residues \(0,1\), type residues \(d_{\rho q}=3+2(3\rho+q)\) (from \(3\) to \(19\)), horizontal residue \(h=21\) and vertical residue \(v_0=23\). Put
\[
     Q_t=1+X+X^{d_{\rho q}}+
          lX^h+(1-r)X^{h+M}+
          aX^{v_0}+(1-b)X^{v_0}Y.                          \tag{2}
\]
All displayed monomials are distinct, and zero-coefficient terms are simply absent. The two markers are always present. The type term identifies \((\rho,q)\), the term at \(h\) identifies \(l\), and at least one vertical term identifies the hidden bit \(v\) for every row flag. Thus the stencils are distinct.

Use the complete physical window
\[
          W=\{0,\ldots,Mn-1\}\times\{0,\ldots,m-1\}.
\]
The logical site \((i,j)\) is at \((Mi,j)\), but **all physical sites** are eligible input coordinates. The target \(F\) has coefficient one at precisely the following positions and zero everywhere else:
- At each logical site, offsets \(0,1,d_{\rho q}\) in the first coordinate, using only its specified type.
- At offset \(h\) of logical columns \(1,\ldots,n-1\) in each of the \(m\) rows.
- At offset \(v_0\) of all \(n\) logical columns in rows \(1,\ldots,m\), including the exterior bottom row.

These lists have no overlapping positions. The output grid can be padded to include all translates of all stencils by sites in \(W\); the padding entries are zero. The entire construction has size polynomial in the input formula.

Suppose an input array is nonnegative integral and attains \(F\). In the target, the only possibly nonzero residues modulo \(M\) in the first coordinate lie in
\[
                   S=\{0,1,3,5,\ldots,23\}.
\]
The only pair \((z,z+1)\) modulo \(M\) with both residues in \(S\) is \((0,1)\). A positive tile digit would emit positively at both marker sites, with no cancellation because the stencils and inputs are nonnegative. Its starting residue must therefore be zero, giving precisely the logical input sites. At such a site the unit marker at residue zero forces exactly one tile with weight one. The type residues then force the specified type.

At an interior horizontal check site the coefficient is \(l_{\rm next}+(1-r_{\rm prev})\), required to equal one; this says that the horizontal bits match. At the first column only the \(l\) term is present, required to be zero. At the exterior east column only \(1-r\) is present, also required to be zero. Thus the accumulated OR in each clause row starts at zero and ends at one. At an interior vertical check site the coefficient is \(a_{\rm next}+(1-b_{\rm prev})=1\), which matches bits in adjacent rows and hence fixes the chosen variable bit along each column. At the top only the zero north bit is present; at the exterior bottom the complement of the zero south bit gives one. These are exactly the specified boundary observations.

The selected column bits must therefore satisfy the formula. Conversely, every satisfying assignment determines the horizontal OR along each row and hence determines exactly one input; it meets every marker, type, horizontal, vertical and exterior condition. This proves parsimony, with no rotations, phases, or unused witness choices.

For the counting source, an arbitrary polynomial-time Boolean witness verifier can be converted to a polynomial-size Boolean circuit; the usual gate variables and width-at-most-three Tseitin constraints extend each accepted input uniquely. Simplify repeated literals and remove tautologies, retaining all named variables. To obtain exactly three distinct variables per clause, add three fresh bits forced to zero by the seven three-literal clauses that individually exclude each of their other bit patterns, and use distinct fresh zero literals to pad shorter clauses. All extensions are unique, and the added clauses ensure \(m\ge2\). This gives the required parsimonious \(\#\mathrm P\)-hard source for the stipulated clause format. The decision source is likewise NP-hard. Conversely, multiplication and comparison are polynomial on an explicitly sized grid, so membership in NP and \(\#\mathrm P\) follows by guessing the full input once.

## 3. Both relaxed certificates on every instance of the reduction

A **row profile** for row \(j\) is the binary tile array on just that row obtained by taking any bit vector satisfying that clause and deterministically evaluating its horizontal OR from zero. Profile arrays are supported on the logical input sites of the row. Every such profile independently makes the correct markers, types and all horizontal output coefficients for that row, including the first and exterior east columns. Its vertical contributions are determined by the chosen bit vector: on inner sides of the row the north term is the bit and the outgoing south term is one minus the bit; on the outer top or bottom sides these terms are fixed as above. These descriptions are linear in an affine combination of profiles whose weights sum to one. Thus if the bit marginals agree in all rows, that combination across all rows gives the exact target, including every boundary and all off-phase zeros.

**Fractional boxed certificate.** For each clause choose a complete bit vector for which its first two literal truth values are opposite. This is possible because they involve distinct variables. Both this vector and its bitwise complement satisfy the clause. Average their two row profiles. All column marginals become \(1/2\) regardless of the clause, so the vertical contributions match throughout. The resulting array has coefficients in \(\{0,1/2,1\}\), is supported in \(W\), and attains \(F\).

**Signed integer certificate.** Here set the desired column marginals to zero. If a clause has a negative literal, the all-zero vector satisfies it; use that row profile. If the clause is all positive, choose two distinct variables \(i,k\) from it and use the integer combination of row profiles
\[
                  P_j(e_i)+P_j(e_k)-P_j(e_i+e_k).           \tag{3}
\]
All three satisfy the clause; the coefficient sum is one and the bit marginals are zero. The coefficients of (3) are in \(\{-1,0,1\}\). To see why no coefficient two occurs, the profile for \(e_i+e_k\) has each incoming OR state and each variable bit equal to the OR of the two corresponding bits in the positive profiles. This uses that the only active literals of this row are positive. If the two positive profiles choose the same tile at a site, then the third chooses that tile as well, cancelling the excess. If they choose different tiles, no tile has two positive contributions in the first place. On summing the rows, their tile coefficients have disjoint site supports. The common zero margins match the vertical terms, also at the outer two boundaries because the affine weights sum to one. This proves the signed integer part of (1).

The certificates are available in time polynomial in the formula size even when its solution set is empty. Merely checking that the target lies in the finite-window integer image and in the image of the real box cannot decide whether it lies in the image of the integer box. Neither (1) nor the reduction asserts that a real solution lies at fixed positive distance from all box faces. In fact, the marker constraints and the zeros in the target force many coefficients to vanish. Thus there is no conflict with an inward-margin lifting theorem.

For a fixed width strip a standard transfer dynamic program does count these box fibres in polynomial time: scan along the long dimension, storing a bounded number of previous slices (the bound is the fixed stencil extent in the scan direction). Store one of finitely many binary channel arrays per slice, and test an output plane as soon as its last contributing input plane is processed. Process initial and terminal zero padding as well. The state bound is \(2^{O(w)}\) in the short dimension \(w\) of the physical window with constants depending on the bank. The hardness theorem concerns both dimensions unbounded.
