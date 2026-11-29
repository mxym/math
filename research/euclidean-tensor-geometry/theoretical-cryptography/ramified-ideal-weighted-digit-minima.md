# Weighted digits for minima in totally ramified prime-power cyclotomic lattices

We give an exact calculation of both ordinary and exact-depth minimum norms in the full totally ramified ideal chain of **every** prime-power cyclotomic field. For fixed prime it has complexity polynomial in the logarithm of the degree; it does not enumerate the vectors or the ideal layers in that degree. The reusable ingredient is a min-plus transform of a \(p\)-entry weight profile. In contrast to the unweighted repeated-root formula, the order of the base-\(p\) digits can change the answer. There is a closed formula at \(p=5\), and a different simplification in every fixed positive block once \(p\) is sufficiently large.

This is a statement about the geometry of an explicitly specified ideal chain, not arbitrary-lattice shortest-vector computation, unknown input recovery, or a cryptosystem.

## 1. Definitions and main formulas

Let \(p\) be prime, \(h\ge1\), \(m=p^{h-1}\), \(n=(p-1)m\), and \(R=\mathbb Z[\zeta_{p^h}]\). Put \(\mathfrak p=(1-\zeta_{p^h})R\), and let \(G(k)\) be the least canonical Euclidean norm of an element of \(\mathfrak p^k\setminus\mathfrak p^{k+1}\); let \(L(k)\) be the least norm of a nonzero element of \(\mathfrak p^k\). The squared metric is \(\operatorname{Tr}(x\overline x)\), counting both embeddings in each complex pair. As \(\mathfrak p^n=pR\), each squared quantity scales by \(p^2\) upon increasing \(k\) by \(n\). We give the computation for \(0\le k<n\).

For \(v=(v_0,\ldots,v_{p-1})\in\mathbb F_p^p\) define its moments
\[
         M_j(v)=\sum_{b=0}^{p-1}\binom b j\,v_b\in\mathbb F_p,
            \qquad 0\le j<p.
\]
Let \(Q_p(V)=p\sum_b V_b^2-(\sum_bV_b)^2\) on integer vectors \(V\). For a residue vector \(v\) write \(\ell(v)=\min_{V\bmod p=v}Q_p(V)\). For \(0\le j\le p-2\), define the base weight table by
\[
      B_j(c)=\min\{\,\ell(v):M_a(v)=0\ (a<j),\ M_j(v)=c\,\},
                    \qquad c\in\mathbb F_p.
      \tag{1}
\]
The table is invariant under common translations of the residue slots where they do not affect the prescribed moments. In particular \(B_j(0)=0\). For any nonnegative table \(w\) on \(\mathbb F_p\) with \(w(0)=0\), and digit \(0\le d<p\), set
\[
  (\mathcal T_d w)(c)=
   \min_{\substack{v\in\mathbb F_p^p\\M_a(v)=0\ (a<d),\,M_d(v)=c}}
                   \ \sum_{b=0}^{p-1} w(v_b) .
   \tag{2}
\]
All these finite sets are nonempty because the moment matrix is triangular with ones on the diagonal. Use \(s(w)=\min_{c\ne0}w(c)\).

**Theorem 1.** For \(k=jm+r\), feed the base-\(p\) digits of \(r\) from most significant to least, allowing leading zeros, into the sequence of updates \(w\gets\mathcal T_d w\), starting with \(w=B_j\). If the final table is \(w_k\), then
\[
                            G(k)^2=m\,s(w_k).
                            \tag{3}
\]
For \(L(k)^2\), take \(m\) times the minimum of:
* \(p^2(p-1)\);
* \(s(B_i)\) for each \(j<i\le p-2\);
* at every digit update \(w\gets\mathcal T_d w\) along the target prefix, \(s(\mathcal T_e w)\) for each \(d<e<p\), using the weight *before* that update;
* \(s(w_k)\).

This is one digit pass with at most \(p\) transforms per digit. It takes \(p^{p+O(1)}\operatorname{poly}(h\log p)\) bit operations including preparation of the \(B_j\)'s, and hence is polynomial in \(\log n\) for every fixed \(p\), given the chain depth in binary. The bound concerns the numerical minima, not a short description of an attaining element or an arbitrary ideal instance.

### Proof: trace blocks and circle cuts

In the power basis arrange the coefficients into \(m\) blocks with exponents \(a+bm\). Each block has \(p\) integer slots modulo a common translation because \(\sum_{b=0}^{p-1}\zeta_{p^h}^{bm}=0\). Subtracting the sum over indices divisible by \(p\) from the full root sum gives
\(\operatorname{Tr}(\zeta_{p^h}^s)=pm\,{\bf1}_{pm\mid s}-m\,{\bf1}_{m\mid s}\). Therefore the blocks are orthogonal with squared norm \(mQ_p\) on each. This decomposition is also used in the [previous special-case analysis](ramified-local-generator-minima.md).

