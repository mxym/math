# A path-defect frontier for quadratic forward uniformity

**Scope.** This is exact evaluation of a completely supplied finite-field law. There are no hidden inputs, observed samples, or inverse problems. We separate exact uniformity from the harder task of exact point probabilities.

Let \(F=\mathbb F_q\), let \(N\in F^{n\times n}\), \(C\in F^{s\times n}\) be given, and independently sample \(X,Y\in F^n\), \(Z\in F^s\) uniformly. Set
\[
 U_i=X_iY_i+(N^\mathsf T X)_i+(C^\mathsf T Z)_i.                   \tag{1}
\]
Say \(N\) is *partial monomial* if at most one entry in each row and column is nonzero. Use edges \(j\to i\) for \(N_{ij}\ne0\). Each component of this directed graph is a cycle or a path; a loop is a cycle and an isolated vertex is a path. Let \(r=n-\operatorname{rank}N\). The input size in bits is \(L\).

**Theorem.**

1. Over \(\mathbb F_2\) the exact uniformity problem for partial monomial \(N\) is exactly a cycle-rank test followed by a list-XOR problem on \(r\) paths. It is in P for every fixed \(r\); a deterministic bound is \((n+1)^{\lceil r/2\rceil}\operatorname{poly}(L)\). For \(r=0\) only the rank test is needed. Nonuniformity parameterized by \(r\) is W[1]-hard. Under the Exponential Time Hypothesis there is no deterministic \(f(r)L^{o(r)}\)-time algorithm, even if there are no cycles.
2. For each fixed \(q\ge3\), exact uniformity is coNP-complete already for one cyclic permutation (thus \(r=0\)). For **every** fixed \(q\) it is coNP-complete when the components are disjoint directed two-vertex paths, hence \(N^2=0\). For those two-vertex paths the hardness of both exact uniformity and exact point probability at zero persists when every marginal of at most \(\lfloor n/256\rfloor\) coordinates is uniform and the maximum pointwise *relative* deviation from uniformity is at most \(q^{-n/256}\). The point-probability claim is #P-hard, with one exact value sufficient for each accepting-assignment count.
3. Over \(\mathbb F_2\) at the simplest permutation \(N=I\), the uniformity decision is just full column rank of \(C\), but \(\Pr[U=0]\) is #P-hard even here. Separately, for any binary partial monomial \(N\), both tasks can be done in time \(2^{\operatorname{rank}C}\operatorname{poly}(L)\) by direct group convolution.

The linear-vs-sublinear distinction in the exponent of \(r\) in part 1 is conditional, not a sharp constant for meet-in-the-middle.

## 1. Fourier certificate and components

Fix a nontrivial additive character \(\chi\) of \(F\) and let \(\widehat P(a)=\mathbb E\chi(a\cdot U)\). Averaging \(Z\) first requires \(Ca=0\), and averaging \(Y_i\) for \(a_i\ne0\) forces \(X_i=0\) with probability \(1/q\). The remaining independent uniform \(X_i\) force the vanishing of \((Na)_i\) at each \(i\) with \(a_i=0\). (For a nonzero coefficient, multiplication by it is a bijection even if \(F\) is not prime.) Thus
\[
 \widehat P(a)
 =q^{-\operatorname{wt}(a)}
     1_{\{Ca=0,\ \operatorname{supp}(Na)\subseteq\operatorname{supp}(a)\}}.
                                                                    \tag{2}
\]
Write \(\mathcal W\) for the nonzero \(a\) satisfying the indicator. Uniformity is equivalent to \(\mathcal W=\varnothing\); a marginal on coordinates \(S\) is uniform if and only if \(\mathcal W\) contains no vector supported in \(S\). Nonnegative Fourier coefficients give the exact identity
\[
 \max_{u\in F^n}\left|q^n\Pr[U=u]-1\right|
 =q^n\Pr[U=0]-1
 =\sum_{a\in\mathcal W}q^{-\operatorname{wt}(a)}.                    \tag{3}
\]
These are the identities of the previous [unrestricted note](quadratic-local-uniformity.md), repeated for clarity.

