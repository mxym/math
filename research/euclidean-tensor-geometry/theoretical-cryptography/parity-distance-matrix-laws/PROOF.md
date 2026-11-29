# Parity checks and the first distinguishing distance-matrix law

Two strictly positive weighting schemes on the same finite metric can
have identical laws for every small iid distance matrix. For the
parity-check metrics below, the first order at which the weighting is
detected has an exact incidence formula. The formula also gives the full
total variation distance at that order, sharp extremal bounds in terms
of the number of sites for each fixed check width, and a counting
complexity boundary. There are only two positive distances and no
observed group labels. A one-vertex lift transfers hardness to comparing
ordinary graph k-decks, with a bounded-degree bipartite promise.
The local gadget is of Cai–Fürer–Immerman type; the observation is
iid distances, not a Weisfeiler–Leman round.

## 1. The model and results

Let \(V\) be a finite variable set and \(C\) a finite set of
check labels. Each check \(c\in C\) has a support \(R_c\subseteq V\)
with \(|R_c|\ge2\). A support denotes its distinct variables;
two differently labeled checks may have the same support.
All parity arithmetic is in \(\mathbb F_2\).
A finite metric \(X\) has the following disjoint blocks, which we
call groups to distinguish them from sampled positions:

* A variable group \(A_i=\{(i,0),(i,1)\}\) for \(i\in V\).
* A check group \(B_c=\{(c,y):y\in\mathbb F_2^{R_c},
  \sum_{i\in R_c}y_i=0\}\) for \(c\in C\).

Choose two numbers \(1\) and \(h\in(1,2)\). A site with itself has
distance \(0\); distinct sites have distance \(1\) except for a
variable–check incidence \(i\in R_c\) with \(x\ne y_i\) between
\((i,x)\in A_i\) and \((c,y)\in B_c\), whose distance is \(h\).
This is a metric by the triangle inequality. When \(h\) is sufficiently
close to \(1\) it is Euclidean as shown in §5. In particular the
groups are only a construction device: their labels are not observed.

Choose positive group probabilities \(w_G\) that sum to \(1\).
Inside check groups both laws are uniform conditional on the group.
Fix a subset \(T\subseteq V\), amplitudes \(0<\eta_i<1\) for
\(i\in T\), and a binary shift \(s\in\mathbb F_2^T\). Extend
\(\eta_i=0\) and \(s_i=0\) for \(i\notin T\). In variable group \(A_i\)
the conditional masses for the two laws are
\[
 \mu_i(x)=\tfrac12(1+\eta_i(-1)^x),\qquad
 \nu_i(x)=\tfrac12(1+\eta_i(-1)^{x+s_i}).
 \tag{1}
\]
Denote the full laws on \(X\) by \(\mu,\nu\). In particular the two
mass multisets are identical and all sites have positive mass. Let
\(D_k(\mu)\) be the distribution of the labeled \(k\)-by-\(k\) distance
matrix of \(k\) iid \(\mu\) samples, with repeats allowed.
The first distinguishing order \(L\) is the smallest \(k\ge1\)
with \(D_k(\mu)\ne D_k(\nu)\), or infinity if no such \(k\) exists.

For \(J\subseteq C\) put
\[
 U_J=\bigcup_{c\in J}R_c,\qquad
 \tau_J=\bigoplus_{c\in J}\mathbf 1_{R_c}\in\mathbb F_2^V,\qquad
 h(J)=|J|+|U_J|.
\]
Call \(J\) detecting if \(\operatorname{supp}\tau_J\subseteq T\)
and \(\langle\tau_J,s\rangle=1\). Then
\[
 \boxed{\quad L=\min_{J\ {\rm detecting}} h(J)\quad}           \tag{2}
\]
with an empty minimum equal to infinity. Infinity occurs exactly
when the two weighted metrics are isometric. If \(L<\infty\), let
\(\mathcal J_*\) consist of all detecting \(J\) of cost \(L\).
With total variation normalized as half the \(\ell^1\) difference,
\[
 \boxed{\quad
 \|D_L(\mu)-D_L(\nu)\|_{\rm TV}
 = L!\sum_{J\in\mathcal J_*}
     \left(\prod_{i\in U_J}w_{A_i}\right)
     \left(\prod_{c\in J}w_{B_c}\right)
     \left(\prod_{i\in\operatorname{supp}\tau_J}\eta_i\right).
 \quad}                                                      \tag{3}
\]
These formulas use the full law, not just the count or probability
of one preferred distance pattern.

