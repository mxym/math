# Exact carry geometry and observable fibres of sparse radix systems

## Abstract

A collection of affine formal series equations may have several solutions but still have a unique observable series. Even a globally informative sensor can hide its first useful coefficient at an exponentially large index. We give a deterministic construction that computes the complete affine observation fibre, exact ranks of coefficient prefixes, and earliest useful coefficient indices. It works with sparse binary exponents, a binary-encoded radix, simultaneous variables, and coefficient readings restricted by arbitrary supplied finite automata. Its size parameter is the finite set of carries reachable in the written equations. The exact coordinate extrema of these carries are computable in polynomial time *before* generating the carry set, using a monotone contraction with an integer endpoint phase. Thus narrow translated carry boxes certify true bit-polynomial complexity even when degrees are enormous. A small-exponent system is one special case. At the other extreme, unrestricted sparse input already represents counting subset sums, even with no ambiguity in the series solution and just one observable coefficient.

## 1. Model and formal solution space

Let \(p\) be a supplied prime, \(b\ge2\) an integer radix, and \(\mathbf t=(t_1,\ldots,t_s)\). All integers are encoded in binary unless stated otherwise. Vectors \(F_i\), \(1\le i\le d\), have \(f_i\) coordinates in the formal power-series ring over \(\mathbb F_p\). A system is
\[
 F_i(\mathbf t)=g_i(\mathbf t)+
       \sum_{(j,\boldsymbol\ell)\in E_i}
          \mathbf t^{\boldsymbol\ell} T_{ij\boldsymbol\ell}
                            F_j(\mathbf t^b).                    \tag{1}
\]
The powers of \(\mathbf t\) are coordinatewise, and all exponents are nonnegative tuples. The maps \(T_{ij\boldsymbol\ell}\) are explicit matrices over \(\mathbb F_p\). Group repeated terms with the same source, target and exponent and omit zero matrices. The \(g_i\) are explicit sparse vector polynomials. Every scalar sensor is
\[
 Y_a(\mathbf t)=h_a(\mathbf t)+\sum_{(i,\mathbf u)}
                   \mathbf t^{\mathbf u} B_{ai\mathbf u}F_i(\mathbf t),        \tag{2}
\]
where \(B_{ai\mathbf u}\) is an explicit row and \(h_a\) is a sparse polynomial. Group and omit zero sensor terms. Taking scalar coordinates as separate sensors loses no information and gives a fixed meaning to one scalar reading.

For example, one may specify (1) over an explicitly presented finite extension \(k=\mathbb F_{p^f}\) and take the coefficient map on each term to be a sum of multiplication followed by powers of coefficient Frobenius. In an \(\mathbb F_p\) basis this is exactly (1). Computing the map takes polynomial bit time by modular powering and reduction of powers of the automorphism modulo \(f\). The polynomial description of the field is assumed valid; the algorithm does not have to construct a field from \(p^f\) alone. A term \(F_j(\mathbf t)^p\) is included by taking \(b=p\) and using the coefficient automorphism. No claim here concerns arbitrary systems with nonlinear products of two unknown series or several incompatible dilations.

For a candidate vector \(c=(c_1,\ldots,c_d)\) of constant terms, the degree-zero equations form an explicit affine system over \(\mathbb F_p\):
\[
 c_i=g_i(\mathbf0)+\sum_j T_{ij\mathbf0}c_j .
\]
Let its solution set be \(C\), possibly empty. For each \(c\in C\) there is a unique formal solution. In fact, at a nonzero index \(\boldsymbol n\) every contribution from (1) uses either a known coefficient of \(g_i\), or an index \((\boldsymbol n-\boldsymbol\ell)/b\) that is nonnegative, integral and has strictly smaller total degree. Induction gives existence and uniqueness, and each coefficient is an affine function of \(c\). Two same-radix systems with independent constants may be put in a disjoint union and compared by differences of their sensors. One may also impose further given affine equations on their joint constants. The general method decides and parameterizes equality fibres, not just whether two specified solutions agree.

## 2. Exact carry extrema without enumerating residues or carries

