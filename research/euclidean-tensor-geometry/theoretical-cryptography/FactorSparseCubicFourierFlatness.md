# Exact Fourier flatness is coNP-complete for sparse cubic phase polynomials

Given the explicit algebraic normal form (ANF) of a Boolean polynomial on an even number of bits, deciding whether the polynomial is bent, meaning its Walsh transform has constant absolute value, is **coNP-complete** already at degree three. This holds even when each variable occurs in at most four nonconstant ANF monomials, and at most three of its incident monomials are cubic.

There is a more restrictive hard family for which the Hadamard measurement distribution of the phase state has:

- only three possible values for a point probability relative to uniform: \(0,1,4\);
- polynomial-time exact point-probability evaluation and exact classical random sampling, when given the displayed pencil description;
- \(\#\mathsf P\)-hard **exact** total variation from the uniform distribution, and \(\#\mathsf P\)-hard exact collision moment under a known scale.

Thus an efficient weak sampler, or even efficient evaluation of every individual probability, does not yield an efficient exact global flatness or distance certificate for the succinct distribution. This exact/relative distinction says nothing about separation of \(\mathsf P\) and \(\mathsf{BQP}\) at a constant **additive** acceptance gap.

## 1. Sparse corank-one pencils with a parsimonious defect

Start with a Boolean 3-CNF formula \(F\), allowing nonempty clauses of size at most three. A parsimonious occurrence reduction replaces the \(k\ge2\) occurrences of each variable by distinct copies \(x_1,\ldots,x_k\) and adds the cycle of implication clauses
\[
                   (\neg x_i\lor x_{i+1}),\qquad i\bmod k.
\]
Every satisfying assignment forces all copies equal, and each original assignment satisfying the original formula extends uniquely. Variables with a single occurrence, or unused variables included in the assignment count, just retain one copy. In the new formula, still called \(F\), each variable occurs in at most three clauses. Let there be \(n\) variables after this step, and write \(f(x)\in\{0,1\}\) for its truth value.

Over \(\mathbb F_2\) a clause on literals \(L_1,\ldots,L_j\) has value \(1+\prod_i(1+L_i)\), and the CNF is the product of its clause values. Build an acyclic path-sum graph directed from \(s\) to \(t\). For each clause, one local path (a direct edge) has weight one. The other route is a chain of private gadgets multiplying the literal-false bits. A false-bit factor \(x_i\) is a single directed edge. A factor \(1+x_i\) is a direct weight-one edge in parallel with a distinct two-edge path of respective weights \(x_i\) and one. Use private entry and exit connectors on the second route, so no direct edge of the clause conflicts with an edge of a factor gadget. Consecutive clause gadgets are in series. This gives a simple acyclic directed graph whose topologically ordered adjacency \(B(x)\) has each entry in \(\{0,1,x_i\}\), and every vertex has indegree and outdegree at most two. The global source has no incoming edge and the sink has no outgoing one. The variable edges occur exactly once for each literal occurrence of that variable. The \((s,t)\) entry of
\((I+B(x))^{-1}=I+B(x)+B(x)^2+\cdots\) is \(f(x)\) (a finite sum); the series/parallel construction is an identity over \(\mathbb F_2\), including when two path contributions cancel.

With \(e_s,e_t\) the coordinate vectors of these vertices, form the \(m\times m\) affine pencil
\[
              A(x)=\begin{pmatrix}
                       I+B(x)&e_t\\
                          e_s^\top&1
                    \end{pmatrix}.
\tag{1}
\]
Its left-top block is invertible on every input, and its scalar Schur complement is \(1+f(x)\). Therefore \(A(x)\) is invertible for \(f(x)=0\) and has **nullity exactly one** for \(f(x)=1\). Adding the boundary column and row costs no row or column with three already nonzero entries, since \(t\) has no outgoing and \(s\) no incoming edge in the graph. Every row and column of \(A(x)\) has at most three nonzero symbolic entries, each a constant one or a single \(x_i\). Its size and coefficient count are linear in the bounded-occurrence formula size.

The formula-to-determinant mechanism is standard; see [Buss--Frandsen--Shallit](https://www.brics.dk/RS/96/33/BRICS-RS-96-33.pdf) for affine matrix decision hardness. Here the explicit border pins the slack to exactly one null direction. Splitting the affine literal weights by paths, rather than using their expanded sum in a matrix entry, is what preserves the ANF occurrence bound below.

## 2. From the pencil to a cubic and its exact probabilities

Put \(d=n+m\). On two independent \(d\)-bit registers \(y=(x,u)\), \(a=(w,v)\), define
\[
        Q(x,u)=(x,A(x)u),\qquad
        P(a,y)=a^\top Q(y)=w^\top x+v^\top A(x)u .
\tag{2}
\]
This is a cubic ANF, specified by a polynomial-size list, without any hidden truth-table representation. Each \(x_i\) appears once in \(w_i x_i\) and at most three times on variable edges. Every \(u_i,v_i\) occurs in at most three monomials by the column and row bounds. A \(w_i\) occurs once. Thus the claimed simultaneous occurrence bounds hold. If exact degree three rather than degree at most three is required on every produced instance, tensor a fixed cubic bent block: take three-bit mapping \(Q_0(t)=(t_1,t_2,t_3+t_1t_2)\) and the independent six-bit phase \(b^\top Q_0(t)\). It adds no incidences to any previous bit and has the same sparse bounds. It multiplies the Fourier output distribution by an independent uniform factor.

Let \(\alpha,\beta\in\mathbb F_2^d\) be the output labels on the \(a,y\) registers of the Hadamard transform, respectively. Summing over \(a\) gives the unnormalized Walsh transform
\[
       \mathcal W_P(\alpha,\beta)
            = 2^d \sum_{y:Q(y)=\alpha} (-1)^{\beta^\top y}.
\tag{3}
\]
In particular \(P\) is bent precisely if \(Q\) is a permutation: a one-point fiber for every \(\alpha\) suffices, and taking \(\beta=0\) is necessary. This is the elementary Maiorana--McFarland calculation in the affirmative case, not a construction of new bent functions. By (1), the reduction from \(\mathsf{UNSAT}\) to bentness is immediate. Membership in coNP holds for all explicit cubic ANFs: in odd dimension no bent function exists; in even dimension a nonzero direction of an unbalanced derivative is a certificate, since that derivative is quadratic and its exact binary Gauss sum is computable by Gaussian elimination. The usual derivative criterion follows by expanding the Fourier transform of squared Walsh coefficients. See [Bhrushundi](https://eccc.weizmann.ac.il/report/2013/089/) for the different oracle property-testing problem, and [cubic bent derivatives](https://eprint.iacr.org/2023/879) for the standard derivative criterion in this setting.

For the actual distribution \(p\), prepare \(2^{-d}\sum_{a,y}(-1)^{P(a,y)}|a,y\rangle\) and apply \(H^{\otimes2d}\). The uniform reference point probability is \(u_*=2^{-2d}\). Equation (3) gives
\[
           \frac{p(\alpha,\beta)}{u_*}
                   =\left|\sum_{y:Q(y)=\alpha}(-1)^{\beta^\top y}\right|^2.
\tag{4}
\]
The \(\alpha\) label contains the \(n\)-bit \(x\). In a slice \(f(x)=0\), every pair of the remaining labels has ratio one. In a slice \(f(x)=1\), exactly half of the \(m\)-bit \(\alpha_u\) lie in \(\mathrm{im}(A(x))\). For these labels the two \(y\) in the fiber differ by the nonzero kernel direction on \(u\); the phase signs match for half the \(\beta\) labels. Thus precisely \(1/4\) of all outcomes in this slice have ratio four, and the rest zero. These two types of slices both carry overall probability \(2^{-n}\), the same as reference. No small Fourier cancellation estimate is needed.

Given the pencil representation, linear algebra decides all point ratios exactly. The purely classical exact sampler chooses \(x\) uniformly; computes \(A(x)\); chooses \(\alpha_u\) uniformly from its image; chooses \(\beta_u\) independently uniformly from the orthogonal complement of its kernel; and chooses \(\beta_x\) independently uniformly. These are samples from affine or linear spaces of known bases and can be generated with finitely many fair bits in polynomial time. Append uniform output for the optional independent bent block. For general cubic phase circuits the distribution need not have this sampler.

## 3. Exact global distances and the precision boundary

Let \(S=\#\{x:f(x)=1\}\), still the original count by parsimony. From (4), a singular slice has relative total variation \((3/4+3/4)/2=3/4\) from its uniform reference, and normal slices contribute zero. The collision moment over a normal slice, expressed as the average of squared point-probability ratios, is one; that over a singular slice is four. Thus
\[
 \begin{split}
    \|p-U\|_{\rm TV} &= \frac{3}{4}\frac{S}{2^n},\\
    2^{2d}\sum_\omega p(\omega)^2 &= 1+3\frac{S}{2^n},\\
    \sum_\omega\sqrt{p(\omega)U(\omega)} &=1-\frac12\,\frac{S}{2^n}.
 \end{split}
\tag{5}
\]
For the optional independent bent block the TV and affinity and the dimension-normalized collision in (5) are unchanged; use the enlarged ambient dimension in the normalization. These identities recover the original \(\#3\mathsf{SAT}\) count from any one exact metric in polynomial bit time (or from error strictly less than half the corresponding spacing). In particular this is a succinct input result even when the point-evaluation oracle itself is trivial to implement. Likewise, testing whether all individual probabilities are within a fixed relative band \([u_*/2,2u_*]\) is already coNP-hard on this promised family. This is a simultaneous relative statement against **all** outcomes, not intractability of an individual output probability.

The reduction does not create a constant additive separation. A formula with exactly one satisfying assignment gives \(\|p-U\|_{\rm TV}=3/2^{n+2}\), while already producing pointwise ratios zero and four. On this described family, estimating (5) to ordinary additive precision is possible by sampling the input \(x\) and testing (1); the count hardness is specifically at exact or exponentially fine precision. This is why efficient weak simulation and additive estimators do not supply a full Fourier-uniformity certificate. No claim about general classical or quantum bounded-error class separation is made.

## 4. Reproduction

Run normal Python 3:
~~~sh
python3 verify_sparse_cubic_fourier_flatness.py
~~~
The exact checker independently tests the clause-gadget rank defect, the parsimonious occurrence reduction, and the displayed sparsity bounds. For small matched formulas it builds the actual ANF phase vector, computes its full integer Walsh transform, and verifies each of the point ratios and all three metric identities. The normal replay checks 55 formulas, 2,914 exact matrix ranks, and 151,552 Walsh entries from four direct phase states. The asymptotic complexity assertions are proved above.
