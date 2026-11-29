# Connected count fibres give identifiable trace bursts

## 1. The represented law

Let A be a finite alphabet and let I be a symmetric irreflexive subset of A×A. The trace monoid M=A*/(ab=ba for (a,b)∈I), with unit 1, describes finite strings in which designated letters may exchange order. Use the undirected dependence graph with an edge between distinct letters that do not commute. Equal letters are always treated as dependent in occurrence orders. Write π(w)∈N^A for the count vector of a trace, |w| for its total size, and M_α for the count fibre.

We consider the normalized polynomial version of a concatenation law:
\[
 P=\prod_{i=1}^{r}(1+q_i U_i),\qquad
 q_i>0,\qquad U_i\geq 0,\quad \varepsilon(U_i)=1,\quad
 \operatorname{supp}U_i\subseteq M_{\alpha_i},\quad |\alpha_i|>0 .
 \tag{1}
\]
Here ε is coefficient sum, and each active mask A_i={a:α_{i,a}>0} must induce a **connected** subgraph of the dependence graph. A singleton is connected. Thus one experiment chooses independently whether each optional burst is used, with probability q_i/(1+q_i); if used it emits a random trace, possibly with arbitrarily correlated internal ordering. The true probability law is P/ε(P), and dividing it by its positive empty probability recovers P. The empty product is allowed. No restriction is made on the intersection of distinct active masks or on the ambient graph.

**Theorem.** Over the reals the positive representation (1), if it exists, is unique up to interchanges of adjacent commuting factors. More precisely, each U_i is a power of a unique primitive probability tensor u_i, and two factors commute exactly when their primitives agree or their active masks consist of disjoint, mutually independent letters. If the input is a fully enumerated trace law over a specified real number field K in the usual exact representation, (1) can be recognized and recovered in deterministic polynomial bit complexity in the input size. The conditional laws U_i have coefficients in K; odds are returned by individual exact algebraic descriptions, not by constructing a splitting field.

The theorem differs from fixed-total-length emission: that condition alone, in a mixed graph, permits ambiguity [Graph]. Every direction here has fixed counts before taking any order projection. The degree bound in the algorithm is numerical maximum listed word length, not the bit length of a binary upper bound and not a compressed circuit input.

## 2. Count cuts and graded prefix algebra

For a word representative w put an occurrence vertex at each position, with its letter as label. Order occurrences by the transitive closure of the order on dependent pairs of letters, including equal letters. This labelled poset is unchanged up to its unique label-occurrence correspondence by adjacent independent swaps. Conversely all linear extensions of a finite poset are connected by adjacent interchanges of incomparable vertices (move the next desired minimal vertex left and induct). These swaps are independent here. Hence the poset determines the trace. In particular it can be constructed in polynomial time from a word; a lexicographically first topological sort is a canonical word. This is the standard heap/dependent-projection description [CP,Duboc].

A factorization w=xy with π(x)=α makes the prefix occurrences a down-set. It is necessarily the first α_a occurrences of each letter a, since occurrences of a are ordered. Conversely if this collection exists and is a down-set, a linear extension starting with it gives the factorization. Both x and y are unique as traces, and the test and computation are polynomial in |w| and |A|. Taking the complementary suffix does not require a new choice of ordering. In particular the linear product
\[
 K[M_\alpha]\otimes K[M_\beta]\longrightarrow K[M_{\alpha+\beta}]
 \tag{2}
\]
is injective even though it is typically not onto. Three-slot products with prescribed grades are injective by two cuts. Multiplication by a fixed trace is injective on arbitrary traces, by taking grades separately and then using (2). Multiplication of two nonzero homogeneous elements is nonzero, even with signed coefficients. More generally the whole trace algebra is a domain: compare multidegrees in the additive order by total size and then lexicographically; the highest grade of a product comes from its two highest components and is nonzero by (2).

Suppose AX=BY≠0 with all four terms homogeneous, π(A)=α, π(B)=β and α≤β in every coordinate. Every supported product term has both cuts, because within either prescribed split there is no cancellation among distinct pairs. Its α prefix ideal is contained in its β prefix ideal. For every supported term of B and Y this forces the B term to admit the α-cut. For every supported term of A and X it forces the X term to admit the (β−α)-cut. (A smaller-prefix cut in a larger-prefix ideal, or its complement within that ideal, is again an ideal in the indicated restricted heap.) Compare the three slots of size α, β−α and the remaining grade. Project slot one modulo span(A). The result for the B-split tensor, tensored with the nonzero Y, must vanish. Thus
\[
                            B=A C
 \tag{3}
\]
with C homogeneous of grade β−α. In equal grade C is a scalar. If A and B are nonnegative and both normalized, then C is normalized and nonnegative: isolate the row of (2) at any positive coefficient of A and then apply ε.

