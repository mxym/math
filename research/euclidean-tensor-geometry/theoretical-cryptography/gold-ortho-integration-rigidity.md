# Exact ortho-integration rigidity for every Gold exponent

Let \(K=\mathbb F_{2^n}\), \(n\ge2\), choose \(0<k<n\), and set \(\pi(0)=0\), \(\pi(x)=x^{-(2^k+1)}\) for \(x\ne0\). We classify all alternating \(\mathbb F_2\)-bilinear maps \(B:K\times K\to K\) satisfying the fully specified orthogonality constraints
\[
 \operatorname{Tr}_{K/\mathbb F_2}\bigl(\pi(x)B(x,y)\bigr)=0
                   \qquad(x\ne0,\ y\in K).                               \tag{1}
\]
This is a structural theorem for public finite-field functions, not a claim about any implementation.

## 1. Classification and Gold consequence

**Theorem.** If \(2k\ne n\), the whole solution space consists of
\[
 B(x,y)=c\bigl(xy^{2^k}+x^{2^k}y\bigr),\qquad
 c\in\mathbb F_{2^{\gcd(k,n)}}.                                          \tag{2}
\]
If \(2k=n\), the whole solution space consists of all alternating bilinear maps with values in the middle subfield \(\mathbb F_{2^k}\). In particular no APN hypothesis on \(B\) is required.

For \(\gcd(k,n)=1\), let \(G(x)=x^{2^k+1}\), the Gold APN function. Its ortho-derivative (using the absolute trace pairing) is \(\pi\). Indeed, for fixed nonzero \(x\), its polar map in \(y\) is \(x^{2^k+1}(t^{2^k}+t)\) with \(t=y/x\). The kernel is \(\mathbb F_2\) in the \(t\)-coordinate, and the trace-zero subspace, also of dimension \(n-1\), is exactly the image before multiplication by \(x^{2^k+1}\). The only nonzero normal is \(\pi(x)\).

If a quadratic APN function has this same ortho-derivative, its polar form satisfies (1) and is nonzero. Formula (2) leaves only the Gold polar form, since \(\mathbb F_2^\times=\{1\}\). For the one coprime midpoint \(n=2,k=1\) the solution space of the midpoint clause is also one-dimensional, spanned by the Gold form. Two quadratic functions with the same polar form differ by an affine function. Thus **the Gold ortho-derivative has exactly one APN ortho-integral up to affine addition**, for every admissible \(n,k\), without any dimension bound.

More generally, if the ortho-derivative of any quadratic APN function belongs to the input/output linear orbit of the Gold ortho-derivative, then the function itself is EA-equivalent to that Gold function. To see this, for invertible linear \(U,V\), the transformed function \(V G(Ux)\) has normal \((V^*)^{-1}\pi(Ux)\) with \(V^*\) the trace adjoint. Undo the input/output maps, apply uniqueness, and then restore the affine term.

## 2. Why only certain exponent collisions matter

Write \(M=2^n-1\), \(d=2^k+1\). Every alternating bilinear map has a unique representation
\[
 B(x,y)=\sum_{0\le i<j<n} c_{ij}
              \left(x^{2^i}y^{2^j}+x^{2^j}y^{2^i}\right).
\]
For completeness, the products \(x^{2^i}y^{2^j}\) are independent over \(K\) as functions on \(K^2\), by applying the root bound in each variable successively; by dimension they span all \(\mathbb F_2\)-bilinear functions. Alternation makes the map symmetric in characteristic two, and evaluating on \((x,x)\) makes the diagonal coefficient array vanish by uniqueness of the remaining Frobenius terms. Set \(c_{ji}=c_{ij}\).

Using Frobenius invariance of trace to move the powers of \(y\) in (1) makes that condition equivalent to the following Laurent polynomial vanishing on \(K^\times\):
\[
             \sum_{i\ne j}c_{ij}^{\,2^{-j}}\,
                   x^{(2^i-d)2^{-j}}=0 .                                 \tag{3}
\]
Here \(2^{-j}\) means inverse Frobenius on coefficients, or inverse power of 2 modulo \(M\) on exponents. The trace pairing is nondegenerate, so requiring the expression paired with every \(y\) to vanish imposes (3) as an equality in \(K\), not merely a trace equality. Powers whose residues modulo \(M\) are distinct are linearly independent as functions on \(K^\times\). Thus only collisions between rotations of the \(n\)-bit words of \(E_i=2^i-d\bmod M\) can cancel.