Moreover, for uniform check width \(w\ge2\), set \(a=2^{w-1}\)
and \(N=|X|\). The following bounds hold whenever \(L\) is finite:
\[
 L\le\frac{wN+a-2}{a+2w-2};\qquad
 L\le\frac{(w+2)N+a-2}{2(a+w)}\quad\hbox{if }|T|=1.          \tag{4}
\]
The first bound is attained for infinitely many \(N\) for every
\(w\ge2\); the second is attained for infinitely many \(N\) for every
odd \(w\ge3\). With \(|T|=1\) and even \(w\) one always has \(L=\infty\).
For ternary checks the two bounds are \((3N+2)/8\) and \((5N+2)/14\).

On the supplied incidence description the threshold question
\(L\le k\) is NP-complete, already for ternary checks, one biased
variable, and the promise that \(L<\infty\). Computing the exact
total variation at a supplied order \(k\) is #P-hard under polynomial
time reductions, with the same restrictions and only three distinct
point masses. These instances keep the metric fixed between the
two laws. On ordinary graph inputs, equality of the two \(k\)-decks
is coNP-hard, and computing their exact normalized total variation
is #P-hard, even for nonisomorphic bipartite graphs of maximum
degree at most \(8\) that may differ only in the edges incident with a
single vertex. The NP upper bound concerns the supplied incidence
model, not arbitrary deck comparison.

## 2. Conditional masks and the first order

