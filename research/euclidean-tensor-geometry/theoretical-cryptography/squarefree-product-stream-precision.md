# A sharp one-pass memory profile for modular squarefree coefficient projection

**Scope.** The input is a stream of explicitly supplied low-degree polynomial factors; their product is not expanded. This is a theorem about memory and exact modular output in that abstract model. It is not a bound on unrestricted coefficient projection, a polynomial factorization problem, or a claim about other computational reductions.

## 1. Model and statement

Let \(d,k,P\ge1\), let \(p\) be a given prime, and let \(C=\mathbb Z/p^P\). Set \(X_S=\prod_{i\in S}X_i\) and
\[
 A=C[X_1,\ldots,X_d]/(X_1^2,\ldots,X_d^2).
\]
We may discard monomials containing a square: reduction to \(A\) does not change any squarefree coefficient before or after multiplication. Assume \(1\le k\le d\). A stream supplies an arbitrary finite list of constant-one polynomials
\[
 F_i=1+\sum_{1\le |S|\le k} f_{i,S} X_S
\]
over \(C\), with an end marker followed by one subset \(T\subseteq[d]\). Output \([X_T]\prod_i F_i\) as a residue modulo \(p^P\). Equivalently there is one fixed target \(X_{[d]}\), and the final selector is multiplication by \(X_{[d]\setminus T}\). That suffix is a product of degree-one monomials and may be padded with identities. In particular the proof concerns an exact single modular output, not a request to output the full product. It allows the target to be fixed in advance, but does not disclose the final selector to the streaming computation in advance.

The header specifies \(p,P,d,k\). Factors can be supplied as lists of their nonzero squarefree terms, or as zero-padded records. There is no hidden external scratch space, reread, or uncharged persistent clock. An algorithm may take arbitrary time between records. If its input format explicitly tracks a record budget, an independent counter needs \(O(\log(2+m))\) bits for \(m\) records; the end-marker model does not require it.

Write
\[
 b_s=\min\!\left(P,v_p\!\left(\left(\lceil s/k\rceil-1\right)!\right)\right),
 \qquad E=\sum_{s=1}^d\binom ds(P-b_s),\qquad L=E\log_2 p.                 \tag{1}
\]
There are exactly \(p^E\) possible prefix products in \(A\). The optimal number of distinguishable deterministic states at the end of the prefix is exactly \(p^E\); in bits the optimum there is \(\lceil L\rceil\). Exact one-pass working memory, including reading a factor and producing the answer, is \(O(L)\) bits. Even with bounded error \(\epsilon<1/2\) on every input, working memory is at least
\[
 (1-h_2(\epsilon))\sum_{s=1}^d\binom ds
                           \left\lfloor(P-b_s)\log_2 p\right\rfloor.    \tag{2}
\]
In particular this is \(\Omega_\epsilon(L)\). The lower bounds permit a common prefix length, and the last selector alone can distinguish different products.

For fixed \(p,P\), put \(h=\max\{j\ge1:v_p((j-1)!)<P\}\). Formula (1) is within constant factors of \(\sum_{s=1}^{\min(kh,d)}\binom ds\), with constants depending only on \(p,P\). Thus for fixed \(k,p,P\) the memory is \(\Theta(d^{kh})\) as \(d\to\infty\). If \(k\ge\lceil d/h\rceil\) while \(p,P\) are fixed, it is \(\Theta(2^d)\). For parity, \(h=2\) and \(L=\sum_{s=1}^{\min(2k,d)}\binom ds\) exactly. For \(p=2,P=2,k=1,d=4\) the bank is 25 bits, compared with 10 bits modulo 2. At the other extreme, for affine factors with \(p=2,P=d\) and \(d\to\infty\) the bank is already \(\Theta(d2^d)\): use \(v_2((s-1)!)\le s-1\) and the subsets of size at most \(d/2\) for the lower bound. The large-memory cases do not assert a lower bound superpolynomial in encoded input length; the witnessing streams may be long.

## 2. Integral coordinates, and why the profile is exact