Replacing \(k\) by \(n-k\) amounts to rotating both powers in \(\pi\) by \(2^k\), and transforming \(B\) by the inverse output Frobenius in (1). Concretely \(\pi_k=\pi_{n-k}^{2^k}\) on \(K^\times\), and \(B_{n-k}^{2^k}=B_k\) for the unscaled Gold polar forms. It suffices to treat \(k\le n/2\).

## 3. Off the midpoint

Assume \(2k<n\). The exponents for \(i=0,k\) are \(-2^k,-1\bmod M\); they are in the same full-length rotation orbit with weight \(n-1\). No other word has that weight. We show that every other index has a distinct orbit and, except for one explicit case, that orbit has size \(n\).

* For \(0<i<k\), the word has zeros at bit \(0\) and at bits \(i,i+1,\ldots,k-1\), with all other bits one. Its weight is \(n-k+i-1\).
* For \(k<j<n\), the word has zeros at bit \(k\) and at \(j,j+1,\ldots,n-1\), with all other bits one. Its weight is \(j-1\).

Weights distinguish the words within either list. Across lists a collision can only have \(j=n-k+i\). If \(i=1\), the first word has one consecutive zero run, while the second has two (since \(n>2k\) gives \(j>k+1\)). If \(i\ge2\), both words have two zero runs of lengths \(1\) and \(k-i\). The intervening one-run lengths, starting after the isolated zero, are \(i-1,n-k\) for the first and \(n-2k+i-1,k\) for the second. When \(k-i\ge2\) rotation has to preserve the distinguished isolated zero, and the first lengths differ. When \(k-i=1\) the two unordered gap pairs \(\{k-2,n-k\}\) and \(\{n-k-2,k\}\) differ because \(n>2k\). This proves disjointness across the lists.

A word with a single zero run or with two zero runs of unequal length has full rotation orbit, since a distinguished run must map to itself with its start preserved. In the remaining two-isolated-zero case, a proper period requires the two ones gaps to be equal. For \(0<i<k\) this cannot happen: the gaps would be \(k-2,n-k\). For \(k<j<n\) it requires \(j=n-1\) and \(n-k-2=k\), i.e. \(n=2k+2\). That single exceptional orbit has period \(n/2=k+1\).

For every index \(i\notin\{0,k\}\) whose orbit is full, the exponents arising from that \(i\) and all \(j\ne i\) in (3) are distinct and disjoint from all other index classes. Thus all the corresponding coefficients vanish, including their symmetric partners. If the exceptional \(i=n-1\) occurs, only \(j=0,k\) can remain in its row, as the other rows have already vanished. The two rotations \(0,-k\) are distinct modulo its orbit period \(k+1\), so these two coefficients also vanish. Only \(c_{0k}\) survives. Its two appearances in (3) both have exponent \(-1\) and give \(c_{0k}^{2^{-k}}+c_{0k}=0\), equivalent to membership in \(\mathbb F_{2^{\gcd(k,n)}}\). This proves (2), in both directions.

## 4. At the midpoint

Now \(n=2k\). The indices pair as \(i,i+k\), for \(0\le i<k\), and \(E_{i+k}=2^kE_i\bmod M\). The orbit for \(i=0\) has a single zero and full length \(n\). For \(1\le i<k\) the weights \(k+i-1\) distinguish all the remaining pairs. The preceding binary description for \(0<i<k\) applies unchanged: when \(i=1\) there is a single zero run; when zero runs have unequal lengths the longer run fixes the period; when both zeros are isolated the gaps \(k-2,k\) differ. Hence each pair has full orbit \(n\), and there are no collisions except the indicated index pairing.

