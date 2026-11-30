# Algebraic relations on a decomposition tree of composite blocks

An integer can have an exact short relation between two composite factors even when its prime divisors satisfy no single connected relation graph. This note gives a uniform classical algorithm for recognizing an entire recursive factorization of that kind. Its only instance input is the integer N. It neither receives the tree, the factors, nor any oracle values.

The key is to charge for the ambiguity of all legal splits at each node, not only for the labels on a successful tree. Enough multiplicative balance, or a direct logarithmic bound on this charge on each successful path, makes exact backtracking a polynomial-bit operation. In particular, balance does not have to be assumed when a uniformly bounded number of bounded-degree, polynomial-height relations is used after a small-prime peel.

## 1. Local relations and their exact cost

Let L be the binary length of N. Fix a public deterministic algorithm that, on the original length L and a current integer n<=N, lists finitely many nonzero bivariate integer polynomials F(X,Y) in time polynomial in L. Assume degrees are bounded by a polynomial in L (in particular, dense coefficient encoding suffices). The algorithm has no advice about the factors of the individual input. In particular, a constant such as a hidden factor sum does not become available just because it would make a suitable relation. The case of a fixed dictionary, independent of n and L, is included.

For each F, put d_y=deg_Y(F) and form the ordinary integer polynomial

    G_{F,n}(X)=X^(d_y) F(X,n/X)
              = sum_(i,j) c_ij n^j X^(i-j+d_y).                  (1)

Its degree and coefficient sizes are polynomial in L. If it is identically zero, that proposed relation is **not usable** at this n. This is important: otherwise the apparent relation XY−n, for instance, would ask the algorithm to enumerate all divisors by fiat. For every other G, find all its positive integer roots x in [2,n−1], retain only those dividing n, and put y=n/x. The resulting unordered pairs {x,y}, with 2<=x,y<n, comprise the complete candidate list at n, with duplicates removed. Either orientation of a legal equality is covered automatically by testing every root x. Equal factors are allowed. Extra uniformly polynomial-bit-time local side conditions, if desired, can simply discard pairs without changing the analysis.