A *structural carry* is a pair \((i,\mathbf u)\) found by the following finite closure. Start at the shifts in the nonzero terms of (2). For each structural carry and each edge \((i,j,\boldsymbol\ell)\) of (1), add
\[
 (j,F_{\boldsymbol\ell}(\mathbf u)),\qquad
 F_{\boldsymbol\ell}(\mathbf u)=\left\lfloor
                              \frac{\mathbf u+\boldsymbol\ell}{b}\right\rfloor.    \tag{3}
\]
Floors are coordinatewise. Forcing \(g_i\) is *not* a recurrent edge. There may be coinciding functional states or cancellations not recognized by this combinatorial graph; all bounds here are for the structural graph, not a claim of minimal automaton size. A graph vertex is reachable exactly when reachable in the finite directed graph of edges from some seed vertex, irrespective of numerical labels. Set \(H\) to the maximum of \(1\) and all coordinates of sensor seed and edge exponents; all carries lie in \([0,H]^s\) by (3).

**Exact-box lemma.** For each reachable \(i\) and coordinate \(k\), let \(m_{ik},M_{ik}\) be the minimum and maximum of that coordinate among the structural carries at \(i\). All these endpoints can be found deterministically in polynomial bit time, even when the number of carries is exponential.

For one coordinate initialize at each vertex with the extrema of its own seed shifts, or with missing values. At each simultaneous round retain existing endpoints and incorporate the images of predecessors' endpoints under the floor maps of (3). All vertices under consideration have finite endpoints after at most \(d\) rounds. By monotonicity, the entries are exactly the extrema of shifts reachable in at most that many edges, so each endpoint remains attained. In the full closure the smallest value at a given vertex is either a seed value or the image of a smallest value at a predecessor; this follows by taking a shortest path to an attained minimum and comparing its preceding value. The same argument works for the maximum. If the maximum gap between true and current minima is \(E\), applying the edge realizing a true endpoint shows that every next gap is at most \(\lceil E/b\rceil\), since
\[
 0\le \left\lfloor (x+\ell+e)/b\right\rfloor-
         \left\lfloor (x+\ell)/b\right\rfloor \le \lceil e/b\rceil
       \quad(0\le e\le E).
\]
For maxima reverse the comparison. After at most \(\lceil\log_b H\rceil\) further rounds these integer gaps are at most one. Each vertex then improves each endpoint at most once in its coordinate, and a round with no improvement is already fixed forever. Thus at most \(d+1\) further rounds are needed per coordinate. One can stop a coordinate upon stabilization, or run the common bound. This procedure uses only the written edges and integers of bit length \(O(\log(H+1)+\log b)\).

Consequently the computable number
\[
 \mathcal B=\sum_{i\ {\rm reachable}}\prod_{k=1}^s
                                  (M_{ik}-m_{ik}+1)                         \tag{4}
\]
bounds the number \(K\) of structural carries. It is the sum of the volumes of the smallest coordinate boxes, not necessarily \(K\) itself. Independently, the exact carries can be generated by queueing (3); the work is polynomial in the input bit length and \(K\). No enumeration of the full interval of size \(H^s\) is made. The empty set of seeds yields \(K=\mathcal B=0\).

One structural way to certify small boxes is to place integral anchors \(\boldsymbol P_i\) at vertices. If in a given coordinate all seed shifts at \(i\) differ from \(P_i\) by at most \(W\in\mathbb Z_{\ge0}\) and every edge satisfies
\[
 |P_i+\ell-bP_j|\le(b-1)W,
\]
then (3) preserves translated intervals \([P_i-W,P_i+W]\). Indeed its difference from \(P_j\) is the floor of \((u-P_i+P_i+\ell-bP_j)/b\), which is in the indicated integer window. The anchors need not be given to the algorithm. For fixed \(s\), offsets comparable with large binary exponents can therefore have no effect on complexity if their translated width is small. As a concrete family, assign arbitrary integer anchors ensuring \(bP_j-P_i\ge0\) on every directed edge, use \(\ell=bP_j-P_i\) and observe only shifts \(P_i\). Then the carry index at each reachable vertex is exactly its anchor, including for a cycle and exponentially large \(P_i\). Arbitrarily large forcing exponents do not affect this carry count; they are handled next.

