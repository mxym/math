# Compressed equivalence for sparse group-polynomial observations

## 1. Problem and results

Let \(G_\Gamma\) be the right-angled Artin group (RAAG) of a finite graph \(\Gamma\): its vertices are generators and adjacent distinct vertices commute. Fix any biorder and its untwisted Mal'cev–Neumann division ring \(D=K((G_\Gamma))\) of well-ordered series over a field \(K\).

The input consists of two equally indexed lists \((F_i)_{1\le i\le m}\) and \((H_i)_{1\le i\le m}\) of sparse group polynomials. Within each list assume that **all the group terms in the union of its nonzero supports commute pairwise**. No commutation between the two lists is assumed. Terms can be repeated in the encoding; equal terms are combined first. We distinguish the support assumption from mere commutation of the polynomials, which need not imply it.

We give deterministic polynomial bit-time decision for
\[
                   \exists X\in D^\times:\quad F_iX=XH_i\quad(1\le i\le m),
                                                                        \tag{1}
\]
in the following two input models:

* the graph is fixed and the signed support words are given by straight-line programs (SLPs, grammars with one resulting word), even if their expanded lengths are exponential;
* the graph can also be input when all its support words are given explicitly.

For bit complexity the scalars are exact rationals or from a supplied finite field with polynomial-time exact arithmetic. The support assumption is itself checked in the corresponding input model. The algorithm returns only the equivalence decision. This includes simultaneous conjugacy of compressed commuting tuples as the special case that every observation is a single group word. In general the support terms have **no supplied matching, even within one coefficient**. No primitive roots, prime factorization of lengths, or a common abelian coordinate chart are supplied or required.

There are two separate mechanisms. First, an ordered double-coset lemma, valid also for two different abelian subgroups in any biordered group, reduces the full division-ring question to a group-element question. It also describes, as a formal support condition, the entire space of intertwiners. Then a greedy generic aggregate finds all active cyclic blocks without knowing their coordinates. Signed cyclic **lengths** are enough for sparse comparison, and one-word conjugacy on each block suffices to align all supports. We do not claim an algorithm for input with noncommuting support or arbitrary encoded infinite series.

## 2. From arbitrary series to one group term

Let \(G\) be any biordered group and \(A,B\le G\) abelian. Suppose the first family \((F_i)\) is supported in \(A\) and the second \((H_i)\) in \(B\), allowing well-ordered series and even infinitely many indices. The \(A\times B\) action on the double coset \(AbB\) is \((a,c)\cdot x=axc\). Its stabilizer at \(b\) is a subgroup; the quotient \(J_b\) is abelian and has a translation-invariant total order transported from \(AbB\). Both factor maps \(\ell:A\to J_b\) and \(r:B\to J_b\) are injective and ordered, so the series fields embed in the commutative field \(K((J_b))\).

The subseries \(X_b\) of \(X\) on \(AbB\) transports to an element of this field. Multiplication on the left by \(F_i\), or on the right by \(H_i\), amounts exactly to field multiplication by \(\ell(F_i)\), or by \(r(H_i)\). This follows coefficientwise from the same Cauchy product; the group actions preserve each double coset and the admissible coefficient pairs are unchanged. The notation of an ordered quotient is for translating exponents and does not designate a subgroup structure on \(AbB\).

Thus if \(X_b\ne0\), the equality on that coset is equivalent to \(\ell(F_i)=r(H_i)\) for every \(i\). The latter holds exactly when \(F_i b=b H_i\) for every \(i\), by comparing transported coefficients. If it holds for \(b\), it holds for any element \(a b c\) of the coset because \(A,B\) are abelian. Consequently the set of all intertwiners, including zero, is exactly the space of well-ordered series supported on
\[
                  T=\{u\in G:\ F_i u=u H_i\text{ for every }i\}.               \tag{2}
\]
In particular (1) holds if and only if \(T\) is nonempty: a group term itself is an invertible witness. There can be no inter-coset cancellations masquerading as a conjugacy.

If \(T\ne\varnothing\) and \(b\in T\), then \(T=b C_G(\bigcup_i\operatorname{supp} H_i)\), and also the corresponding left coset of the common left group centralizer. Indeed any two transporters differ on the right by a group element preserving all \(H_i\) under conjugation. Such preservation must fix their supports pointwise: conjugation preserves the group order; the only order-preserving bijection of a well-ordered support to itself is the identity. Conversely fixing the supports fixes the coefficients. This argument also applies to the infinite case. Nonempty coset formula (2) is an intertwiner classification, not a claim that arbitrary input series can be tested efficiently. For finite RAAGs the earlier formal normal form for simultaneously commuting series can be applied **separately** to the two lists and this classification then applies in the resulting, possibly noncomputable, two support charts. No form of a computable conjugator for that preliminary normalization is used below.