For the exact base cost \(\ell(v)\), at any minimizing integer lift \(V\) of \(v\) the change \(V_b\mapsto V_b\pm p\) cannot decrease \(Q_p\). Since the cost change is
\[
  Q_p(V\pm p e_b)-Q_p(V)
      =p^2(p-1)\ \pm\ 2p^2(V_b-\overline V),
\]
one has \(|V_b-\overline V|\le(p-1)/2\). Such a minimizer exists since the attainable costs are nonnegative integers. Consequently every minimizing lift lies in \(p\) consecutive integers. It suffices to test the \(p\) choices of the beginning of that interval modulo \(p\), taking the unique lift inside it for each slot. A global shift by any integer leaves \(Q_p\) unchanged. Thus (1) is computed by enumerating residue tuples with the last slot set to zero and testing these \(p\) cuts. Setting that slot to zero loses nothing: adding a common residue shifts no moments through \(p-2\), as \(\sum_b\binom b a=\binom p{a+1}\equiv0\). It is an isometry between the sets of integer lifts.

### Proof: the digit recursion

Over \(\mathbb F_p\), putting \(Z=1+U\) gives
\[
   R/pR=\mathbb F_p[U]/(U^n),\quad
   \sum_{a=0}^{m-1}\sum_{b=0}^{p-1}v_{a,b}Z^{a+bm}
      =\sum_{j=0}^{p-2} U^{jm}
             \sum_{a=0}^{m-1} M_j(v_{a,\cdot})(1+U)^a .
   \tag{4}
\]
Here each coefficient range has length \(m\), and the omitted \(j=p-1\) term is zero modulo \(U^n\). The order of a nonzero residue is its exact \(\mathfrak p\)-depth below \(n\). Imposing order \(jm+r\) sets all earlier block moments to zero and leaves a polynomial of degree \(<m\) of exact order \(r\) at \(1\), whose \(a\)th coefficient \(c_a=M_j(v_{a,\cdot})\) has least cost \(B_j(c_a)\). The choices in different trace blocks are independent and the minima are attained.

For a general length \(p^u\) polynomial over \(\mathbb F_p\), use \(p\) blocks of length \(p^{u-1}\). Expanding \(Z^{p^{u-1}}\) as \(1+U^{p^{u-1}}\) gives the same separation into \(p\) moment polynomials, now *including* the highest digit \(p-1\). If the most significant desired digit is \(d\), all prior moment polynomials vanish. To prescribe the next moment polynomial coefficient-by-coefficient we independently take the minima (2) in its \(p\) slots under each coefficient. Higher moments are unconstrained and cannot affect the exact order in the desired range. Thus the remaining lower digits have precisely the same optimization problem with new weight \(\mathcal T_d w\). The final one-coefficient polynomial must have nonzero coefficient, yielding (3). This argument also proves the profile formula when the leading residue is specified, not just its least cost over \(c\ne0\).

For \(L(k)\), every nonzero residue deeper than the target has a unique first larger digit (possibly a larger initial block \(j\)). After choosing that digit, *all* trailing orders are allowed. The minimum over nonzero polynomials in the residual coefficient array is \(s(w)\): each nonzero polynomial pays at least one smallest nonzero cost, and a polynomial with only its constant coefficient nonzero attains it. This gives the listed candidates. A nonzero vector with **zero** residue lies in \(pR\), whose squared minimum is \(p^2n\) by the trace block formula (the minimum nonzero \(Q_p\) is \(p-1\), attained on a single unit slot). This gives the final comparison.

For complexity, the base tables use at most \(p^{p-1}\) residue vectors and \(p\) cuts each. One can compute (2) by enumerating \(p^p\) vectors, or by a dynamic program for the running moment vector in \(\mathbb F_p^{d+1}\) over \(p\) slots. The latter has at most \(p^{d+1}\) states and \(p\) choices per transition. The integer costs stay bounded by \(O(p^4 m)\), since the initial \(p\)-interval lifts have cost \(O(p^4)\) and each update costs at most \(p\) times the previous maximum. These estimates prove the stated bit bound.

## 2. When scalar weights repeat, and when digit order survives

The transformation \(\mathcal T_d\) preserves every multiplicative scalar symmetry of \(w\); it also makes the output invariant under multiplication by \(\lambda^d\) for each \(\lambda\in\mathbb F_p^\times\). Indeed multiply all input coefficients by a scalar preserving \(w\), or permute their indices by \(b\mapsto\lambda b\), respectively. In the latter case the earlier moments stay zero and the \(d\)th is scaled by \(\lambda^d\), by the triangular change between the binomial and monomial moments modulo \(p\). Similarly \(B_j(c)\) is invariant under negation and under scaling \(c\) by \(\lambda^j\); the integer lift cost is unchanged by these permutations and by negation. Thus after processing any prefix with digits \(d_1,\ldots,d_a\), the weights are constant on multiplicative cosets of a subgroup of index at most
\[
                 \gcd\big((p-1)/2,j,d_1,\ldots,d_a\big)
                 \quad(p\text{ odd}).
\]
If this index becomes one, the remainder of (3) is just an unweighted digit product.