## 3. Sparse digit compiler

For \(\boldsymbol r\in\{0,\ldots,b-1\}^s\) write
\[
 (\Lambda_{\boldsymbol r}F)_{\boldsymbol n}=F_{b\boldsymbol n+\boldsymbol r}.
\]
For a structural carry, (1) and residue comparison give
\[
 \Lambda_{\boldsymbol r}(\mathbf t^{\mathbf u}F_i)=
 \sum_{\substack{j,\boldsymbol\ell\\
          \mathbf u+\boldsymbol\ell\equiv\boldsymbol r\bmod b}}
 T_{ij\boldsymbol\ell}\,
       \mathbf t^{F_{\boldsymbol\ell}(\mathbf u)} F_j
    +\Lambda_{\boldsymbol r}(\mathbf t^{\mathbf u}g_i).           \tag{5}
\]
We create a vector state for each structural carry, with \(f_i\) scalar coordinates. For each term of \(\mathbf t^{\mathbf u}g_i\), use one transition to a pure scalar monomial \(\mathbf t^{\mathbf v}\), using residue and floor of that term's exponent tuple as in (5), and multiply by its coefficient vector. For a monomial state there is exactly one potentially nonzero digit action, taking the coordinatewise residue and going to the monomial of the coordinatewise quotient. All chains end at the constant \(1\), a state with just the zero-digit identity. Also add chains from monomials in (2). The number of suffixes of each tuple is at most one plus its largest coordinate's base-\(b\) digit length, and zero is a common state. Large forcing exponents thus cost their bit lengths, never their numerical magnitudes. Terminal evaluation at index zero is \(c_i\) for a carry \((i,\mathbf0)\), zero for all other carries, and \(1\) or \(0\) for the constant or the nonconstant monomials, respectively. Denote the resulting explicit affine column by \(v(c)\).

Use row coordinates for linear combinations of the states, and let \(D_{\boldsymbol r}\) be the row-action matrix implementing the indicated digit. A sensor has an initial row \(\alpha_a\) from (2). With an index encoded least significant digit first, \(\boldsymbol r_0,\ldots,\boldsymbol r_{l-1}\), its coefficient is exactly
\[
        \alpha_a D_{\boldsymbol r_0}\cdots
                   D_{\boldsymbol r_{l-1}}v(c).                         \tag{6}
\]
This follows by repeated application of (5); for the zero index take the empty word. Leading high zero digits add no change to a coefficient, but we shall keep only canonical words. Explicit matrices are needed only for residues at written transitions. They can be stored sparsely or as small dense linear maps indexed by active symbols. In particular the compiler does not iterate over the \(b^s\) formal alphabet. It makes at most a polynomial number of integer operations and field operations in \(K\) and the bit length of the input; residue labels have \(s\lceil\log_2 b\rceil\) bits. Bit complexity uses ordinary arithmetic modulo supplied \(p\).

## 4. Exact observation fibres and earliest ranks with regular restrictions

A mask for a sensor is a finite automaton on digit tuples specifying where that sensor is read. A mask may be given least-significant first, or reversed from a most-significant-first NFA without determinization. We intersect with canonical words: each nonempty least-significant-first word ends in a nonzero tuple, and the empty word denotes zero. The automata can be given as explicit transitions on particular symbols; for a universal mask we simply allow every active symbol and enforce canonicality. Others may use classes with polynomial-time membership and explicit destination lists, by obtaining the edges at the finitely many active symbols only. Epsilon moves, if used, can be removed by the usual epsilon closures in the finite NFA. The finite nondeterminism does not change the result: multiple accepting paths for one reading are multiple copies of the same scalar.