For partial monomial \(N\) a nonzero source coordinate forces its successor active, with no cancellation. This gives all-or-none support on each cycle, and a suffix (including empty) on each path oriented towards its terminal vertex. The number of directed edges equals \(\operatorname{rank}N\) because nonzero columns are supported on distinct rows. Each path has one fewer edge than vertex, while a cycle has equal numbers, so there are exactly \(r\) paths.

## 2. Binary reduction both ways

Over \(\mathbb F_2\), the active values are all \(1\). For each cycle \(Z\) put \(g_Z=C1_Z\). If these are dependent, a nonempty set of cycles gives a vector in \(\mathcal W\). Otherwise, quotient the syndrome space by their span. For each path \(P\) form the list of images of \(C1_S\) for successive suffixes \(S\), with its empty option distinguished. A nonzero certificate exists exactly when one option from each list sums to zero in the quotient and at least one selected option is nonempty. Indeed such a choice gives a unique correcting subset of cycles, since the \(g_Z\)'s are independent. If every suffix is empty then that correcting subset is empty. Different nonempty suffixes can have the same syndrome (including zero), so the distinction is part of the list problem.

The lists can be formed by updating the syndrome by one column each time. Split the paths into two groups with at most \(\lceil r/2\rceil\) paths in each. Enumerate each group's sums and record whether its representation uses a nonempty option; then check if the two groups have a common sum with a nonempty option on at least one side. Sorting gives the stated deterministic bound. The stored flags must not discard a nonempty representation of a syndrome that also has an empty one.

Conversely any list of binary syndromes \(s(1),\ldots,s(\ell)\) can be realized on a path of \(\ell\) vertices: order the vertices from terminal backwards and put \(s(t)-s(t-1)\) in column \(t\) of \(C\), with \(s(0)=0\). Then suffix length \(t\) has precisely syndrome \(s(t)\), and zero is reserved as the syndrome of the distinguished empty option, not necessarily only of that option. For a list-XOR problem requiring one real option from each of \(r\ge1\) lists, append to every real option of list \(i\) a common flag \(f_i\in\mathbb F_2^{r-1}\). For \(r>1\) use
\[
 f_1=e_1,\qquad f_i=e_{i-1}+e_i\ (1<i<r),\qquad f_r=e_{r-1}.
\]
The flag sum is zero iff the real-option indicators of adjacent lists agree. Therefore the only solution with an empty option is the all-empty choice, which is excluded. For \(r=1\) there are no flag coordinates and the excluded zero support suffices. An instance with an empty real list has no solution and may be output as a fixed uniform case. This compilation uses paths only.

For W[1]-hardness, start with \(k\)-Multicolored Clique. Make one list for each color and one for each unordered color pair. For every ordered color pair \((i,j)\) allocate a separate block of bits, enough to encode the names of vertices of color \(i\). In the color-\(i\) list, a vertex writes its name in every block \((i,j)\). In the color-pair list for \(\{i,j\}\), an edge writes its endpoint names in \((i,j)\) and \((j,i)\). Each block occurs in just two lists, and the sum is zero exactly when the chosen edge endpoints equal the chosen vertices. This is a polynomial-size reduction with \(r=k+\binom k2\), from the standard W[1]-hard multicolored clique problem. No W[1]-membership is asserted.

For the ETH lower bound, use sparse 3-CNF with \(v\) variables and at most \(c v\) clauses, with fixed \(c\). For any integer \(k\ge1\), partition the variables into \(k\) groups of size at most \(\lceil v/k\rceil\), and independently the clauses into \(k\) groups of size at most \(\lceil cv/k\rceil\). The \(k\) variable lists consist of assignments to their group. The \(k\) clause lists consist of assignments to all variables occurring in that clause group that satisfy its clauses. Introduce coordinates indexed by (clause group, variable occurring in that group). Each such coordinate receives one bit from the variable list holding the variable and one from this clause group's list. An all-real choice sums to zero exactly when the local assignments agree with a common satisfying assignment. Apply the path compilation and flags, with \(r=2k\). Empty groups cause no problem (one real option with zero data entries), while an empty clause list is an immediate unsatisfiability certificate.