For any commutative coefficient ring \(B\), in the corresponding squarefree algebra over \(B\) each element \(F\) with \(F_\varnothing=1\) has unique coordinates \(\kappa_S(F)\) given by
\[
 F=\prod_{\varnothing\ne S\subseteq[d]}(1+\kappa_S(F)X_S).
\]
Indeed the coefficient of \(X_S\) is \(\kappa_S\) plus a polynomial in coordinates of proper subsets, giving a triangular bijection. Combining two factors with the same monomial adds their coordinates, because \(X_S^2=0\). Thus multiplication becomes coordinatewise addition over any \(B\).

For the coordinate formula, let \(c_j=(-1)^{j-1}(j-1)!\) and write \(\Pi(S)\) for the set partitions of \(S\). Then
\[
 \kappa_S(F)=\sum_{\pi\in\Pi(S)}c_{|\pi|}\prod_{U\in\pi} F_U,\qquad
 F_S=\sum_{\pi\in\Pi(S)}\prod_{U\in\pi}\kappa_U(F).                     \tag{3}
\]
For the first equality one can work over the rationals with independent coefficients: the nilpotent logarithm of \(F\) is the sum of the logarithms of its one-monomial factors, and the term of order \(j\) in its Taylor series counts the \(j!\) orderings of each set partition. The resulting identity is an identity of integer polynomials in the coefficients. It therefore holds over \(B\) without dividing by \(j\) modulo \(p^P\). The second equality follows by multiplying the one-monomial factors and retaining disjoint supports. Formula (3) is the standard partition-lattice moment/cumulant relation; see [Speed (1983)](https://doi.org/10.1111/j.1467-842X.1983.tb00391.x) and Sinclair's [squarefree-algebra Proposition 4.2](https://arxiv.org/html/2606.10870v2#S4). The new assertion here is the exact subgroup generated by the degree-restricted inputs and its streaming consequence, not the coordinate change itself.

For a factor of degree at most \(k\), every surviving partition term in (3) has at least \(t=\lceil |S|/k\rceil\) blocks. The valuations of \(c_j\) are nondecreasing in \(j\). Hence all attainable products have coordinates in \(p^{b_{|S|}}C\).

Conversely, fix a nonempty \(S\) and partition it into \(t\) disjoint nonempty blocks \(S_1,\ldots,S_t\), each of size at most \(k\). Write \(Y_i=X_{S_i}\), so the \(Y_i\) commute and square to zero. For arbitrary weights \(a_i\in C\),
\[
 1+\sum_{i=1}^t a_iY_i
   =\prod_{\varnothing\ne J\subseteq[t]}
       \left(1+c_{|J|}\left(\prod_{i\in J}a_i\right)
                         X_{\bigcup_{i\in J}S_i}\right).               \tag{4}
\]
Induct on \(t\) to isolate the factor indexed by \([t]\) as a product of allowed input factors. For \(t=1\) the factor itself is allowed. For \(t>1\), start with the left side of (4). For each nonempty proper \(J\) multiply by the factor with the coefficient of its one-monomial term negated. Such an inverse is obtainable by the inductive construction on \(J\) after negating one weight. This removes every proper \(J\) and leaves \(1+c_t\prod_i a_i X_S\). Each individual input factor has degree at most \(k\) and uses at most \(t+1\) terms; negations are ordinary signed coefficients or their residue representatives. The number of records in this construction depends only on \(t\), not on the weights or the modulus. For parity and a nontrivial high layer, \(t=2\) suffices and this is just
\[
 (1+Y_1+Y_2)(1+Y_1)(1+Y_2)=1+Y_1Y_2 .
\]
Let one \(a_i\) vary and set the others to 1. Since \(c_t C=p^{b_{|S|}}C\), every desired value at \(S\) is possible with every other coordinate zero. This also covers the trivial ideal \(b_{|S|}=P\). Concatenating the constructions over \(S\) realizes the whole direct product independently, proving \(p^E\). Each construction can be padded to a common record length, including a predetermined format allowing zero coefficients, independent of the coordinate settings.

## 3. Bits, not scalar registers

Store each nonzero-range coordinate as a quotient residue modulo \(p^{P-b_s}\) in its size class. This uses \(O(L)\) bits; a single mixed-radix state encodes the ideal product in exactly \(\lceil L\rceil\) bits if only the state at a prefix boundary is counted. Allocate at most \(P\lceil\log_2 p\rceil\) bits per coefficient of the current factor. For \(s\le k\) every coordinate contributes \(P\log_2 p\) bits to \(L\), so a single factor fits with \(O(L)\) bits even if encoded densely in the degree-\(k\) slots. Term indices can be decoded one at a time into a buffer with fixed indexing by subsets. Formula (3) permits scanning coordinates and enumerating partitions of a single set with \(O(d\log(2+d)+P\log_2 p)\) additional bits, updating each coordinate in order. Enumerate partitions with \(d\) block labels or a restricted growth string. Factorials can be formed modulo \(p^P\); there is no need to store exact factorials or products. The same partition enumeration gives the answer after the selector arrives. Since \(b_s=0\) for \(s=1,2\) whenever those layers exist, the scratch bound is \(O(L)\) even when \(k=1\). This accounts for storage, not a polynomial-time guarantee to enumerate arbitrary partitions.

For a deterministic lower bound, two different realizable prefix products differ at a coefficient \(F_T\), and that selector must receive different answers. The streams can be chosen to have the same prefix length and record layout, so an input-length header cannot supply the missing information.

In fact, the deterministic bound persists if one removes the end selector entirely and insists that *all* later factors have constant 1 and that the output is always the full-target coefficient. For distinct prefix products \(F,F'\), the difference of the outputs after appending \(\prod_{i=1}^d(1+a_iX_i)\) is the multilinear polynomial \(\sum_S(F_S-F'_S)\prod_{i\notin S}a_i\). A multilinear polynomial over any ring is determined by its values on \(\{0,1\}^d\), by triangular inclusion-exclusion. Thus some length-\(d\) affine continuation distinguishes them. The same upper bank still applies. This argument by itself gives the deterministic bound, not (2) for the no-selector variant.