Fix a ray of count vectors that are positive integer multiples of one nonzero integer vector with relatively prime coordinates on its active mask. Normalized probability tensors on this ray, together with 1, form a free multiplicative monoid on the tensors that are indecomposable *on the ray*. Indeed each decomposes by decreasing grade; in comparing two decompositions into indecomposables (3) precludes a strictly longer first factor on either side, and equal grade gives equality by normalization. Cancel and induct. A tensor on the ray is called *primitive* if it is not a proper positive integral power, not if it is indecomposable. The two notions differ in a free monoid. The abstract word of ray-indecomposables has a unique primitive root. Two words in a free monoid commute exactly when they are powers of the same primitive word, as follows by removing the shorter common prefix in a commuting equality and inducting; uniqueness follows because two roots of the same word generate the same infinite periodic word, in which both of their concatenations in either order are the common prefix of that length. The two roots therefore commute, and if both are primitive they must agree. Any normalized homogeneous power representation of a tensor necessarily has its root on the same count ray.

A separate consequence, used for inhomogeneous polynomials, is:
\[
 \left.
 \begin{gathered}
 (1+A)X=(1+B)Y\ne0,\\
 A,B\ne0\text{ homogeneous on the same positive count ray}
 \end{gathered}\right\}
 \ \Longrightarrow\ AB=BA .
 \tag{4}
\]
The cofactors need not be homogeneous or positive. Comparing highest grades and using (3), either A and B are proportional or, exchanging the roles if needed, B=AC with C of strictly smaller positive grade on the same ray. The equality rearranges to (1+A)(X-CY)=(1-C)Y≠0. Induction on |π(A)|+|π(B)| makes A and -C commute, which proves (4). This argument works over any extension of K.

## 3. A positive common multiple imposes dependence connectivity

Let u,v be normalized multihomogeneous probability tensors and let F,G be nonconstant scalar polynomials with F(0)=G(0)=1. Suppose they are beginning divisors of the same nonzero **nonnegative** Q:
\[
                             Q=F(u)X=G(v)Y .
 \tag{5}
\]
There is no sign assumption on X,Y or on F,G. Over an algebraic closure, choose any normalized linear factor in F and G, giving beginning divisors 1+cu and 1+dv with c,d≠0. For a dependent distinct pair a,b erase every other letter. This defines a homomorphism into the ordinary free word algebra on a,b. The projected Q is nonzero by nonnegativity. If both u and v have positive projected length, the corresponding binomials satisfy the free-word version of (4) graded by length. In the free-word version (3) is the ordinary tensor splitting after a prescribed number of letters, and the proof of (4) then applies without requiring a count-ray match [Free, §2]. In particular the two projected probability tensors commute and are powers of one primitive normalized homogeneous tensor in the free word algebra.

These projected powers have fixed count vectors. Their primitive must also have fixed counts: any trace in its support contributes its entire repeated power with positive coefficient and hence has its count multiplied by the same power exponent. It follows that for every dependent pair
\[
                             \alpha_a\beta_b-\alpha_b\beta_a=0 ,
 \tag{6}
\]
where α=π(u), β=π(v). If one projected length is zero the same equation holds directly. For each a in the union of the active masks the pair (α_a,β_a) is not (0,0). Thus connectedness of that union transports a common projective ratio [α_a:β_a] along edges, allowing zero coordinates temporarily. Since α and β are both nonzero, the ratio is finite and positive, and α,β lie on the same positive count ray. Now apply (4) in the original trace algebra to 1+cu and 1+dv. If u and v are primitive, they must agree.

For any two individually connected masks, either their union is connected or they are disjoint and there is no edge joining them. The latter means that all traces on the two masks commute. This proves the following alternative: a positive common multiple as in (5) with allowed primitive beginning directions entails **the same primitive or entirely independent masks**. Conversely those two cases give commuting scalar polynomials and hence a common multiple. The stated precise commutation rule for the factors of (1) follows: if they commute, their positive product is a common multiple, so apply the alternative to their primitives and evaluated binomials. The use of nonnegative Q before projection is essential; neither arbitrary signed projection nor comparability for arbitrary count cuts is assumed.

## 4. A greatest beginning divisor along a direction