## 3. Unknown cyclic blocks and a short aggregate

Use the established group centralizer theorem [S, KAM]: for a cyclically reduced word, the connected components of the dependence graph on its support give its disjoint cyclic blocks. (A dependence edge joins distinct vertices which do not commute.) A block is a nonzero power of a cyclically reduced primitive word on that component. The centralizer is the product of these cyclic root groups and the RAAG on the external vertices commuting with all the support.

It follows that any abelian subgroup is group-conjugate into a product of cyclically reduced single-block root groups on disjoint, mutually commuting supports. Indeed choose a nonidentity element, cyclically reduce it, and place the abelian subgroup inside its centralizer. Project the subgroup to the proper group-link factor and continue there. The link conjugations do not change any already chosen cyclic factors. The empty subgroup needs no blocks. No algorithm is being invoked for this existence claim.

In such a chart, write coordinates as powers of the primitive roots. A product of nonzero powers on a subset of the blocks is cyclically reduced, with support exactly the union of those blocks. Indeed within each block a cyclically reduced word and its inverse have reduced powers: boundary cancellation would move a pair of inverse letters to the two ends of a copy. Across blocks all generators commute and their supports are disjoint, so no additional cancellation is possible. This also proves that the length within a block is the absolute exponent times the length of its cyclically reduced root. For any group word, the signed letter counts of its cyclic core are invariant under group conjugacy, by the usual cyclic trace conjugacy theorem [HLM, Theorem 33]. Thus the number of dependence components of the cyclic support is a well-defined group-conjugacy invariant calculable from one cyclic reduction.

Now compute a **single aggregate** \(g\) for the union \(S\) of group terms in one list; the coordinates of that union need not be known. Start with \(g=1\). For each \(y\in S\), try
\[
                            gy^k,\qquad 1\le k\le |V(\Gamma)|+1,
\]
and keep one with the greatest number of dependence components of its cyclic support (tie order arbitrary). In an existing abstract common chart this exactly maximizes the number of nonzero cyclic coordinates. In each coordinate used by \(g\) or \(y\), at most one candidate \(k\) can cancel: the coordinate is \(n_g+k n_y\) in \(\mathbb Z\). There are at most \(|V(\Gamma)|\) coordinates. So some candidate keeps every coordinate used by either \(g\) or \(y\), and a maximizing candidate does the same. Induction shows that the final aggregate uses **every block of the observed union**.

The computation retains the original expression for the selected \(g\), not repeatedly substituted cyclic reduction SLPs. For explicit words the length is at most \((|V(\Gamma)|+1)\sum_{y\in S}|y|\). For SLPs, concatenating and raising a previous term to \(k\) by binary doubling requires only polynomially many new rules and shares all existing grammar subgraphs. Thus all core calls have polynomial input size; repeated output expansion is not required. The cyclic core of \(g\) determines the (unordered) active support blocks \(S_1,\ldots,S_d\). Use an agreed order on subsets of vertex labels to list them. If they are all empty every input group term is the identity.

## 4. Signed length coordinates and forced alignment

Write \(g=c r c^{-1}\) with \(r\) cyclically reduced. The core projection \(r_j\) to each \(S_j\) is nontrivial. In this actual chart each \(c^{-1} y c\) for \(y\in S\) has no link factor: it centralizes \(r\), and a nontrivial link factor could be cyclically reduced inside that link, without changing the cyclic root factors. The resulting cyclically reduced word would then have support outside the cyclic support of \(g\). But the abstract common chart and the greedy guarantee show that the cyclic support of every \(y\) lies within that of \(g\). Hence all support terms lie in the cyclic factors on \(S_j\) in this particular chart. This argument works with **any** group cyclic reduction of \(g\).

For a word \(w\) let \(\lambda_j(w)\) be the number of letters from \(S_j\), of either sign, in its cyclically reduced core. The number is computed on the original word, without extracting \(c\). Within the cyclic factor on \(S_j\) orient its primitive axis so that \(r_j\) is a positive power. Define a signed coordinate for a support term \(y\) by
\[
 L_j(y)=\begin{cases}
 0,&\lambda_j(y)=0,\\
 \lambda_j(y),& \lambda_j(gy)=\lambda_j(g)+\lambda_j(y)>0,\\
 -\lambda_j(y),&\text{otherwise}.
 \end{cases}                                                               \tag{3}
\]
This gives the exponent times the **primitive length**, not the exponent relative to an arbitrarily guessed root. In the actual common chart \(gy\) is an element of exactly the same torus. If \(y\)'s nonzero exponent has the same sign as \(g\)'s on this block, the absolute lengths add. In the opposite case they strictly cancel. Thus (3) is correct and injective as a vector on the support subgroup. All \(\lambda_j\) are computed via signed-letter counts of cyclic cores. Replacing any word by a conjugate inside our chart does not change them.