This is a real deterministic polynomial-bit step, not a factoring oracle. One can use exact real-root isolation over Q followed by identification and verification of the integer roots. Alternatively use an integer bisection of the interval with Sturm counts for its closed subintervals. Taking the squarefree part handles multiple roots. Split [a,b] into [a,floor((a+b)/2)] and [floor((a+b)/2)+1,b], discard any closed interval containing no real root, and test the surviving singleton integers exactly. A root in a gap between two integer subintervals need not be retained. At each level at most the degree many intervals can survive. The depth is O(L); a standard subresultant Sturm sequence and exact endpoint tests have polynomial bit cost in the degree and coefficient length. In the fixed-degree case, coefficient lengths in (1) and the rational Sturm calculations are O(L) when the height of F is polynomial in L, and schoolbook arithmetic gives O_d(L^3) work per F for root discovery. See [Du–Sharma–Yap](https://cs.nyu.edu/~exact/doc/sturmcomplexity.pdf), §1, for general degree bounds. Ordinary divisibility and polynomial evaluations verify the returned pairs.

A terminal node is 1 or a prime power. These cases are recognized and factored in polynomial bit time: try exact integer roots for all possible exponents up to the bit length, take the largest exponent that works (including 1), and test the root for primality by [Agrawal–Kayal–Saxena](https://annals.math.princeton.edu/2004/160-2/p12). The largest exponent is the gcd of the true prime multiplicities, so its root is prime exactly in the prime-power case. Integer roots need only binary search and exact exponentiation capped at the input size.

## 2. A verifiable cumulative ambiguity bound

A decomposition tree for n uses one candidate pair from (1) at each nonterminal node, making the two factors its children, and ends only at terminal nodes. It need not be unique. A successful tree has no hidden requirement that a legal split not chosen by the tree should itself extend to another successful tree.

Write b(n) for the number of distinct candidate pairs generated at nonterminal n. At a split let

    w(n)=ceil(log_2(2 b(n))).                                    (2)

This weight is defined only if b(n)>0. It is computed exactly from the finite list, not from the unseen choice of split in a successful tree. The cost of a root-to-terminal path is the sum of its weights at nonterminal nodes; terminal nodes contribute zero.

**Theorem.** Fix a nonnegative integer C. Given N alone, one can decide whether a decomposition tree exists with every path cost at most floor(C log_2(L+1)). On yes inputs, one returns a complete prime factorization and one such tree. The deterministic work is at most (L+1)^C(1+floor(C log_2(L+1))) times polynomial local work in L. There are no assumptions on how many prime factors N contains, their multiplicities, or how many nominal relations the public rule lists.

To prove this, compute the integer budget B_0=floor(log_2((L+1)^C)). On a recursive call on n with remaining budget B, return a terminal factorization if possible. Otherwise compute the candidate list; if b(n)=0 or w(n)>B, report failure for that call. Try both children of every candidate pair, always passing budget B−w(n) to **each** child. A pair succeeds when both children succeed. This recursion implements exactly the stated maximum-over-paths cost definition. Induction on n proves soundness and completeness, and every proposed decomposition is verified by exact integer multiplication and primality testing. A failing composite block is not declared prime. A failing root certifies only that the specified constrained tree does not exist.

To bound the work, charge one for each call, including calls that fail. A node with local weight w has at most 2 b(n)<=2^w next calls, whose budgets are B−w. Since w>=1, an elementary induction gives a search-tree size bound (B+1)2^B: after the root call the child total is at most 2^w(B−w+1)2^(B−w) <= B 2^B. Short-circuiting failed pairs can only reduce the number of calls. This bound also accounts for expensive failing branches. A depth-first implementation uses polynomial space, since at most B_0+1 active calls are stacked and each keeps only polynomially many bits. The selected factors are not assumed coprime; merging their verified prime multiplicities handles overlaps and repeats.

The statement is useful even if the list of nominal equations is long or if there are polynomially many actual splits at some nodes: the requirement is on the **sum** of the logarithms of the actual split counts along each successful path. On the other hand, adding irrelevant relations can increase these counts and make the budget condition harder to satisfy. No monotonicity of the budget class under enlarging the dictionary is asserted.

## 3. Automatic balance after stripping polynomially small factors

Here is a class that does not impose the path budget as an extra hypothesis. Fix a degree bound d>=1 and a public numerical height bound H=H(L)>=2 with H polynomial in L, independent of n. Suppose every listed polynomial has degree at most d in each variable and coefficients of absolute value at most H. Initially remove all prime powers with primes at most H+1 by ordinary trial division, and apply the tree definition to the rough residual. The trial work is polynomial in L (in the simplest implementation O(H L^2+L^3) bit operations). The roughness is inherited by all divisor blocks processed below the residual.

For any usable equality F(x,y)=0 at such a block, x and y exceed H+1. Each nonzero coefficient polynomial of F(X,Y), viewed as a polynomial in Y with integer-polynomial coefficients in X, has no integer root x>H+1 by the elementary Cauchy root bound. In particular F(x,Y) is not identically zero. Its coefficients have absolute value at most (d+1) H x^d and its nonzero leading coefficient has absolute value at least one. A second Cauchy bound gives y<=1+(d+1)H x^d < (d+2)x^(d+1). The same argument in the other direction bounds x in terms of y. With

    c=d+1+ceil(log_2(d+2)),    lambda=c/(c+1)<1,

we have y<=x^c and x<=y^c. Hence both child logarithms are at most lambda log n when xy=n. This control uses only integral exactness of the nonzero leading coefficient, not monotonicity of the multivariate relation or any supplied estimate of a hidden factor.

In fact no nonzero listed F gives the identically zero specialization (1) at a composite rough block n. Group the monomials of F by i−j. One nonzero coefficient polynomial in the specialization is the evaluation at n of a fixed nonzero integer polynomial in n, with coefficient magnitudes at most H. Such a polynomial cannot vanish at n>H+1. Thus the automatic small-height statement does not need to impose the unusable-relation check as a separate promise; it follows after the peel.

It follows that every search path has depth at most (c+1) ln L+O_d(1); indeed if logarithms contract by lambda, the last nontrivial child still has logarithm at least log 2. The following two costs are therefore unconditional.

* If at most D relations can be listed at any n for a constant D, then b(n)<=2dD, by (1). Every successful tree automatically satisfies a C log_2(L+1) budget for a fixed C depending only on d,D. Polynomial-bit deterministic exact recognition and complete factorization follow, without knowing a balanced tree or needing to choose an unambiguous greedy split. Listing time is still charged.
* If the rule lists polynomially many relations, with no cumulative ambiguity restriction, there is still a deterministic **quasipolynomial** bit-time recognition algorithm for this class: explore the entire search tree of branching at most polynomial in L and depth O_d(log L). The resulting time is exp(O((log L)^2)). The previous theorem gives polynomial time where the path budget is met.

In particular, one can let the public rule enumerate **all** nonzero polynomials of the indicated bidegree and height. There are at most (2H+1)^((d+1)^2) such polynomials, polynomial in L for fixed d. Thus even the coefficient vectors need not come from a specially chosen small dictionary for the quasipolynomial conclusion, or for the more selective polynomial path-budget conclusion. Neither conclusion requires a bound on the number of leaves of the successful tree other than that forced by the integer product itself.

## 4. Synthetic controls and comparison with prior work

A legal split need not make recursive progress. For the equations

    Y-X=24,   3Y-4X=-5,   Y-X=10,   Y-X=2,

the synthetic number 3065857=37*41*43*47 has the smaller-left split 1517*2021, since 3*2021-4*1517=-5. But those two composite nodes would have to split into (37,41) and (43,47), and neither pair satisfies a listed equation. The alternative split 1739*1763 is legal because its difference is 24; its children split as (37,47) and (41,43). Thus selecting the first locally valid pair fails, whereas recognizing the existence of a full tree succeeds. The path budget in this example is exactly 3.

A second synthetic control uses only Y-X=2 or 6. The number 383924827=11*13*137*19597 has an accepted composite-block tree because (11,13) gives 143, then (137,143) gives 19591, and finally (19591,19597) gives the root. On the prime support the same relation graph has **three components**: {11,13}, {137}, and {19597}. This is not a connected-prime-support promise, nor a union of at most two such components. Adding the relation Y=X permits arbitrarily many repetitions of this whole tree in powers of two. These fixed examples demonstrate the branching and the use of composite factors; they do not establish positive density of the class.

The scope is genuinely restricted. For example, among pairs of distinct primes in [X,2X], the fraction for which their product has any nonzero relation of fixed bidegree and polynomial-in-bit-length height tends to zero, even if the rule adapts to the product. Indeed H=(log X)^{O(1)} here, every such prime exceeds H+1 for large X, and each of the (2H+1)^((d+1)^2) possible polynomials has at most d choices of the other prime for each fixed one, by the first Cauchy argument. The prime number theorem makes the fraction O((log X)^{O(1)}/X). A squarefree two-prime input has no other internal split, so it cannot evade this restriction by making a deeper tree. No claim about an arbitrary N or about typical semiprimes follows.

[Agrawal–Saxena–Srivastava](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2016.6), MFCS 2016, treat different small algebraic dependencies using finite-field and Frobenius methods in integer factoring; we do not claim the use of a relation as a new idea. [Burns, Polynomial-Value Sieving and Recursively-Factorable Polynomials](https://arxiv.org/abs/1404.3494), §§2–3, produces recursive factorization identities for polynomial *values*, not the locally ambiguous hidden tree recognition problem used here. Within this repository, [constant fibers on a mixed tree](../factor-bare-n-mixed-tree-constant-fibers/PROOF.md) and [finite correspondences](../factor-bare-n-separated-polynomial-blocks/PROOF.md) put relations on a bounded number of actual prime vertices of the support graph. Here each tested relation is on a candidate **pair of composite blocks**, either child may need its own different recursive decomposition, and the depth and complexity are controlled by coefficient height and cumulative ambiguity rather than a fixed support size. Substitution, Sturm counts, integer roots, and primality testing are standard ingredients. The claims are the quantitative branch-budget theorem and its exact scope for these recursive promises.

The accompanying verifier only tests fixed small algebraic and combinatorial fixtures. It accepts no external inputs and is not a general-purpose factoring program or an implementation for any external system.