Fix one normalized multihomogeneous tensor u of positive grade α and a supported trace w_0 with coefficient b>0. Define C on traces by removing a prefix w_0, if present, and dividing its resulting coefficient by b; send the other traces to zero. The fixed-grade cut shows C(uQ)=Q for every Q: no other term of u can supply the prefix w_0, regardless of the grade of the suffix. Kernel basis elements are traces not admitting w_0 as a prefix. For a polynomial Q, put
\[
 R_j=C^jQ-uC^{j+1}Q,\qquad
 Q=\sum_{j\ge0} u^j R_j,\qquad
 Q_z(T)=\sum_{j\ge0}[z]R_j\,T^j
 \quad (z\in\text{the kernel basis}).
 \tag{7}
\]
The middle equality telescopes, R_j lies in the kernel, and it is the unique such finite decomposition, seen by applying C and removing the leading u term repeatedly. Left multiplication by an evaluated scalar polynomial H(u) multiplies every kernel coordinate Q_z(T) by H(T). Conversely divisibility of all coordinates by H gives a polynomial right cofactor in (7). For Q with empty coefficient 1, the empty coordinate has constant coefficient 1. The ordinary gcd of all nonzero coordinates, normalized at T=0, is consequently the greatest scalar beginning divisor along u; write it D_u(Q)(T).

If every letter of a trace w is independent of, and different from, every letter in the mask of u, adding w at the beginning cannot change whether w_0 is a prefix: the selected occurrences have only labels in the mask of u, and no new vertex of w can precede one of those occurrences in the heap. A chain from a new vertex to a selected occurrence would have to pass through an unselected suffix occurrence before its first selected occurrence and would already violate the prefix property in the original heap. Equivalently, dependent-pair projections with a letter in the mask have no new w letters, and projections involving only outside letters have no selected prefix. Thus
\[
                           C(wQ)=wC(Q).
\]
In particular for any polynomial H supported on letters mutually independent of u's mask, C commutes with left multiplication by H, and so does each R_j, because u and H commute. For H≠0 the common linear map R↦HR on the kernel is injective by the domain property. The span in K[T] of the scalar coordinate polynomials is unchanged: one inclusion follows by applying its matrix; the reverse follows by a linear left inverse on the finite-dimensional span of the finitely many relevant kernel vectors. Therefore
\[
                        D_u(HQ)=D_u(Q)
 \tag{8}
\]
when H and Q have empty coefficient 1 and H uses only these independent letters. This equality needs injectivity, not surjectivity of multiplication by H.

For an actual product (1) scan from left to right. On meeting a factor of primitive u, multiply the gcd by its scalar binomial, by (7). On meeting a factor independent of u's mask, skip it by (8). On meeting a different primitive with connected union with u, stop: (5)–(6) preclude any further nonconstant scalar divisor on u of this positive remainder. If the end is reached the empty remainder has gcd 1. Consequently D_u extracts **exactly** all u-factors before the first dependent, different-primitive barrier. These factors can be interchanged past the independent ones and placed first. This conclusion holds for each allowed primitive u, including candidates not known to occur.

Positive scalar binomials 1+qT^j have unique multisets of steps and odds in a scalar product that admits them. To see this, cancel common factors in two purported products. The first positive-angle zero of a factor of largest remaining step j is q^{-1/j}exp(iπ/j). A smaller positive step cannot vanish there, while a factor of equal step does so only with the same q. This contradicts cancellation of common factors. Now compare two positive representations of P. Take a first primitive of one and form D_u(P) in the common coefficient field. Its scalar binomial factors agree in each representation by uniqueness, and in each they can be moved to the front. Cancel this common beginning block by the domain property and induct. If one side is exhausted, the other must be exhausted as well, since every nonempty positive product has positive-degree terms. This proves the real uniqueness assertion of §1.

## 5. Deterministic recognition from an explicit law

Use the specified real embedding of K and canonical traces to normalize the law, merge repeated trace entries and discard zeros. Reject negative coefficients or a zero empty coefficient (also reject if a purported probability law is not normalized). Let N be the number of listed nonzero traces and L their largest length. Numerical L is bounded by the input size. If P=1 return the empty product.

**Scalar annotations.** Send every letter to Z. This gives a fixed dense scalar length polynomial of degree at most L. Run the deterministic numerical-degree scalar algorithm for positive binomials [Scalar; Tag, §3] to find each (length,odds), with repeats and odds described by their irreducible polynomials and real root indices. In a valid product this is precisely the original multiset. Choose a distinct small rational prime p_a for each letter, such that all untagged odds are units at every place above it. For this, clear denominators in the norm to Q of each monic irreducible odds polynomial over K and exclude all prime divisors of its leading and constant coefficients. The number of excluded primes is bounded by the total bit length, so no integer factoring is needed: sieve enough initial primes of polynomial numerical size and use division. At a prime outside the exclusion set, a root of positive p-adic valuation would leave the constant term the unique smallest term, and a negative valuation would leave the leading one, which proves the unit claim.