Specifically if \(w(c)=b>0\) on \(c\ne0\), then \((\mathcal T_d w)(c)=(d+1)b\) for every \(c\ne0\). A word at exact order \(d\) needs at least \(d+1\) nonzero slots: with \(s\le d\) nonzero slots the first \(s\) vanishing moments give an invertible \(s\)-point Vandermonde system. The word \(c(Z-1)^d\) attains \(d+1\) and the specified leading coefficient. This is the local step of the classical repeated-root Hamming-weight formula. It does not justify forgetting the scalar labels of a nonuniform weight.

At \(p=5\), \(j=0\), \(h=3\) (so \(m=25\)), the two suffixes with digits \(12\) and \(21\) in base five have \(G(7)^2/m=24\) and \(G(11)^2/m=28\). Hence replacing the transforms by any commutative digit product, even a weighted one that depends only on the multiset of digits, already gives the wrong geometry at a fixed small prime.

## 3. Closed formulas at \(p=5\)

Use a pair \((a,b)\) for the values on \(\{\pm1\}\), \(\{\pm2\}\) respectively. The four base tables in this notation are
\[
       B_0=(4,6),\quad B_1=(10,10),\quad
       B_2=(30,20),\quad B_3=(50,50).
       \tag{5}
\]
For \(j=0\) the fixed sum modulo \(p\) cost is \(c(p-c)\) with \(0\le c<p\): at each fixed integer sum minimize by entries differing by at most one (smoothing two values that differ by at least two decreases their sum of squares), and translate the common quotient away. For \(j=1\) a block with zero zeroth moment can be translated to integer sum zero. A nonzero block then has \(\sum V_b^2\ge2\), and one \(+1,-1\) pair at a suitable nonzero index difference gives any leading \(c\). For \(j=3\), a nonzero moment with all previous zero forces the five distinct residue values, because the vector is the coefficient list of \(c(Z-1)^3\) plus a constant in all slots. Its minimal lift has consecutive integers, of cost \(50\). For \(j=2\), \(\sum V_b^2\) is even in integer sum-zero normalization. It cannot be \(2\), since the first moment of a nonzero two-slot \(+1,-1\) word is nonzero mod \(5\). Equality at \(4\) requires four distinct \(\pm1\) slots, whose two positive and two negative indices have equal sums. Translate these common midpoints to zero; the two pairs are \(\{\pm1\},\{\pm2\}\). Their second moment difference is \(\pm 2\) mod \(5\). For \(c=\pm1\) the minimum is instead \(6\) in \(\sum V_b^2\), attained by \(2,-1,-1\) at indices \(0,1,-1\) and its negative. This proves (5).

All four initial pairs satisfy \(2/3\le a/b\le3/2\), and on this cone the exact digit updates are
\[
 \begin{array}{c|c}
 d&\mathcal T_d(a,b)\\\hline
 0&(a,b)\\
 1&(2\min(a,b),\,2\min(a,b))\\
 2&(2a+b,\,a+2b)\\
 3&(2a+2b,\,2a+2b)\\
 4&(5a,\,5b).
 \end{array}
 \tag{6}
\]
Every update keeps the cone. The digit \(0\) may use one prescribed slot, and two slots cost at least the maximum of the table. For digit \(1\), two opposite slots of least cost suffice with appropriate index difference and one slot is impossible. The digit \(3\) again prescribes all five different residue values, while digit \(4\) (including all lower moments) prescribes \(c\) in all slots. For digit \(2\), minimum support size is three. Every unordered triple of indices in \(\mathbb F_5\) is related to \(\{-1,0,1\}\) by an affine permutation, as can be seen by considering its complementary pair. This preserves the square class of the second moment when lower moments vanish. At these three indices the entries are \(t,-2t,t\) with second moment \(t\), so the minimum with three slots is as in (6). Four or more slots cost at least \(4\min(a,b)\), which is no less than both listed three-slot costs in the cone.

Thus (5)–(6) give the complete closed update for \(G(k)^2/m\); take the smaller coordinate at the end. Equivalently, for an initially unequal pair with sum \(S\) and absolute difference \(D\), before the first odd digit the sum is multiplied by \(3\) at each \(2\), both \(S,D\) by \(5\) at each \(4\), and neither by \(0\). If there is no odd digit the answer is \((S-D)/2\). At the first digit \(1\) or \(3\) the common weight becomes \(S-D\) or \(2S\) respectively, and all subsequent digits simply multiply by \(d+1\).

