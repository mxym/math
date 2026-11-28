# Exact Shannon comparisons and succinct products of powers

Approximate entropy evaluation and exact entropy ordering are different arithmetic tasks. For explicit rational probability vectors, the latter is exactly equivalent to comparison of products of powers with binary exponents. This remains true for one entropy compared to a rational number of **bits**, and for two marginal entropies of one dyadic law whose joint support is a disjoint union of stars. In contrast, equality and exact rational dependencies among these entropy values can be computed in polynomial time.

## 1. Problems and results

Use base-two Shannon entropy throughout. An explicit law is a finite list of nonnegative rational probabilities summing to one; zero entries may be ignored. A PoE comparison asks for the sign of
\[
                     L=\sum_{i=1}^t b_i\log_2 a_i ,
\]
where \(a_i\) are explicitly represented positive integers and \(b_i\) are signed integers, all binary encoded. This is the order of \(\prod_i a_i^{b_i}\) relative to 1, without expanding the potentially enormous powers. Bases equal to one, zero exponents and empty products are allowed.

The following order predicates are mutually reducible by deterministic polynomial-time many-one reductions, for either the strict or the weak order, and the constructions preserve all three signs:

1. PoE comparison.
2. Comparing the entropies of two explicit rational laws.
3. Comparing one explicit rational entropy (in bits) with an input nonnegative rational threshold.
4. Comparing two marginal entropies of one explicit joint law whose atom probabilities have a common dyadic denominator, and whose bipartite support graph is a disjoint union of stars and isolated edges. Each support atom has one of the left labels and one of the right labels, with no multiplicity on a support edge.

For the simple lattice consisting of the identity and constant labels with constant-label rank one, the event that the optimal pointwise Shannon disclosure at a given rational **bit** budget costs zero is predicate 3 with weak order. The result does not claim hardness for a nonzero rational threshold in nats. The equivalence also does not resolve the general PoE-order problem.

There is a deterministic polynomial-bit algorithm to produce a basis of the rational dependency space among any explicitly given finite list of rational-law entropies and rational numbers of bits, including projected entropies. In particular all equality versions of the above problems are in P. After this basis is computed, exact nonzero order is the remaining issue; no equality testing of exponentially large expanded integers is needed. Section 6 also classifies rational entropies for rational, dyadic, and binary laws and gives a bit-efficient exact realization on every fixed positive compact interval.

## 2. From explicit entropy to products of powers

For a law \(p=(m_j/D)_j\) with positive integer masses and \(\sum_j m_j=D\), one has
\[
      D H(p)=D\log_2 D-\sum_j m_j\log_2 m_j.                           \tag{1}
\]
A common denominator \(D\) can be taken as the product of all written denominators; its bit length is at most their total bit length. The list of coefficients in (1) is explicit and binary encoded. A rational threshold \(u/v\) is an extra term \((u/v)\log_2 2\). Clearing all rational coefficients by positive common denominators turns the sign of a difference, an arbitrary rational linear combination, or a comparison to the threshold into a single PoE sign. Marginals are obtained by exact summation. This proves the forward reductions, and handles equalities before any need for an order algorithm.

## 3. From products of powers to a single entropy and a rational threshold

Drop all zero or unit contributions. If none remain, choose a one-atom law and zero threshold. Otherwise let
\[
                  C=2\prod_i a_i,\qquad
                  \sigma=C/2^K,
\]
where \(K\) is chosen large enough that \(2^K>C\sum_i|b_i|\), and that every integer \(C|b_i|a_i\) has bit length at most \(K\). Choose, for example, two more than the maximum of the bit lengths appearing in these conditions. The product \(C\) and the power of two written in binary have polynomial bit lengths even if the original powers would not.

For a positive coefficient \(b_i>0\), take one probability atom
\[
                         \frac{2^j}{2^K a_i}
\]
for each set bit \(j\) of \(C b_i a_i\). Its logarithm of reciprocal is \(K-j+\log_2 a_i\), and the total of these atoms is \(\sigma b_i\). For a negative coefficient \(b_i<0\), take one probability atom
\[
                         \frac{a_i2^j}{2^K}
\]
for each set bit \(j\) of \(C |b_i|/a_i\), an integer because \(a_i\mid C\). Its logarithm of reciprocal is \(K-j-\log_2 a_i\), and the total is \(\sigma|b_i|\). The probabilities are positive, and every group has total less than one. Complete the distribution by writing the positive integer \(2^K-C\sum_i|b_i|\) in binary and adding one atom \(2^j/2^K\) for each set bit.