Send letter a to p_a Z and apply the same scalar routine again. For pair (length,Q) obtained from this tagged polynomial and monic minimal polynomial m_Q over K of degree d, define
\[
 t=\prod_a p_a^{\alpha_a},\qquad
 \alpha_a=\frac{\operatorname{ord}_{p_a}\operatorname{Norm}_{K/\mathbb Q}
                    ((-1)^d m_Q(0))}{d[K:\mathbb Q]} .
 \tag{9}
\]
In (1) each U_i has total mass one on one count fibre, so Q=q_i t, and K(Q)=K(q_i). The unit claim and norm multiplicativity prove (9). Require nonnegative integral α of the tagged length, q=Q/t matching the untagged multiset, and connected nonempty active masks. Failures legitimately rule out (1). This necessary screening is not claimed sufficient. It works with repeats, without factoring numerically large ordinary integers or forming an odds compositum. The degree and heights of tagged coefficients are polynomial since |α|≤L.

**Candidate tensors.** Keep the original annotation list. Its α_i/j for 1≤j≤L, when integral and nonzero, are all possible primitive count vectors, since a true U_i is a power of one. The list is polynomial in size. At a current nonempty residual law Q, examine the highest total length. In any valid residual there is precisely one count grade γ of that length, since all the top factors are multihomogeneous and their full product is nonzero. Reject if two top grades occur. For each possible primitive grade α≤γ, require all supported top traces to admit the α-cut and flatten into prefix rows and suffix columns by (2), with missing entries zero. If its rank is one, the normalized prefix marginal is a possible first tensor u of that grade. In a valid representation, for any primitive type that can be moved to the front, its top tensor has that split and gives precisely u. Conversely all accepted candidates are positive, normalized and homogeneous, and their masks are connected. Test primitivity by all proper integer power exponents dividing the entries of α: cut u at the putative root count, test rank one, normalize its prefix, and compare the resulting normalized power with u. Work with at most N nonzero terms at each trial power; positive powers have nondecreasing support cardinality, since multiplying by one fixed supported trace injects the preceding support. If the cap is exceeded the test for equality fails. This search detects all proper powers by (2) and normalized marginals.

For each primitive candidate compute the coordinates in (7) by cutting w_0 and take the polynomial gcd. Each contraction C^jQ has at most N terms; each R_j at most N+N|supp u|; there are at most L+1 relevant j. The actual linear algebra concerns only rows, columns, or traces encountered, not the potentially much larger whole count fibres. For a valid Q at least one candidate has nonconstant gcd, from a genuine first factor. Choose any such candidate. If no candidate works reject, unless Q=1. In the valid case §4 proves that the chosen D_u(T), denoted F(T), is exactly the block of matching scalar factors that can be moved to the front. In particular there is no branching or backtracking.

**Remove and check.** Test F for positive scalar binomial representability; if necessary reject. Recover every block factor as 1+q u^j from its scalar roots and power steps. Build F(u) over K using positive powers, with the support cap N, and require every term to belong to the support of Q. The cap is safe in a valid case: F has positive highest coefficient, u powers have nondecreasing support size, and the true positive quotient has constant coefficient 1, so the support of F(u) is contained in that of Q. Remove F(u) by the coefficient recurrence in increasing total length, using its constant coefficient 1. At a given length subtract the product contributions from already computed smaller-degree quotient pieces and demand nonnegative coefficients and support contained in Q. Even on invalid input each previous accepted piece is sparse; each next product costs at most polynomially many operations on explicit words. Check the resulting equality up through length L (and compare the full sparse product to Q to rule out tails beyond L). Any true quotient has these properties. Every successful step reduces maximum length by |α| deg F, since the highest-length term of a product is nonzero. After at most L steps, success means the residual is 1 and the returned factors multiply to P. One may additionally compare recovered count and odds annotations with the original length and tagged multisets; this is automatic for a verified product.

**Bit bounds and field descent.** Before any odds routine is applied, the input field uses a rational power basis with defining polynomial and isolating real data. Arithmetic and sign checks use the ordinary exact number-field algorithms. Primitive tensor coefficients at every successful prefix can be bounded uniformly by the original highest law, not by an iterated height estimate. Indeed write P=A_0 Q for the product already removed and let θ be the sum of its top grades. After initial top-grade screening, the highest part of P has a unique count grade and factors as the product of the top of A_0 and that of Q, in the prescribed (θ,γ) split. If the proposed first cut at α succeeds, top P splits into three slots with counts θ,α,γ−α. For any supported original top trace take its unique outside pair of traces across those cuts. The middle fibre coefficients of P at these fixed outside traces, normalized by their sum, give exactly u. This is just a slice of the original coefficient list, using injectivity in (2). It has bounded height and shows K-descent of all genuine factors' conditional laws, even if only real representability was assumed. The same applies to candidates along any previously verified prefix of an eventually rejected input.