For one sensor take a direct sum of a copy of the compiler state space for each mask state. For a fixed initial mask state and initial row \(\alpha_a\), a localized row in mask state \(q\) acts by \(D_{\boldsymbol r}\) and moves into state \(q'\) along each allowed single NFA edge \(q\xrightarrow{\boldsymbol r}q'\). Regard each such *edge* as a separate linear operator that is zero on other summands. Accepting terminal columns restrict \(v(c)\) to accepting mask states and are zero elsewhere. This edge convention is important: summing possible transitions over an NFA could accidentally cancel two accepting paths in characteristic \(p\). Our convention merely replicates readings. One may take a direct sum over sensors; let \(D\) denote the dimension of the combined space, including automaton factors. There are \(D\)-coordinate initial rows over all allowed initial states. Empty and identically zero sensors can be discarded. For (6) on the larger space with a product of edge operators, a word not describing a path gives zero.

The span of all reachable rows is computed by closing the initial rows under the finite edge operators and stopping when no new linear direction is obtained. A retained row may always be a genuine initial row followed by a path, even though elimination tests linear independence. At depth \(l\) the span of paths of length at most \(l\) either increases or has reached a fixed point. Thus length at most \(D-1\) suffices if any initial row is nonzero; the zero space requires no readings. In particular, no nonzero signal in the sense below can have *all* its witnesses later than the largest canonical index of length \(D-1\). The leading-zero restriction is included in the product space for this statement.

Write \(C=c_*+U\) when \(C\ne\emptyset\), with \(U\) a linear space over \(\mathbb F_p\). Composing reachable rows and accepting columns with \(v(c)\) gives a finite span of affine reading functionals on \(C\). On differences \(u\in U\), let \(W\subset U^\vee\) be their linear span, \(r=\dim W\). The complete observation fibre of \(c\) is
\[
                    c+W^\perp .                                   \tag{7}
\]
Likewise, setting the difference of two outputs to zero can be done by one finite affine linear system on the constants, so one gets either the empty set or an affine parameterization, not simply a reachability yes/no test. If an observed sequence is known to be the output of some valid \(c\), exactly \(r\) scalar values at known addresses suffice to determine its class: take a basis of \(W\) consisting of actual readings. An adaptive deterministic selection of readings cannot reduce the worst case below \(r\): there are \(p^r\) classes, whereas depth \(k\) and one \(\mathbb F_p\) answer per step give at most \(p^k\) leaves. This statement does not allow queries that supply several field coordinates for the cost of one \(\mathbb F_p\) scalar.

**Earliest basis.** Order all coefficient indices first by canonical digit length, then by lexicographic order of the most-significant-first digit tuples, and break ties by sensor order. For \(s=1\) the index order is the usual order on nonnegative integers. For \(s>1\) fix any lex order of digit tuples. There is a polynomial bit algorithm giving the earliest reading that increases the rank, repeatedly, hence the complete rank function of every prefix in this order. An address can have exponentially large numerical value, but its representation and computation are polynomial.

To prove this, suppose the chosen basis so far leaves ambiguity \(U_0\subset U\); use the terminal matrix obtained from \(v(c_*+u)-v(c_*)\) applied to a basis of \(U_0\). A reading increases rank exactly if its row times this terminal matrix is nonzero. For each sensor precompute the row span \(R_j\) of exact length \(j\) from its own initial rows, using one step of all operators on a basis at the preceding depth. This is *not* the span of all lengths at most \(j\). Find the first length \(l\le D-1\) where an \(R_l\) hits the terminal matrix. If none exists there is no next rank increase by the fixed-point argument. To find the lexicographically first word at length \(l\), choose the high digits first. Maintain a column space of all terminal columns multiplied, on the left in correct order, by the edge products consistent with the already fixed high suffix. Initially it is the terminal column space. Testing a next high digit \(\boldsymbol r\) amounts to taking the span of its edge operators times the current columns and finding whether any row of \(R_j\), for the remaining \(j\) unconstrained low digits, pairs nontrivially with that span. Individual products are the actual paths, and the pairing is nonzero for some product if and only if it is nonzero on the two spans. Thus Gaussian elimination never requires listing alternative NFA paths. Choose the first digit passing the test. Use the test separately for each sensor and order equal winning words by sensor. The winning sensor accepts, so evaluate its scalar functional by (6), add it to the basis, and repeat. Greedy correctness proves that the returned addresses are exactly the prefix rank jumps, including repetitions of an index across distinct sensors. The basis for full equality in (7) is all these readings. The same method finds the first differing reading for two fixed solutions by taking their terminal difference column directly, without assuming their difference belongs to a given \(U_0\).