Let \(t_0=\sum_{\rm atoms} p_{\rm atom}(K-j)\), using the shift \(j\) of each atom in its displayed construction. Every \(j\le K\), so \(t_0\ge0\). This is an explicit rational using ordinary exact arithmetic on polynomially many polynomial-bit entries. The entropy satisfies the **exact** identity
\[
                             H(p)-t_0=\sigma L .                     \tag{2}
\]
The number of atoms is polynomial in the binary input lengths. No approximation enters the reduction. Its use of bits is essential to the written rational threshold: in nats the corresponding threshold would be \(t_0\log 2\), not ordinarily rational. Equation (2) also handles ties, not just nonzero signs.

## 4. A common dyadic source on a support of stars

Write the binary expansion of \(a>1\) as \(a=\sum_{j\in J_a}2^j\) and let \(P_a\) be the distribution with masses \(2^j/a\) for \(j\in J_a\). Directly from entropy of that distribution,
\[
          \log_2 a=H(P_a)+\beta_a,\qquad
          \beta_a=\frac{\sum_{j\in J_a}j2^j}{a}.                      \tag{3}
\]
There are only as many masses as set bits. This is the usual entropy decomposition of a uniform law on \(a\) elements by block sizes powers of two, but it does not enumerate those \(a\) elements.

Again let \(C=2\prod_i a_i\), and put \(d=C\sum_i b_i\beta_{a_i}\), a signed *even integer*, since \(C/a_i\) is even. Choose \(W=2^K>C\sum_i |b_i|+|d|+4\). Make one distinct mixture class for each nonzero term, of probability \(C|b_i|/W\). In that class one label is constant, and the other is split according to \(P_{a_i}\): split the first marginal if \(b_i>0\), the second if \(b_i<0\). Include the mixture-class identifier in both labels, so all classes have disjoint left and right label sets. Each affected joint atom has numerator \((C/a_i)|b_i|2^j\) over \(W\); these are positive integers. If \(d\ne0\), add one other class of probability \(|d|/W\) in which the first label, for \(d>0\), or second label, for \(d<0\), is split into two equal parts. Evenness gives integer numerators here too. Add two neutral classes, each of mass \(2/W\), with a fair split in the first label in one class and in the second in the other. They cancel in the entropy difference, but guarantee that the two marginal partitions are properly distinct from the joint and common partitions even for a one-sided or empty PoE input. The remaining mass \(1-(C\sum_i|b_i|+|d|+4)/W\) is positive and placed in a class with both labels constant.

The support within every class is a star, and the class identifier gives disjoint components. The class entropy cancels between the two marginals. Since a fair split has entropy one bit, the exact difference is
\[
 H(\pi_1 X)-H(\pi_2 X)
       =\frac{C}{W}\sum_i b_i H(P_{a_i})+\frac dW
       =\frac{C}{W}\,L .                                               \tag{4}
\]
Thus this highly restricted coupling already gives the general order problem. Its integer numerator bit lengths, common dyadic denominator, and explicit support size are polynomial. Equivalently, the coarser common class label and the two projections define a four-element lattice of labels, with bottom distinguishing every star edge and join giving the class label; no search over complicated joint support is needed. This does not assert that these two particular labels are ever the only active minimizers of every entropy-cap problem.

As an optional closeness restriction for predicate 2, two laws can be relabelled on one common finite alphabet and then given an additional common atom of mass \(1-2^{-B}\), with each original probability scaled by \(2^{-B}\). Their entropy difference is scaled by exactly the positive factor \(2^{-B}\), and total variation is at most \(2^{-B}\); appending zeros as needed changes no entropy. This holds for any fixed \(B\), or with bit complexity polynomial in the numerical precision budget \(B\).

## 5. Equality and all rational relations

Collect all positive integer bases used in (1) for the listed values, together with 2 for any rational-bit constants. Refine them to pairwise coprime integer bases \(g_1,\dots,g_s>1\), maintaining the nonnegative integer exponent vector of every original base. This is possible without prime factorization. For completeness, remove duplicates and ones; if two distinct current bases \(x,y\) have \(g=\gcd(x,y)>1\), replace them by the nonunit members of \(g,x/g,y/g\) and merge duplicates. Each replacement rewrites exponents by additions. The potential sum of the base-two logarithms of the current bases decreases by at least \(\log_2 g\ge1\), before the extra savings from merging duplicates or discarding ones. It starts at most the total input bit length. Each updated integer base has polynomial bit length, and exponents representing an original positive integer \(a\) never exceed \(\log_2 a\), because all remaining bases are at least two. Thus this is a polynomial-time gcd refinement. It is standard arithmetic, not a new integer-factorization algorithm.