Compute an analogous aggregate \(h=d s d^{-1}\) for the other list; here \(d\) designates the cyclic reduction conjugator of \(h\) (not the number of factors). To compare:
1. The blocks of both lists must agree as sets of graph vertices. Indeed any conjugator between the two sparse labelled families must carry each occurring support word to an occurring support word with the same cyclic support. Taking their union gives an invariant, and its dependence components are exactly the active blocks of the aggregates. No permutation of different graph vertices is permitted by this group conjugacy test.
2. For each common block \(S_j\), compare the two cyclic-core powers
\[
                    r_j^{\,|s_j|}
              \quad\text{and}\quad
                    s_j^{\,\epsilon_j |r_j|},\qquad \epsilon_j\in\{1,-1\}.
                                                                         \tag{4}
\]
Test conjugacy in the induced graph group on \(S_j\). Testing in the whole group is equivalent, since a group conjugator can be retracted to \(S_j\). At most one sign can succeed: a nonidentity element cannot be conjugate to its inverse in a biordered group.
3. If each sign is found, for every input index compare the two sparse tables of coefficient values on the signed length vector (3), flipping the coordinates of the second side by their \(\epsilon_j\).

To prove necessity, take a group element intertwining the two original inputs and remove the two cyclic reduction conjugators. Write this normalized transporter as \(t\), so \(t^{-1}(\cdot)t\) carries the first chart coefficients to the second. For a fixed common \(S_j\), choose any observed group term nontrivial on that block. Its counterpart is nontrivial there as well, as follows from cyclic support invariance. Retract their conjugacy relation to \(G_{S_j}\). The two nonzero powers are conjugate there, so the conjugator sends a primitive root of the first block to a primitive root of the second with a sign. For clarity, if \(p^n\) maps to \(q^m\) inside this induced group, the image of \(p\) centralizes \(q^m\), whose centralizer inside that block group is exactly the cyclic root group \(\langle q\rangle\). Primitiveness then forces the image to be \(q\) or \(q^{-1}\). The same retracted \(t\) applies to the whole support, making that sign common for every observed term. Primitive lengths are equal by cyclic conjugacy. Consequently (4) is a conjugate comparison with the same sign, and the signed length tables match.

Conversely a successful comparison (4) gives a conjugator \(t_j\in G_{S_j}\) between the two indicated **powers**, not necessarily the two \(r_j,s_j\). The same cyclic-centralizer argument shows it aligns the primitive directions with exactly the tested sign. The primitive lengths agree since the primitive directions are conjugate. Thus it carries *every* word on this axis to the axis on the other side according to the signed length label. The \(t_j\) live on disjoint mutually commuting subgraphs, so their product \(t\) acts this way on every axis simultaneously. Table equality now implies actual group-ring coefficient equality for all indexed observations. Consequently the criterion is sufficient for (1); the procedure need not find the block conjugators. The case of only scalars is table equality and the identity witness.

## 5. Explicit and compressed decision subroutines

Combining duplicate support terms and checking pairwise commutation use only the group word problem, one application on a difference or a group commutator. Coefficients are added exactly. The reductions above need word equality, a cyclic reduction, and a one-word conjugacy decision for the connected blocks in (4). We describe the latter subroutines precisely to distinguish explicit variable graphs and compressed fixed graphs.

### 5.1 Trace conventions and factor tests

A signed trace uses the same independence for either sign of a vertex and keeps the two signs of the same vertex dependent. Group reduction repeatedly removes inverse letters after commuting past independent intervening letters. The resulting irreducible trace is unique [HLM, §4]. Its underlying graph-word length is the trace length. A cyclically irreducible core is obtained by removing inverse endpoints that can be made first and last by trace commutations [HLM, Definition 19, Lemma 22]. The elements of a trace prefix are the initial occurrences of each signed letter type; in the dependence poset this set is a down-set. Thus two prefixes of one trace with the same per-letter counts are the same prefix.

Use the known conjugacy criterion [HLM, Theorem 33, citing L–W–Z and conjugacy of graph groups]: two cores \(U,V\) are group conjugate precisely if they have equal signed letter counts and \(U\) is a trace factor of \(V^k\) for some \(k\le|\Sigma^\pm|\). Only its decision implication is used.

### 5.2 Explicit inputs and the graph as part of the input

Group reduction can be carried out by scans for accessible inverse pairs; each cancellation shortens the word. Cyclic reduction similarly tests for inverse endpoints, each accessible past commuting letters on its side. Removing a chosen pair preserves the group conjugacy class. Both scans are plainly polynomial in explicit word length and graph size on a table of adjacency. The signs and group tests do not depend on computing a group biorder.