For the randomized lower bound, in each nontrivial coordinate ideal encode \(\lfloor(P-b_s)\log_2 p\rfloor\) independent unbiased bits by an injective encoding into the ideal. Make the resulting prefix by the construction in §2 and let \(M\) be the saved state, \(R\) the independent public coins. An algorithm with private fresh coins can be simulated with independent public tapes for prefix and readout. For a specified bit in the coordinate \(S\), condition also on all earlier coordinates in an order by increasing size. From the output given selector \(S\), subtract the partition terms with more than one block in (3), which only use those earlier coordinates. The result recovers the specified bit with error at most \(\epsilon\), averaged over the uniform input bits and coins. Thus its conditional entropy given \(M,R\) and all earlier bits is at most \(h_2(\epsilon)\) (the entropy of the indicator of a decoding mistake bounds the entropy of a binary bit). The chain rule and \(H(M\mid R)\) bounded by the bit budget give (2). For each coordinate with a nontrivial ideal the floor loses at most a factor two. The bound is for a single pass with no announced suffix choice, not for random-access input or for the selector being announced before the prefix.

## 4. Source audit: memory and time are different, as are the degrees

[Valiant (1979), Theorems 1 and 3](https://www.math.cmu.edu/users/af1p/Teaching/MCC17/Papers/permanent.pdf) distinguish the full integer permanent from its residue modulo a **fixed** power of two. A squarefree coefficient of a product of \(d\) linear forms is the permanent, a specialization also used in [Fournier–Malod–Mengel, Theorem 3.1](https://arxiv.org/pdf/1110.6271v2). We may add constant 1 to those \(d\) forms: total target degree \(d\) forces use of their degree-one parts. The published completeness statement for zero monomial coefficient over the integers is a decision theorem, not an all-coefficients output or a modular memory theorem. Constant degree of an individual factor is not constant target degree. Conversely, if the support of a squarefree target of bounded size is supplied *before* the stream, all variables outside that support can be set to zero, and direct multiplication in the resulting bounded-dimensional squarefree algebra takes polynomial bit time. Full integer output is already #P-hard for \(0/1\) affine factors via Valiant's theorem; a single output with \(P\) large enough to encode \(d!\) also gives the full integer permanent. In particular a polynomial for every fixed \(P\) cannot simply be read as a polynomial whose exponent is independent of \(P\).

There is a fixed-precision **time** statement beyond the square array for the constant-one affine class here. Let \(k=1\) and \(p=2\), with an arbitrary number \(m\) of factors. Formula (3) gives
\[
 \kappa_S\!\left(\prod_i(1+\sum_j a_{ij}X_j)\right)
        =c_{|S|}\sum_i\prod_{j\in S}a_{ij}.
\]
Hence the prefix updates use at most degree \(2P\) slots, since \(v_2((s-1)!)\ge\lfloor(s-1)/2\rfloor\). In the readout, for each block of size \(s\ge3\) the cost in valuation is at least \(s/4\). In any nonvanishing partition summand these large blocks together cover at most \(4(P-1)\) vertices. Enumerate the disjoint large blocks, then the remaining weighted partition sum is over singletons and unordered pairs, with weights \(a_i'=\kappa_{\{i\}}\) and \(b_{ij}'=\kappa_{\{i,j\}}\).

To see exactly that the remaining sum admits a published deterministic polynomial for fixed \(P\), make a symmetric zero-diagonal matrix on these remaining vertices and one private copy of each. Edges between distinct original vertices have weights \(z b_{ij}'\). An original vertex can match its own copy with weight \(a_i'\). All edges between distinct copies have weight 1. All other weights are 0. For a partition having \(r\) pairs, the original pairs leave precisely \(2r\) unmatched copies, which can be matched in \((2r-1)!!\) ways, with the \(r=0\) multiplier interpreted as 1. Thus the coefficient of \(z^r\) in the hafnian is the \(r\)-pair partition sum times an odd unit. Divide by that odd unit modulo \(2^P\) and sum over \(r\). The empty case contributes 1.

This calls [Hirai–Namba, Theorem 2.1](https://arxiv.org/pdf/1603.08073v2) only on explicitly represented **univariate degree-one entries** with a specified modulus \(2^P\), a special case also stated in [Curticapean–Dell–Husfeldt, Theorem 15](https://arxiv.org/pdf/2107.00629). The proof of the former keeps bounded-degree univariate coefficient arrays and reduces them modulo each recursion's power of two. Their polynomial in the *numerical* degree bound is harmless here: the input degree is 1, the hafnian degree is at most the number of original vertices, and residue arithmetic has bit cost polynomial in \(P\). The surrounding randomized path-packing result is not needed. For fixed \(P\) this gives deterministic bit time \((m+1)(d+1)^{O(P)}\operatorname{poly}(P)\) for the affine specialization. More explicitly, for \(P\le d\), enumerate at most \(4(P-1)\) vertices and their partitions in \((d+1)^{O(P)}\) time, and use the stated hafnian bound on each remainder. For \(P>d\) the direct squarefree coefficient table gives the displayed coarse upper bound as well. This is a time bound, not a claim that the hafnian routine uses the optimal one-pass bit bank.

For comparison, polynomial memory does **not** force polynomial time at fixed factor degree and even one-bit precision. Let \(U,V,W\) be the equal classes of a three-dimensional matching instance, and let \(A\subseteq U\times V\times W\) be its triples. Use
\[
 \prod_{u\in U}\left(1+\sum_{(u,v,w)\in A}Y_v Z_w\right),\qquad
 \text{target }\prod_{v\in V}Y_v\prod_{w\in W}Z_w .
\]
To hit the target, one must choose one quadratic term from every factor. It does so exactly for perfect 3-dimensional matchings. The factor lists have \(0/1\) coefficients, total input size polynomial in the explicit triple-list instance, and no trailing selector restriction is needed (take the full target). The parsimonious SAT-to-1-in-3-SAT and 1-in-3-SAT-to-3DM results are [Terziadis et al., Propositions 2 and 3](https://doi.org/10.1007/s00236-026-00536-z). This makes deciding whether the output is 1 modulo 2 parity-P-complete in the degree-two class (membership by counting one path per valid term choice). At the same time (1) gives an \(O(d^4)\)-bit one-pass algorithm for all such degree-two streams, with \(d=|V|+|W|\). The parity-P claim is a completeness result, not an unconditional separation from P.

**Self-checks.** Exact finite computations compared the triangular coordinates with (3) for 25,223 factors, explicitly closed 15 small generated groups, tested 1,221 isolating products and 3,712 suffix coefficient reads, compared 315 weighted hafnian readouts with direct multiplication, and checked 12,700 fixed-target affine-continuation values by direct multiplication and Boolean inversion. All 256 two-by-two-by-two triple tables also agreed between direct multiplication and explicit matchings. These are finite checks, not the proof of the uniform bounds.