Each list has at most \(2^{O_c(v/k+1)}\) entries. Even writing \(N\) and \(C\) densely, the construction time and the instance size have logs at most \(A_cv/k+O_c(\log(v+k))\) for \(k\le v\), with one common absolute-in-\(k\) constant \(A_c\). The sparse consequence of ETH gives some fixed \(c\) and a positive exponential rate below which sparse 3-SAT cannot be solved (by sparsification). If a time bound \(f(r)L^{g(r)}\) with \(g(r)=o(r)\) existed, take \(k\) large and fixed so that both \(A_c/k\) and \(A_c g(2k)/k\) are smaller than that forbidden rate. The resulting fixed \(f(2k)\) and polynomial factors do not change the exponential rate. This contradicts sparse ETH. The same obstruction applies through complement to exact uniformity.

## 3. The single-cycle field gap, and two-vertex paths with flatness

**Other fields, one cycle.** A nonzero witness on a single directed cycle must be active everywhere. Given a simple graph \(G\) with \(n\ge1\) edges, orient each edge arbitrarily and let \(D:F^{V(G)}\to F^n\) be its oriented difference map. Choose \(C\) by elimination with \(\ker C=\operatorname{im}D\), and \(N\) a single cyclic permutation of the edge coordinate indices. A full-support element of \(\operatorname{im}D\) exists exactly when the graph admits a proper coloring by the \(q\) elements of \(F\), since \(x_v-x_w\ne0\) iff \(x_v\ne x_w\). Graph \(q\)-coloring is NP-complete for every fixed \(q\ge3\): for \(q>3\) one may attach a clique of \(q-3\) new vertices adjacent to every original vertex and to one another. The case \(q=3\) is the classical colorability problem. The witness in (2) gives membership of nonuniformity in NP. This proof covers nonprime fields without any change.

**Compiler to a matching.** Start instead from arbitrary \(N,C\) on \(h\) coordinates. Introduce \(2h\) coordinates \((a,b)\), impose the linear equations \(Ca=0,\ b=Na\) as the new matrix of checks, and make the new directed graph consist only of \(b_i\to a_i\), for \(1\le i\le h\), with edge weights one. The new no-cancellation support condition is \(b_i\ne0\implies a_i\ne0\). Its passing vectors are exactly the images \(a\mapsto(a,Na)\) of the old passing vectors, with the same nonzero status and weights at least as large. This is a pure substitution on a known generator. It shows that small local degree of the cross-term graph does not control complexity if the global linear checks are unrestricted.