A tuple of \(k\) samples selects a group in each of its \(k\) labeled
positions. Condition for now on that ordered list; it has the same
probability under both laws whether or not it is observable from the
distance matrix. Let \(U\subseteq V\) be the variable groups present
and \(W\subseteq C\) the check groups present (repetitions omitted).
Define its fully visible checks and their kernel by
\[
 W'=\{c\in W:R_c\subseteq U\},\qquad
 K_{U,W}=\{z\in\mathbb F_2^U:\sum_{i\in R_c}z_i=0
                                  \text{ for every }c\in W'\}.
 \tag{5}
\]
We may translate all samples in variable group \(A_i\) by the same
\(z_i\). In a check group \(B_c\) translate every selected point
state by a single even vector \(v_c\in\mathbb F_2^{R_c}\). To keep
cross distances between any sampled incident groups, set
\((v_c)_i=z_i\) for every \(i\in R_c\cap U\). If \(c\in W'\), this
is possible precisely when its visible parity is zero. If \(c\notin
W'\), at least one omitted bit can be chosen to make the shift even.
Different check groups have no bit-dependent distances between them.
Thus every \(z\in K_{U,W}\) defines a bijection of all tuples with
this group list preserving their whole observed matrix. For repeats
the same shift acts in each occurrence, so equality of two sites in
the same group is also preserved.

If \(z\) can be chosen to agree with \(s\) on \(T\cap U\), this
bijection pushes the conditional \(\mu\) tuple law to that of \(\nu\)
by (1). Such a \(z\) fails to exist only if the projection
of \(K_{U,W}\) to \(T\cap U\) has a separating binary linear form
that evaluates to \(1\) on \(s\). Extending that form by zero to
\(U\), its coefficient vector lies in \(K_{U,W}^{\perp}\), the
span of the fully visible check rows. Conversely any vector in
this span supported in \(T\cap U\) and pairing to \(1\) proves
failure of the extension. The vector is the XOR of a subset
\(J\subseteq W'\); viewed on \(V\) it is exactly a detecting
\(\tau_J\). Therefore if no detecting \(J\) has \(h(J)\le k\),
this failure is impossible:
\[
       h(J)=|J|+|U_J|\le |W|+|U|\le k.
\]
For all ordered group lists the conditional laws then agree, proving
equality of the entire distance-matrix laws for such \(k\).

If there is no detecting subset at all, apply the extension
condition to the list of all groups. A compatible global shift
exists and the resulting within-group bijections, acting on every
site, are a measure-preserving isometry. We do not assume that
every isometry of the untagged metric must preserve the groups.
The converse will instead follow from an actual differing
distance-matrix law.

## 3. What is seen at the first order

Let \(L_0\) denote the right side of (2) and suppose it is finite.
For an ordered group list at length \(L_0\), any detecting
configuration from §2 contains some \(J\subseteq W'\) and satisfies
\[
  L_0\le |J|+|U_J|\le |W|+|U|\le L_0.
\]
All inequalities are equalities. Thus \(W=J\), \(U=U_J\), every
group occurs once, and \(J\in\mathcal J_*\). Every other group
list has identical conditional laws by the bijection in §2.
It is important that the potentially distinguishing lists are
not themselves assumed observable from the distance matrix.

Fix one of the schedules for a minimizing \(J\). Write \(x_i\)
for the sampled bit of each \(A_i\) (\(i\in U_J\)), and \(y_c\) for
the sampled check state for each \(c\in J\). The only nonconstant
distance labels in that schedule are the mismatch bits
\(b_{c,i}=x_i+(y_c)_i\). Given all \(x_i\), each row of these bits
is uniform over the affine parity class with sum
\(\rho_c=\sum_{i\in R_c}x_i\), independent between checks. Hence
the law of all mismatch bits is obtained from the law of the
syndrome \(\rho=H_Jx\), where \(H_J\) is the incidence matrix of
these check rows, by uniform expansion into disjoint sets of
arrays, one set for each syndrome. This expansion preserves total
variation, since the syndrome is a function of the array and
the conditional expansion is identical for both weightings.

The characters of \(\mathbb F_2^J\) are orthogonal; averaging a
nontrivial character gives zero by pairing a coordinate flip.
Consequently, by the elementary Fourier inversion on this group
and independence of the variable samples,
\[
 \Pr_\mu(\rho=z)-\Pr_\nu(\rho=z)
  =2^{-|J|}\sum_{E\subseteq J}
       (-1)^{\sum_{c\in E}z_c}
       \left(\prod_{i\in\operatorname{supp}\tau_E}\eta_i\right)
       \bigl(1-(-1)^{\langle\tau_E,s\rangle}\bigr).
 \tag{6}
\]
The \(\tau_E=0\) term is zero, with its empty product interpreted
as \(1\); any nonzero coefficient requires \(E\) detecting.
A proper subset \(E\subsetneq J\) has \(h(E)<h(J)=L_0\) and
cannot be detecting. Thus the only surviving term is \(E=J\).
Its absolute value is \(2^{1-|J|}\prod_{i\in\operatorname{supp}
\tau_J}\eta_i\), independent of \(z\). The conditional total
variation is exactly \(\prod_{i\in\operatorname{supp}\tau_J}\eta_i\),
strictly positive. In particular \(D_{L_0}\) differs, finishing (2).

For a fixed schedule the mismatch array is recoverable from the
matrix since its incidence positions are known. The **sign** of
the signed difference at any outcome of this schedule is, from
the surviving \(E=J\) term of (6),
\[
 (-1)^{\sum_{c\in J}z_c}
   =(-1)^{\#\{(i,j):i<j,\ D_{ij}=h\}},
\]
where \(i,j\) on the right are sample positions and \(D\) is their
observed matrix. Each incidence contributes one mismatch to
this count, and there are no high distances at nonincidences.
The uniform expansion into mismatch arrays does not change the
sign on a given parity class. Thus any two schedules contributing
to the same outcome have the **same** sign, even when those
schedules cannot be identified. Contributions of all other
schedules are zero. It follows that total variation adds exactly
over the mixture of schedules. There are \(L!\) schedules for
each \(J\), each of probability
\(\prod_{i\in U_J}w_{A_i}\prod_{c\in J}w_{B_c}\).
This proves (3), with strictly positive right side. It also
finishes (2) and the converse isometry assertion. Every larger
order distinguishes by taking a marginal.

## 4. Sharp extremal orders

Assume all rows have width \(w\). Choose a minimizing detecting
\(J\), and write \(c=|J|\), \(v=|U_J|\). Join the \(c\) check
labels to their incident *unbiased* variables \(U_J\setminus T\)
in a bipartite incidence graph. Each unbiased variable has even
degree because \(\tau_J\) vanishes there. Every component of this
incidence graph, including an isolated check, therefore has XOR
supported in \(T\). The sum of their pairings with \(s\) is \(1\),
so some component detects. Minimality of \(J\) forces this to be
the whole graph; there are no isolated included variable nodes.
If there are \(v_0\) unbiased sites in the variable index set
\(U_J\), the number \(I\) of unbiased edges thus satisfies
\(I\ge c+v_0-1\). The biased variable count \(v-v_0\) is at most
the number \(wc-I\) of remaining occurrences. Hence
\(v\le (w-1)c+1\). Also \(N\ge ac+2v\).
Since \(a\ge2\),
\[
 (a+2w-2)(c+v)-w(ac+2v)
       =(a-2)\bigl(v-(w-1)c\bigr)\le a-2.
\]
This proves the first inequality in (4).

It is attained by taking a tree on \(c\) check vertices with
maximum degree at most \(w\), for example a path. Introduce one
unbiased variable for each tree edge, incident to its two
checks, and fill each check to width \(w\) with fresh biased
variables, all used just once. Flip the sign of one of these
biased variables. To cancel all unbiased variables, the
row-selection indicator must be constant on each edge of the
tree, hence on all vertices. Thus only the full nonempty set
can detect. In this family \(v=(w-1)c+1\),
\(N=(a+2w-2)c+2\), and \(L=wc+1\), attaining equality.
This can be done for every integer \(c\ge1\).

With one biased variable and finite \(L\), that variable occurs
an odd number of times among the selected checks and every other
included variable an even positive number. Therefore
\(wc\ge 2v-1\). Now
\[
 2(a+w)(c+v)-(w+2)(ac+2v)
       =(a-2)(2v-wc)\le a-2
\]
proves the second bound in (4). If \(w\) is even, every XOR
has even weight and cannot be supported on a single biased
coordinate and detect. For odd \(w\ge3\), take a connected simple
graph on \(c=2h+1\) vertices in which one vertex has degree
\(w-1\) and the others degree \(w\). For an explicit infinite
family take \(h\ge w\), join each vertex on a \(c\)-cycle to
its \((w-1)/2\) nearest neighbors in both directions, and add
the disjoint edges \(i,i+h\) for \(1\le i\le h\), leaving vertex
\(0\) unmatched. The new edges were not present before and the
graph is connected. Use checks as graph vertices and one unbiased
variable for every edge, with that variable incident to its two
endpoint checks. Add the one biased variable at the special
vertex's spare position and flip it. Every detecting set must
again be the full graph. Here \(v=(wc+1)/2\),
\(N=(a+w)c+1\), and \(L=((w+2)c+1)/2\), as required.

## 5. Exact metric encoding and complexity

For \(N\ge2\), take \(h=1+1/(8N)\). Let \(D^{(2)}\) be the entrywise squared
distance matrix, and let \(\Pi=I-\mathbf1\mathbf1^{\mathsf T}/N\)
be the orthogonal projection onto \(\mathbf1^\perp\).
The equilateral squared matrix is \(\mathbf1\mathbf1^{\mathsf T}-I\);
their difference \(E\) has \(\|E\|_{\rm op}<1/2\)
by its entrywise bound \(\max|E_{i,j}|\le
2/(8N)+1/(64N^2)\) and the bound
\(\|E\|_{\rm op}\le N\max|E_{i,j}|\). Thus the centered Gram
matrix \(-\Pi D^{(2)}\Pi/2\) is positive definite on
\(\mathbf1^\perp\) and annihilates \(\mathbf1\).
The Euclidean coordinate vectors realizing this Gram matrix
have the specified pairwise distances: apply the Gram quadratic
form to \(e_i-e_j\), which lies in \(\mathbf1^\perp\).
The Euclidean dimension here is \(N-1\), not a fixed dimension
independent of \(N\). The rational distance table itself is an
explicit polynomial-size exact representation at bounded width.

For the supplied incidence instance, a detecting subset is an
NP certificate for \(L\le k\), by computing its XOR and union.
For hardness start with Exact Cover by 3-Sets [GJ], [Go] on a universe
\(U=\{u_1,\ldots,u_{3q}\}\), \(q\ge1\). We may restrict every element
to occur in at most three of the input triples, since [Go,
Appendix A] establishes hardness even for exactly three. For each input triple create
one ternary check on its elements. Introduce a sole biased
variable \(t\), with \(s_t=1\) and \(\eta_t=1/2\).
Force the choice of one long XOR by replacing the formal support
\(U\cup\{t\}\) with a chain of ternary rows: for a list
\(z_1,\ldots,z_m=(u_1,\ldots,u_{3q},t)\),
use
\[
 \{z_1,z_2,a_1\},\quad
 \{a_{j-1},z_{j+1},a_j\}\ (2\le j\le m-3),\quad
 \{a_{m-3},z_{m-1},z_m\}.
\]
All \(m-3=3q-2\) link variables \(a_j\) are fresh and unbiased.
Within this primary system a detecting XOR must include the last
row because \(t\) occurs nowhere else in the primary system, and
cancellation at all link variables forces all \(m-2=3q-1\) chain rows. Their joint XOR is
\(\mathbf1_{U\cup\{t\}}\). They contribute \(6q-1\) forced variable
groups, for baseline cost \(9q-2\).

Guarantee finiteness even on no-instances by adding a second row
system that shares only the biased variable \(t\) with the primary
one. Use the one-bias ternary construction of §4 with \(h=2q+1\)
in its circulant graph parameter (unrelated to the high distance),
so this fallback uses \(c=4q+3\) checks. All its edge variables
are fresh and unbiased. Cancellation at these variables forces
the fallback selection to be empty or full. The full fallback
by itself detects and has cost \((5c+1)/2=10q+8\),
which exceeds the tested order \(k_0=10q-2\).
This also guarantees nonisometric weighted laws by §§2–3.

For any detector of cost at most \(k_0\), the fallback selection
must be empty, since a subset of its full selection has an
uncanceled private variable and its full selection already costs
too much. The chain is consequently mandatory. The non-chain
rows together must XOR to \(\mathbf1_U\) on \(U\). They include
at least \(q\) rows because they collectively cover every one of
\(3q\) indices, each hitting at most three. Equality requires
all hits to be disjoint and exactly covers the universe. This
proves the threshold is at least \(k_0\), with equality if and
only if an exact cover exists.
The reduction is of polynomial size and every row width is
three. Set \(w_G=|G|/N\), so the only three masses are
\(1/(2N),1/N,3/(2N)\): the laws interchange the first and third
mass at one variable pair and agree everywhere else.
This proves NP-completeness for the supplied incidence model
with the stated finiteness promise, and a hardness reduction
also if the constructed rational table is included with the
incidence model.

At order \(k_0\), if there is no cover, total variation is zero
by (2). Otherwise the minimizing subsets are in bijection with
the covers; each has \(6q-1\) variable groups and \(4q-1\)
check groups, and its detecting vector is the single bit \(t\).
Thus (3) gives in both cases
\[
 \|D_{k_0}(\mu)-D_{k_0}(\nu)\|_{\rm TV}
   = \#\{\text{exact covers}\}\,
       \frac{k_0!}{2}
       \left(\frac2N\right)^{6q-1}
       \left(\frac4N\right)^{4q-1}.                         \tag{7}
\]
The rational multiplier has polynomial bit length in the
reduction. Counting exact covers here is #P-hard already by
the parsimonious transformation from a bipartite perfect
matching instance with left set \(A\) and right set \(B\)
of size \(q\): use a private copy \(A'\) and one triple
\(\{a,b,a'\}\) for each edge \(ab\). Exact covers of the resulting
\(A\sqcup B\sqcup A'\) correspond one-to-one to perfect matchings.
The latter counting problem is the zero-one permanent [V].
For the degree promise we may count perfect matchings in bipartite
graphs of maximum degree three without losing hardness: a degree
\(r\ge1\) vertex is replaced by a path on \(2r-1\) vertices,
alternating sides and with its \(r\) vertices in the original
side receiving one old edge each. The extra vertices have no
external edges. Every perfect matching uses exactly one
external edge at the gadget, by the side imbalance; deleting its
chosen endpoint leaves two even paths with unique perfect
matchings. Do this in both parts. The new graph is bipartite
of maximum degree three and the reduction is parsimonious.
Instances with an isolated vertex have count zero and can be
handled separately. The private copy in the triple construction
also has occurrence at most three. Thus (7) proves #P-hardness
of exact total variation under the same bounded incidence
restriction as the decision hardness. This does not assert
membership in #P for arbitrary weighted metrics.

## 6. Uniform simple graphs and the k-deck

Both weights and group labels can be removed for the graph
hardness result. For the one-biased-pair
instances of §5, replace (1)'s amplitude by \(\eta_t=1/3\) and
choose group masses from the positive integer multiplicities
\((2,1)\) and \((1,2)\) at the two sites of \(A_t\), with all
other sites having multiplicity one in both laws and with
normalization \(N'=N+1\). This gives one extra vertex. Realize the
pair of laws as uniform measures on two finite metric spaces by
replacing the site with multiplicity two by two sites at low
distance from each other, both having the original distances to
every other site. Take \(h=1+1/(8N')\) in both spaces. They are
two-distance metrics, Euclidean in dimension \(N'-1\) by the
same centered Gram argument.

These uniform spaces have identical laws up to order \(L-1\)
and the **same signed difference** at order \(L\) as the two
weighted laws with those multiplicities. To see this, use
the common distribution of ordered group lists again. For
any noncontributing list the shifts of §2 pair base sites of
equal multiplicities, hence lift to bijections of all the
corresponding copies. The lifted bijections preserve equality
and every actual distance. At length \(L\) the only other
lists have one sample per group, so their observations on
copies agree exactly with the weighted observations under
the natural projection to base sites. This also proves
that all contributing tuples at order \(L\) have distinct
sampled sites. In particular the two uniform spaces are
nonisometric because \(L\) is finite by the fallback construction.

Equivalently define the simple graph whose edges are exactly
the high distances. The two graphs have the same old vertices
and old edges, and in each one the extra vertex is a false twin
of a different endpoint of \(A_t\) (same neighbors and
nonadjacent to that endpoint). Thus any differing edges are
incident with the one extra vertex. These graphs are bipartite:
the parts are variable sites (including the new vertex) and
check sites. Each check site has degree three before cloning
and at most four after. In a ternary check a fixed variable
bit gives high distance to exactly two check states.
A universe variable has at most three input occurrences and
one chain occurrence. Every other variable has at most two
occurrences, including the shared terminal variable. Thus
variable sites have degree at most eight, and both final
graphs have maximum degree at most eight.

The \(k\)-deck is the multiset of isomorphism types of the induced
graphs on \(k\)-subsets [MS]. For two graphs of equal size \(N'\)
and \(k\le N'\), equality of their iid \(D_k\) is equivalent
to equality of their \(k\)-decks. Indeed one direction conditions
on the observable event that no two sites are equal. The
ordered adjacency distribution there is exchangeable and
equivalent to the unordered isomorphism-type distribution.
For the other direction the \(k\)-deck determines all smaller
decks by choosing a uniform smaller subset of a uniform
\(k\)-subset. Conditioning on any partition of the \(k\)
positions into equality blocks, the iid sample reduces to
a uniform ordered selection of distinct vertices for the
blocks; thus all the iid terms follow from these smaller decks.
At the first distinguishing order the signed difference
is entirely on the injective event, of common probability
\((N')_k/(N')^k\), where \((N')_k=N'(N'-1)\cdots(N'-k+1)\).
Consequently the total variation of the deck distributions
equals \((N')^k/(N')_k\) times the iid total variation.
Going from ordered injective matrices to the unordered
deck preserves this distance by exchangeability.

For the reduction let \(k_0=10q-2\), which is less than \(N'\)
by the size of the chain alone. If there is an exact cover
then \(k_0=L\); there were \(6q-1\) variable groups, one of mass
\(3/N'\) and bias \(1/3\), and \(4q-1\) check groups in each
minimizer. Without an exact cover both laws agree at \(k_0\).
In both cases the normalized deck total variation is exactly
\[
 \|{\rm Deck}_{k_0}(G)-{\rm Deck}_{k_0}(H)\|_{\rm TV}
   =\#\{\text{exact covers}\}
       \frac{2^{6q-2}4^{4q-1}}{\binom{N'}{k_0}}.             \tag{8}
\]
This proves the stated coNP- and #P-hardness claims for ordinary
graph inputs, without a supplied description of the parity
construction. It does not assert that deck inequality is in NP.
For reference, on equal-size ordinary graphs deck equality is in
\(\mathsf C_{=}\mathsf P\): its predicate is the vanishing of
\(\sum_F(a_F-b_F)^2\), where \(a_F,b_F\) count labeled injective
realizations of each \(k\)-vertex adjacency matrix. The sum of
squares is the within-graph pair counts minus twice the cross-graph
pair count, each counting pairs of ordered injections with the same
resulting matrix and therefore a #P function. This is a GapP zero
test, not a completeness claim.

For comparison, the same equality problem on equal-size graphs is
Seppelt's bounded-order homomorphism problem [S]. For a source
with at most \(k\) vertices, partition homomorphisms by their image
size and sum their counts within every induced image. Thus the
smaller decks, all fixed by the \(k\)-deck, determine every such
homomorphism count. Conversely, partition the vertices of a source
by the kernel of a map. The number of all homomorphisms from a
source is the sum over its partitions of the injective counts from
the quotient graphs, with looped quotients contributing zero. This
triangular identity, or partition-lattice Möbius inversion,
recovers all injective counts at orders up to \(k\). For a source
on \(k\) vertices an inclusion–exclusion over nonedges then recovers
its labeled induced count, hence its deck multiplicity.

## 7. Boundaries

The local constraint gadget and even-bit automorphism mechanism
are classical [CFI, BG]. The observation here uses a fixed
two-distance metric and first varies only its masses in a prescribed
coordinate sign family. [R] gives adjacent parity criteria for
homomorphism counts between two different parity graphs. Our
exact cost concerns iid sample order on arbitrary check incidence,
with exact first-order total variation and its transfer to ordinary
fixed-order induced decks by a false-twin lift. On general graphs [S, Theorem 24] already proves coW[1]-hardness
under fpt reductions and an ETH lower bound for the equivalent
bounded-order homomorphism problem. Its clique-based target lift has
size exponential in the parameter, and the paper's ordinary coNP
hardness theorem is for a width-bounded homomorphism class (the
variable-dimensional WL problem). Our graph reductions give ordinary
polynomial-time coNP-hardness and #P-hardness for the exact deck total
variation, on bipartite inputs of maximum degree eight that differ
only at one vertex. [H] concerns the test class of all cliques, not
all bounded-order graphs. The two extremal constants
are sharp within their respective uniform-width gadget classes,
not universal bounds on the first identifying sample size for
every finite metric measure space. Infinite distance-matrix
identifiability is prior [GV]; no new graph reconstruction
or Weisfeiler–Leman bound is claimed.