Combining Sections 1–4 gives bit-polynomial complexity in the explicit input size and \(K\), including all masks, or in the explicit input size and the certified bound \(\mathcal B\). All state spaces, active residue lists, rank basis lengths and exponent bit lengths appearing in the algorithms obey these bounds. The bound does not say the algorithm is polynomial in \(\log\mathcal B\). For dense explicit input in a fixed number of variables, use \(H\) numerically bounded by the dense data length, or just the carry box bound; the same method accepts arbitrary sparse input with small exact boxes. Conversely a large box is not a lower bound: a structural carry set can occupy only a few of its lattice points, and algebraic cancellation can reduce the dimension even further.

A minimal delayed-visibility example is \(F_0=F_0(t^b)\) with arbitrary constant \(c\), and
\(F_i(t)=F_{i-1}(t^b)\) for a chain of copies with a single multiplication by \(t\) at its innermost edge. For instance take \(F_1=tF_0(t^b)\), \(F_{i+1}=F_i(t^b)\), and observe \(F_L\). Its only informative reading is at index \(b^{L-1}\). There is no need to form the Taylor prefix to reach this index. This demonstrates necessary exponential numerical address growth, not a lower bound matching every state-space factor of \(D\).

## 5. Uniform bit complexity fails for unrestricted sparse input

Given positive integers \(a_0,\ldots,a_{m-1}\) and target \(T\), set \(b=2\), one variable, and form the acyclic scalar system
\[
 F_m=1,\qquad F_i(t)=(1+t^{2^{m-i}a_i})\,F_{i+1}(t^2)
                       \quad(0\le i<m).
\]
It is a unique formal solution, uses two terms per transition polynomial, and has bit length polynomial in the subset-sum input. Unrolling shows that \(F_0=\prod_i(1+t^{2^m a_i})\). The coefficient of \(t^{2^mT}\) is the number of subsets with sum \(T\), reduced modulo \(p\). Counting subset sum is #P-hard by the parsimonious decimal reduction from #3SAT: two choices per variable give one variable digit and their chosen literal occurrence counts in clause digits; the target variable digit forces exactly one choice. A clause has target 4 and two optional slack digits of sizes 1 and 2; with 1, 2 or 3 true occurrences the completion is unique, and with none it is impossible. Each clause digit sum before carries is at most 6, because even choosing both candidates for a variable counts each occurrence at most once. Repeated equal weights are viewed as distinct items. Hence the reduction counts exact assignments.

Over a fixed \(\mathbb F_2\), a single queried coefficient or the singleton-mask equality against zero gives the parity problem under this same parsimonious construction. For variable \(p\), computing the coefficient is #P-hard under deterministic polynomial-time Turing reductions: use the first \(m+1\) primes, enumerable by sieving a polynomial interval by the ordinary prime-count bound, and reconstruct in \([0,2^m]\) by the Chinese remainder theorem. The same holds for deciding equality of two outputs restricted to a singleton mask: for each small prime try the \(p\) candidate coefficients as monomial comparators. The mask for one binary-encoded address has linear automaton size, and both the original and comparator systems have unique solutions. This is not a hardness claim for *global* unmasked identity testing, for general integer factorization, or for every family of large degrees.

## 6. Relation to earlier tools

Shifted finite-dimensional section closure for Mahler equations is established prior work, as are weighted-automata span algorithms and exact coefficient methods in many dense settings. Definitions (5)–(6) use those ideas explicitly. The distinguishing contribution here is their combination with the **exact binary-input carry-box certificate** of Section 2, output-sensitive compilation with independent monomial suffixes, and the complete **affine masked-fibre and earliest rank** statement. The subset sum encoding gives a boundary for this same sparse representation model, not a new hardness theorem for general circuits. See UPSTREAM.md for precise scope and source distinctions.