The cores compared in (4) have a connected signed dependence alphabet, except for the trivial one-letter case in which the test is immediate. Suppose signed counts already match, as required by the criterion. For a chosen \(k\), put \(W=V^k\) and look for \(U\) as a trace factor; every signed letter in \(W\) occurs in \(U\). Choose one such letter and enumerate which occurrence of it in \(W\) is the first used occurrence of that letter in the proposed \(U\) factor. This fixes its prefix count. Along a spanning tree of the dependence graph, transport known counts to a new letter as follows. For a dependent pair \(a,b\) with the prefix count of \(a\) known, project \(U,W\) to those two signed letters. This is an ordinary word projection. The position of the first \(a\) in the projected occurrence is known, and the number of leading \(b\)'s of the projected \(U\) is known. Thus the start of the projected factor, and hence the prefix count of \(b\), is uniquely determined or impossible. Repeat along the tree.

For the resulting candidate prefix-count vector, test all pair projections for dependence edges. In each, the prescribed occurrence counts have to give a contiguous factor with exactly the middle projection of \(U\), with all earlier occurrences before it and all later ones after it. Unary counts are checked as well. These projection tests are sufficient. Color the first prescribed prefix occurrences of each signed letter \(0\), the following factor occurrences \(1\), and the others \(2\). Any two dependent occurrences are in nondecreasing color order, by the tests. Sorting occurrences stably by that color uses only adjacent swaps of independent letters, and gives an actual prefix, factor and suffix decomposition. The middle trace is \(U\), since agreeing on every dependent pair projection and on counts specifies a trace (each pair fixes relative order of its occurrences). If a factor exists, its anchor is tried, and every propagated step is forced. There are polynomially many positions and \(k\)'s. The explicit words in (4) have polynomial length: aggregate length was bounded in §3, and the exponents in (4) are lengths of their own projected cores.

### 5.3 Compressed inputs for a fixed graph

For SLPs we use [HLM, Theorems 9 and 11 and Corollaries 10 and 23] to compute group reduction, cyclic cores, and word equality in polynomial time for the fixed independence alphabet. For each \(S_j\), erase all other letters in a core SLP. Counts and lengths are computed by addition along the grammar; they have polynomial bit length. Raising a word to an exponent given in binary needs only a polynomial-size grammar by repeated squaring, including inversion for the negative sign. Thus the powered arguments to the next conjugacy call are polynomial-size SLPs.

Conjugacy decision for the requisite one compressed pair is prior [HLM, Theorem 1]. The exponent bit length and the number of calls were bounded above. Only the decision interface of that theorem is needed.

The program invokes polynomial-size group computations a polynomial number of times. Input-word SLPs and selected aggregate SLPs are stored as raw shared grammars, so there is no recursive amplification by repeatedly refeeding a previous reduction output at arbitrarily many stages. The few composed operations for each individual core, each powered pair have bounded depth. Sparse tables have at most the number of original terms; duplicate grouping, exact coefficient comparison and signed integer length comparisons have polynomial bit complexity. Arithmetic on rational coefficients can be bounded by the product of input denominators, whose bit length is the sum of their bit lengths. Table equality is a deterministic sparse comparison, not a test against a probabilistic hash. Nothing in the fixed-graph proof supplies a uniform compressed word or cyclic reduction theorem when the graph varies, and no such claim is made.

## 6. Scope of the result

The algebraic foundation is ordered-series convolution and the group centralizer theorem; the word, cyclic-conjugacy and compressed factor algorithms used above are established. The constructive step is finding one short aggregate that represents the otherwise hidden union of supports, and replacing primitive exponent extraction and unknown term matching by the forced signed length coordinates. It supplies a class wider than supplied-coordinate Laurent monomial matching, and treats simultaneous labels even when each support is only specified as a sparse exact polynomial. The restricted compressed simultaneous-conjugacy theorem in [HLM, Theorem 2] has the graph generators on one side; it is not the abelian-support class with weighted unordered terms established here. Holt, Lohrey and Schleimer [HLS, Theorem 6.3] already give general compressed simultaneous conjugacy in any fixed hyperbolic group, in particular free groups. That group-tuple result does not cover abstract sparse group-polynomial lists or the nonhyperbolic RAAGs here; the free-group singleton-term case is prior. Conversely neither their unrestricted simultaneous group question nor arbitrary conjugacy of series with noncommuting support is asserted here.

The finite checkers, including example terms encoded by exponentially long repeated powers, are exact finite checks. They do not implement or replace the published general compressed normal-form subroutines.