For the two simultaneous promises, use §§3–4 of the [fixed unrestricted construction](https://github.com/mxym/math/blob/97771df207cf331b8ddb6697f5e240dc94e5c09d/research/euclidean-tensor-geometry/theoretical-cryptography/quadratic-local-uniformity.md) with nonzero weight at least \(h/64\) and at most \(q^{h/128}\) nonzero witnesses, and whose witness count is \(q-1\) times the number of accepting assignments of a supplied Boolean circuit. At the new length \(n=2h\), each nonzero weight is at least \(n/128\), and (3) bounds the relative deviation by \(q^{-n/256}\). All marginals of at most \(\lfloor n/256\rfloor\) coordinates are uniform by (2). This gives the promised decision reduction even on instances with arbitrarily small nonzero joint deviation.

For the promised one-point counting reduction, repeat the entire two-vertex-path graph \(R=h+1\) times and use linear checks making each copy of every coordinate equal to the first copy. Keep the first-copy checks. Witnesses remain in bijection, all weights are multiplied by \(R\), all graph components remain single arcs, and with \(n=2hR\) the relative weight lower bound stays \(n/128\). The witness count has not increased, so (3) still gives at most \(q^{-n/256}\); all the promised marginals remain uniform. If \(c_j\) is the multiplicity of expanded weight \(j\) before repetition (\(1\le j\le 2h\)), notation \(B=q^R\) gives the integer
\[
 B^{2h}\big(q^n\Pr[U=0]-1\big)=\sum_{j=1}^{2h} c_j B^{2h-j}.
\]
Here \(c_j\le q^h<B\), so its base-\(B\) digits give all the counts without carries. Their sum divided by \(q-1\) is the accepting-assignment count. All intermediate integers have polynomial bit size, since \(n=O(h^2)\) and the probability's denominator divides \(q^{2n+s}\). This reduction uses one exact prescribed value, not estimation at any finite relative tolerance.

## 4. Point evaluation at binary identity, and a second parameter

For \(q=2\) and \(N=I\), every \(a\in\ker C\) passes, and \(U\) is uniform iff \(\operatorname{rank}C=n\). But, taking \(C\) as in the graph construction, each binary cut vector is represented by exactly \(2^{c(G)}\) spin colorings, where \(c(G)\) is the number of connected components including isolated vertices. With \(n=|E(G)|\), (3) gives
\[
 \begin{aligned}
  2^n\Pr[U=0]
    &=\sum_{a\in\operatorname{im}D}2^{-\operatorname{wt}(a)}\\
    &=2^{-n-c(G)}
             \sum_{x\in\{0,1\}^{V(G)}}\prod_{\{v,w\}\in E(G)}
                            (1+1_{\{x_v=x_w\}})\\
    &=2^{-n-c(G)}\sum_{A\subseteq E(G)}2^{c(V(G),A)}
      =2^{-n}T_G(3,2).
 \end{aligned}
\]
Indeed at \((3,2)\) the Tutte subset expansion is
\(T_G(3,2)=\sum_{A\subseteq E(G)}2^{c(V(G),A)-c(G)}\).
The Jaeger–Vertigan–Welsh evaluation theorem gives #P-hardness at \((3,2)\), which is off their polynomial-time hyperbola and not a special point. Thus a call for the point probability yields this Tutte value by multiplication by \(2^{2n}\); the #P-hardness claim here uses the standard complexity of that evaluation, not a new reduction from counting SAT in one call. Uniformity can thus be easy even when knowing a single mass exactly is hard.

On the positive side, set \(d=\operatorname{rank}C\) and work in the \(d\)-dimensional image of \(C\). For each component form a formal list of allowed supports with their syndromes and integer weights \(\operatorname{wt}\): two choices per cycle, and all suffixes per path. Product of the factors
\[
         \sum_{\text{option }S} z^{|S|}[C1_S]
\]
in the group algebra of the syndrome image has at \([0]\) the full polynomial \(\sum_{a\text{ passing}}z^{\operatorname{wt}(a)}\). Each factor's new characteristic choices add syndromes by XOR; all choices on distinct components are disjoint supports. A dynamic program over \(2^d\) syndromes and degrees \(0,\ldots,n\) computes the result using polynomial-bit integers (there are at most \(2^n\) supports); there are at most \(2n\) individual options across all factors. Testing whether this polynomial is \(1\), or substituting \(z=1/2\) and dividing by \(2^n\), gives the two algorithms. This parameter differs from \(r\); \(r=0\) does not suffice for the point-probability algorithm.

## Prior results and interpretation

- The previous [quadratic local uniformity note](quadratic-local-uniformity.md) proves (2)–(3), general fixed-field decision and counting hardness, and a different large-field pruning condition. What is added here is the exact partial-permutation representation, its cycle/path count parameter and tight exponent order under ETH, the fixed-field permutation dichotomy, the matching compiler with promises, and the decision/counting split at the binary identity. The generic hardness statements themselves are not new.
- The reductions use established sources: [Garey–Johnson–Stockmeyer on graph colorability](https://doi.org/10.1016/0304-3975%2876%2990059-1), [Fellows–Hermelin–Rosamond–Vialette on multicolored clique](https://www.sciencedirect.com/science/article/pii/S0304397508007329), [Impagliazzo–Paturi–Zane on sparse SAT](https://www.sciencedirect.com/science/article/pii/S002200000191774X), and [Jaeger–Vertigan–Welsh on exact Tutte evaluation](https://doi.org/10.1017/S0305004100068936). The standard graph and SAT problems and their general hardness are not claimed as contributions.
- The dense, arbitrary matrix \(C\) is essential to the lower-bound reductions as given. The results do not assert average-case hardness, hardness of approximate uniformity, or anything about a cryptosystem. The adjacent standard-library checker tests small examples of the identities and reductions, not the asymptotic complexity statements.