In (3) the term from \((i,j)\) pairs exactly with the term from \((i+k,j+k)\), reducing all indices modulo \(n\). The two omitted diagonal terms pair with each other and impose nothing. Consequently all conditions are exactly
\[
                       c_{i+k,j+k}=c_{ij}^{2^k}.
\]
This is the coefficient equality \(B^{2^k}=B\) for all inputs, that is, having values in \(\mathbb F_{2^k}\). Conversely each such map obeys (1), since \(\pi(x)=N_{K/\mathbb F_{2^k}}(x)^{-1}\) is also in the subfield and the absolute trace of every subfield element from the quadratic extension is zero. This proves the midpoint theorem.

## 5. A short deterministic direction certificate

One does not need all \(2^n-1\) directions to certify the structural conclusion when the Gold normal is already specified. Let \(v=\min(k,n-k)\). Set
\[
 N_{n,k}=
 \begin{cases}
 \frac n2(n-1), & 2k=n,\\
 n^2-2n+2-(\frac n2-1)\mathbf1_{\,n=2v+2}, & 2k\ne n .
 \end{cases}
\]
Then testing (1) only at any \(N_{n,k}\) consecutive powers of a fixed multiplicative generator of \(K^\times\), for all \(y\), is sufficient.

To verify the number, \(N_{n,k}\) counts the distinct residues \((2^i-d)2^{-j}\) with \(i\ne j\). Off the midpoint the rows \(i=0,k\) together cover all \(n\) rotations of their common orbit (each omits a different position). Every other full orbit contributes \(n-1\); the exceptional orbit if present contributes \(n/2\), since deleting one \(j\) cannot delete a position with two preimages. At the midpoint each pair covers \(n-1\) positions because the omitted \(j=i\) matches \(j+k=i+k\). Output Frobenius preserves the support count. If \(\theta\) is a generator, evaluating (3) at consecutive powers of \(\theta\) gives a Vandermonde matrix in the \(N_{n,k}\) distinct values \(\theta^e\), up to nonzero column scalings from the starting power. It is invertible, so all coefficients already vanish and the full relation holds.

This count is within an asymptotic factor two of a lower bound for arbitrary direction sets off the midpoint. The ambient space of alternating maps has binary dimension \(n\binom n2\), while the solution dimension is \(\gcd(n,k)\). A single direction imposes at most \(n-1\) conditions (its linear functional in \(y\) automatically vanishes at \(y=x\)). Thus any set of directions certifying precisely the same solution subspace must have size at least
\[
           \left\lceil\frac{n\binom n2-\gcd(n,k)}{n-1}\right\rceil.
\]
This is a statement about a fixed supplied normal and public identities, not data collection from a target.

## 6. Prior work and verification

* Couvreur–Canteaut–Perrin, [On the Properties of the Ortho-Derivatives of Quadratic Functions](https://wcc2024.sites.dmi.unipg.it/WCC_proceedings.pdf), WCC 2024, §4, introduce ortho-integration and give the general binary linear system. They report unique ortho-integrals up to affine addition for the known quadratic APN examples on 6, 7 and 8 bits. The general possibility of collisions is left open there. The proof above establishes the full exact solution space analytically for all Gold normals and all dimensions, adds the non-coprime/midpoint clauses, and reduces the direction certification to an explicit quadratic-length set. It does not assert collision-freeness for arbitrary ortho-derivatives.
* Gold ortho-derivatives and their use as EA invariants are established background; see Canteaut–Couvreur–Perrin, [Recovering or Testing Extended-Affine Equivalence](https://arxiv.org/abs/2103.00078), and Beierle–Carlet, [Gold functions and switched cube functions are not 0-extendable in dimension \(n>5\)](https://doi.org/10.1007/s10623-022-01111-6), Definition 2 and §3. That extendability problem is different from the exact polar-form fiber computed here.
* The sibling verifier checks the binary rotation classification and exact residues through \(n=64\). Separately, it builds the original binary constraints on arbitrary alternating maps in explicit fields through \(n=9\), without using the rotation equations, and checks their ranks at all directions and on three translated geometric segments.