If \(r=0\), \(L(jm)^2/m\) is the smaller coordinate of \(B_j\). For \(r>0\) (so \(h\ge2\)), the ordinary minima are
\[
 \begin{array}{c|cc}
 j&1\le r\le m/5&r>m/5\\\hline
 0&8&10\\
 1&20&20\\
 2&40&50\\
 3&100&100 .
 \end{array}
 \tag{7}
\]
Indeed the exact weights are at least \(s(B_j)\prod_i(d_i+1)\), by local minimum support. The largest nonzero suffix with product \(2\) is \(m/5\), and at that suffix (6) attains \(2s(B_j)\). Every larger suffix has product at least \(3\). Compare with the next initial block and with \(pR\) as in Theorem 1 to obtain (7).

In particular the greatest squared exact-depth-to-ordinary ratio at \(p=5\) is \(\max(1,m/2)\). For \(m\ge5\) equality occurs exactly at \(k=2m-1,4m-1\) in one period. In blocks \(1\) and \(3\) the numerator is \(10\) or \(50\) times the suffix digit product, giving the claim by (7). For unequal starting blocks \(0,2\), (6) bounds the final minimum by \(5\) or \(25\) times that product because the sum at each step grows by at most \(d+1\). For \(0<r\le m/5\) the digit product is strictly less than \(4m/5\): attaining \(4m/5\) would require all digits \(4\) except one \(3\), which lies above \(m/5\); all larger products up to \(m\) would require all digits \(4\). Hence (7) gives strict inequality \(<m/2\) there. At \(r>m/5\) the ratio is likewise strict unless the product is \(m\); that all-\(4\) suffix retains the original unequal weights, whose minimum is strictly less than their average. At \(r=0\) the ratio is \(1\). This proves the exact maximum.

## 4. Fixed blocks and sufficiently large primes

**Theorem 2.** For each fixed \(j\ge1\), for all sufficiently large primes \(p\) and every \(c\ne0\) in \(\mathbb F_p\), \(B_j(c)=2pj\). Consequently for such primes and all cyclotomic heights and suffixes,
\[
                         G(jm+r)^2=2pj\,m\,\prod_i(d_i+1).
\]
This threshold is uniform in \(c\), not asserted uniform as \(j\) grows. The block \(j=0\) is not included.

As the zeroth moment vanishes, shift any integer lift by a common integer to make its sum zero, without changing the first \(p-1\) moments. Split its positive and negative entries into multisets of indices, of equal total multiplicity \(t\). All power sums through degree \(j-1\) match. If \(t<j<p\), Newton's identities applied at degree \(t\) show that the multisets agree, which is impossible for a nonzero vector because positive and negative indices are disjoint. Thus \(\sum_bV_b^2\ge\sum_b|V_b|\ge2j\), proving the lower cost.

For attainment, two monic degree-\(j\) polynomials with difference \((j-1)!\,c\) and both splitting with distinct roots give disjoint \(j\)-sets with equal earlier power sums. Assign a \(+1\) to roots of the first polynomial, \(-1\) to the other, choosing the order of the constant difference so that the second polynomial is the first plus \((j-1)!\,c\). Newton's identity then gives the \(j\)th power sum difference \(j!\,c\), so the \(j\)th binomial moment difference is \(c\). The squared cost is exactly \(2pj\). For \(j=1\) the polynomials are linear. For each fixed \(j\ge2\), use [Andrade–Bary-Soroker–Rudnick, Theorem 1.4](https://arxiv.org/abs/1407.2076) with the two shifts \(0,(j-1)!\,c\) and both cycle patterns all linear. Its main term for the fraction of monic polynomials is \(1/(j!)^2\), with an \(O_j(p^{-1/2})\) error uniform in the nonzero shift. Those with repeated roots in either polynomial contribute only \(O_j(p^{-1})\), by the discriminant bound. Thus such a square-free pair exists for every nonzero \(c\) once \(p\) is sufficiently large depending only on \(j\). This proves the base profile and hence the digit-product formula.

## 5. Scope

The previous [binary, ternary and top-block calculation](ramified-local-generator-minima.md) uses the same trace blocks and the Hamming weight-retention theorem. The new step is keeping the **scalar-resolved** costs under the repeated-root recursion; deleting them is demonstrably false at \(p=5\). The large-prime simplification uses an existing shifted polynomial distribution theorem for attainment, not a new Chebotarev statement. The results say nothing about whether every minimizing element generates the ideal globally, ordinary shortest vectors in arbitrary lattices, or comparisons between real encryption systems. In particular they do not change the assumptions of a Ring-LWE security reduction.

The verifier independently enumerates small trace residue spaces, replays both scalar profiles and digit steps, and tests the quinary formulas and large-prime attainment examples on small instances. The general conclusions are proved above.