The real numbers \(\log_2 g_j\) are linearly independent over \(\mathbb Q\). Any rational relation clears to integer powers with product one; because the \(g_j\) have disjoint prime supports, all integer coefficients must vanish. It follows that the rational matrix of coefficients obtained from (1) on these bases preserves all and only rational entropy relations. Computing its rational kernel gives a basis of the full dependency space with polynomial bit complexity. Dependence on implicit common denominators is only through their bit lengths and polynomial-size matrices. Arbitrary signs continue to concern the ordered logarithms themselves, not just that rational coordinate matrix.

This also explains the algorithmic boundary inherited from known PoE comparison results. With a bounded number of distinct supplied bases, or when the refined common basis has bounded size, existing lower bounds on linear forms in logarithms give polynomial-time exact order. The usual Lang–Waldschmidt or Baker-refined ABC assumptions giving general PoE comparison in polynomial time would imply the same for the general explicit entropy predicates. No such assumption is needed for equations (1)–(4) or for equality. In contrast, ordinary additive entropy approximation in a requested number of bits is already elementary and says nothing about exact sign at an unspecified, potentially extremely small gap.

## 6. Exactly which rational bit entropies occur?

There is a second consequence of the same log-cancellation construction. **Every nonnegative rational number is exactly the entropy in bits of a finite rational law.** For any fixed interval \([a,b]\) with \(0<a\le b<\infty\), these laws can be produced explicitly in deterministic polynomial time in the bit length of a rational input \(\alpha\in[a,b]\), with \(O_{a,b}(B)\) atoms each of \(O_{a,b}(B)\) bits, where \(B\) is that length. For unrestricted \(\alpha>0\) the construction below is polynomial in \(B,\ 2^{\lceil\alpha\rceil},\ 1/\min(1,\alpha)\); it does not assert a bit-polynomial bound over all \(\alpha\). A support of size at least \(2^\alpha\) is required in general.

This statement uses arbitrary rational probabilities, not only dyadic probabilities. With dyadic probabilities, the set of rational entropy values is
\[
 \{0\}\ \cup\ \{\,2-2^{-j}:j=0,1,2,\ldots\,\}\
           \cup\ \bigl(\mathbb Z[1/2]\cap[2,\infty)\bigr).            \tag{5}
\]
With only two nonzero rational probabilities, the only rational entropy value is one bit (and a one-atom law gives zero).

### 6.1. Dyadic rational entropy and fair trees

If a law has denominator \(2^M\), (1) shows that the coefficient of each odd prime logarithm is nonpositive, and is strictly negative if any numerator contains that prime. Independence over \(\mathbb Q\) of the logarithms of distinct primes gives: the entropy can be rational in bits only if each nonzero probability is itself a power of \(1/2\), including \(1\). Conversely such probabilities give a dyadic rational entropy. They are the leaf masses of a finite full binary tree with fair splits: order the depths derived from the masses and successively choose disjoint binary intervals of those lengths, possible by the sum-one condition (at a given depth all previously assigned larger intervals occupy whole units of the current depth). Because all chosen intervals fill the whole space, the occupied-prefix tree has no one-child node. The entropy is the expected leaf depth.

At any nontrivial root the entropy is \(1+(x+y)/2\) for its two subtree entropies \(x,y\). Any nontrivial subtree has entropy at least 1. Thus below 2, at most one child at every nonterminal step can be nontrivial, until both are leaves; this gives exactly \(2-2^{-j}\). Conversely, let a dyadic rational \(t\in[j,j+1]\) for an integer \(j\ge2\). If \(t\) is an integer, a complete tree suffices. Otherwise set \(x=j-2\) when \(t\le j+1/2\) and \(x=j-1\) otherwise. Take the other subtree entropy \(y=2t-2-x\), which lies in \([j,j+1]\) and has one fewer binary fractional bit. Construct the \(x\)-subtree as a complete tree. Recursing on \(y\) takes at most the number of fractional bits and gives \(t\) with \(O((1+\operatorname{bits}(t))2^j)\) leaves, with maximum depth at most \(O(\operatorname{bits}(t)+j)\). This proves (5). For a binary rational law of masses \(m/D,(D-m)/D\) in lowest common terms, \(\gcd(m,D)=1\). An odd prime dividing \(D\) divides neither numerator, and hence has a positive coefficient in (1), precluding a rational entropy. Thus \(D\) is a power of two, and two nonzero powers of \(1/2\) can sum to one only when both are \(1/2\).

### 6.2. A rational seed with controlled denominator and arbitrarily small entropy