For any candidate gcd F, its exact divisibility from (7) implies that F(Z^{|α|}) divides the length polynomial of Q and hence the fixed original length polynomial. All such normalized divisors of a dense bounded-degree number-field polynomial have polynomial height, by standard dense factor bounds. Thus no recursive height growth is needed for these scalar coefficients. A current quotient is obtained to degree L by multiplying P by the truncated inverse series of previously removed F(u), in reverse order on the left. These inverse series use only products of at most L nonconstant homogeneous pieces of the normalized factors; all such pieces before inversion were built by at most L multiplications from uniformly bounded-height coefficients. Explicit sparse powers and the truncation products have common denominators and numerator sizes of polynomial bit length: after clearing the denominators of all the polynomially many bounded-height coefficients in a common integral power basis, each term uses only polynomially many of them, and the logarithm of the number of expansion terms is polynomial. Substitution of the multiplication-table structure constants raises the same bounds by only a polynomial. This is a height argument, not an algorithm that opens the signed inverse support. Actual division uses the sparse recurrence above. Contractions add only bounded powers of b^{-1}; pivot tests and gcd have polynomial arithmetic and bit complexity. Scalar binomial recognition uses numerical degree as in [Scalar] and exact individual root descriptions. All sparse cap tests and normalization sign checks therefore take deterministic polynomial bit time. These bounds are valid also when the algorithm rejects.

## 6. Illustrations and references

Take dependence edges a—b and b—c and an isolated d. The primitive u=(ab+2ba)/3 is connected, is not a point mass, and allows different internal orders. The law
\[
            (1+u)(1+3d)(1+2u^2)(1+4b)(1+5u)
\]
has D_u(T)=(1+T)(1+2T^2): the d factor is independent, whereas the b factor stops the extraction. This is stronger than looking for contiguous equal-direction runs. A nonconstant u along count (1,1,0,0) is automatically primitive because that count has relatively prime entries.

For contrast, the earlier mixed-graph ambiguity in [Graph] on a,b commuting and c dependent with both uses the homogeneous fired terms acb and aca in one factor, which have different counts. The present theorem neither proves uniqueness for arbitrary disconnected active masks nor says that disconnected masks always cause ambiguity (fully commuting graphs have the separate scalar-ray theorem of [Graph]). It concerns finite formal laws and explicit coefficients, not approximate observations or arbitrary compressed input.

- [CP] R. Cori and D. Perrin, *Automates et commutations partielles*, RAIRO Informatique Théorique 19(1), 1985, pp. 21–32, Proposition 1.1 (projection characterization), <https://www.numdam.org/item/ITA_1985__19_1_21_0/>.
- [Duboc] C. Duboc, *On some equations in free partially commutative monoids*, Theoretical Computer Science 46, 1986, pp. 159–174, DOI <https://doi.org/10.1016/0304-3975(86)90028-9> (standard trace factorization background, not an identification result for tensor-valued emissions).
- [Free] *Exact factorization of independent homogeneous random bursts*, fixed mxym/math commit 110262c6845632200ce25a1fcf51c818cd98ef1d, §2.
- [Tag] *Exact Bernoulli concatenation on partially commutative trace monoids*, fixed mxym/math commit 7d9ff8df6934aa36bcafce47bc9bf1d6a6ce5f46, §§2–3 (prior point-mass model and valuation tags).
- [Graph] *Homogeneous burst graph boundary*, fixed mxym/math commit ea6c070f2cead65560e2d4d6c03eb26d99f7f09a (different fixed-length question).
- [Scalar] *Recognition of positive geometric progression convolution without an odds library*, fixed commit 74826ade203e01cd21d8644c97e15ba6699f1dfc, §§2–6, and *Canonical primitive-word runs for sparse concatenation laws*, fixed commit 5cd2ba18613974ba54707dbdeb57ab9909656643, §5. Only the bounded numerical-degree scalar algorithm is used.

The heap statements, scalar factor algorithm and arithmetic tag are established tools; the new mechanism is the positive common-multiple implication from connected count masks and the invariance of the beginning divisor past independent factors. Together they identify the fibre and make it calculable without enumerating orders or cut ideals. No general priority or claim for other emission models is asserted.