Fix \(\alpha>0\) rational, and let \(d\) be the odd part of its denominator. Pick \(\epsilon=2^{-u}\) with \(u\ge4\) so small that
\[
                          2\epsilon(u+4)\le\alpha/2 .               \tag{6}
\]
One can choose the smallest such integer \(u\) by rational comparisons. For \(k\) with \(2^k\epsilon\ge4d\), choose an odd multiple \(D\) of \(d\) so that
\[
                       p_0=D/2^k\in[1-2\epsilon,1-\epsilon].
\]
The odd multiples have spacing \(2d\), so this is possible by integer division. Choose \(k\) minimal at or above the indicated inequality. Let \(L=2^u\) and \(\theta=p_0/L\), and put \(\rho=1-p_0-\theta\ge0\). Take \(M\ge k+u\) and at least the two-valuation of the denominator of \(\alpha\). Make a law with one atom \(p_0\), a block of total mass \(\theta\) whose atom probabilities are
\[
                    2^j/(2^M D^L)\quad
      \text{for the set bits \(j\) of }\ \theta\,2^M D^L ,
\]
and a filling block of mass \(\rho\) consisting of \(2^j/2^M\) for the set bits of \(\rho 2^M\). Both bit arguments are integers. The dominant atom's contribution proportional to \(\log_2 D\) is \(-p_0\log_2 D\). The \(\theta\)-block contributes \(+\theta L\log_2 D=+p_0\log_2 D\), and the filling block has no such term. Thus the seed entropy \(H_0\) is an explicit rational with denominator dividing \(2^M D^L\), using the integer coefficients of \(\log_2 2=1\). This identity holds even without factoring \(D\).

For any integer, the distribution formed by normalizing its set-bit powers of two has entropy at most two bits. To see this, index the positive weights by decreasing order \(j=0,1,\ldots\); the \(j+t\)-th weight is at most \(2^{-t}\) times the \(j\)-th. Therefore the index tail at \(t\) is at most \(2^{-t}\), its mean at most 1, and its cross entropy with the geometric law of weights \(2^{-j-1}\) at most 2. Nonnegativity of divergence gives the entropy bound. Applying it to both non-dominant blocks and first specifying which block occurs shows that
\[
                      H_0\le h_2(1-p_0)+3(1-p_0)
                          \le h_2(2\epsilon)+6\epsilon
                          \le 2\epsilon(u+4)\le\alpha/2 .
\]
The penultimate bound follows from \(-(1-x)\log_2(1-x)\le x/\log 2\le 2x\) for \(0\le x<1\). The function \(h_2\) increases up to \(1/2\), which covers this range.

Choose the largest probability \(w\) in the \(\theta\)-block. It is at least \(\theta/2\) by the leading binary bit, hence \(w\in[\epsilon/4,\epsilon]\). Its numerator over \(2^M D^L\) is a power of two. Because the denominator of \(\alpha\) divides \(2^M D^L\), the difference of entropies scaled by this atom mass,
\[
                                t=\frac{\alpha-H_0}{w},
\]
is a dyadic rational. It is at least 2 by (6) and the upper bound \(w\le\epsilon\). Split just this atom proportionally to a fair-tree law of exact entropy \(t\) from Section 6.1. The chain rule for this refinement gives \(H_0+wt=\alpha\) exactly, and all resulting probabilities are rational. Entropy zero is realized by one atom.

For \(\alpha\) in a fixed positive compact interval, fix one sufficiently small \(\epsilon\) for the whole interval (or use the specified adaptive rule). Then \(L=O_{a,b}(1)\), \(k,M=O_{a,b}(B)\) with the least choices, and \(D^L\) has \(O_{a,b}(B)\) bits. The two bit expansions contribute \(O_{a,b}(B)\) atoms. The target \(t\le4\alpha/\epsilon\) is bounded and has \(O_{a,b}(B)\) fractional bits, so the refinement has the same linear bounds for atom count and individual bit lengths. All operations are on explicitly represented integers and rationals and are polynomial in \(B\).

For \(\alpha<1\) the minimal \(u\) in (6) is \(O(1+\log(1/\alpha))\). If \(u>4\) its predecessor fails (6), giving \(\alpha/\epsilon<8(u+3)\), so \(t=O(1+u)\) and the tree size and \(L=2^u\) are polynomial in \(1/\alpha\) and \(B\). If \(u=4\) or \(\alpha\ge1\), \(t=O(1+\alpha)\) or \(O(1+u)\) by the same cases, giving the stated more general bound. The estimates concern construction, not minimization of alphabet size. None of the exact rational-bit assertions contradicts the obstruction for a nonzero rational number of nats: \(2^r\) with rational \(r\) can be algebraic, but \(e^r\) with nonzero rational \(r\) cannot.

## 7. Scope

The inputs are actual rational probability lists, not sampling circuits. The known promise problem of comparing substantially separated entropies of efficiently samplable, succinct laws is different. We give exact log-linear representability and a bit-model equivalence in both directions, not a new general algorithm for ordering PoE integers, a separation of complexity classes, or a statement about any real information system.
