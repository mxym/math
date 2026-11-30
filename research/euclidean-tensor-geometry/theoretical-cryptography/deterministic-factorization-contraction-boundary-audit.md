# Deterministic factorization: theorem boundaries and a literal contraction cost

This is a source audit of two public worst-case bit-complexity
results and one restricted counting-cost observation. It gives
no new factorization algorithm, no improvements to a recovery
procedure, and no lower bound for integer factorization or
for Boolean tensor contraction as a computational problem.

## 1. Which theorem states what?

In this note \(n\) is the binary input length, rather than the
value \(N\) of the input. For \(N\ge2\) one has
\(n=\lfloor\log_2 N\rfloor+1\).

| Source | Scope of the stated result | Space and proof status |
|---|---|---|
| [Rudich–Rousseau, Hexagon 2610.00600v1](https://hexagonmath.org/2610.00600v1), Theorems 1–2 and §3 | One finite-alphabet Turing machine computes Mathlib's \(\operatorname{minFac}\) on natural numbers, with a uniform length bound \(C_k2^{\lfloor n/k\rfloor}\) for every fixed integer \(k\ge1\). Complete factorization on \(N\ge1\) follows in the same qualitative time class in the text. | The least-prime-factor endpoint is the formal claim. Theorem 2 is explicitly not formalized there. The formal endpoint has no separate polynomial-space claim. This is a preprint with a public Lean development. |
| [Shunia, Hexagon 2610.00711v1](https://hexagonmath.org/2610.00711v1), Theorems 1–3, Lemma 4, Corollary 5 | A uniform deterministic bit-time result \(2^{O(n/\sqrt{\log n})}\) for the least prime factor and complete factorization of every \(N\ge2\), with no assumption on factor sizes, number of factors, or average distribution. | Polynomial bit space is stated and comes from the cited counting engine. An ordinary proof in a preprint relies on the OpenAI October 25 contraction theorem and Akshima et al.'s arithmetic network theorem. |
| [Davis and contributors, frozen half-rate Lean theorem](https://github.com/1337isnot1337/integer-factoring/blob/e91442d3162cae7f775e008efb2ea998c4478344/formal-appendix/HalfTheorem.lean) | A different proof of exactly Rudich–Rousseau's machine-time conjecture, using the other counting development rather than validating Shunia's line-by-line proof. | The endpoint is the least-factor time proposition, not a joint time-and-polynomial-space proposition. An [independent verifier run](https://github.com/bigospeedrun/verifier/actions/runs/41108289491) on the pinned source succeeded; the [reviewer's report](https://github.com/1337isnot1337/integer-factoring/issues/28) describes Lean and nanoda. |

The Rudich–Rousseau [frozen Lean statement](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/Challenge.lean)
has the quantifier order
\[
 \exists M\;\forall k\ge1\;\exists C_k\;\forall n.
\]
The specification uses \(\operatorname{Nat.minFac}\) and
Mathlib's binary encoding, with the library conventions
\(\operatorname{minFac}(0)=2\) and \(\operatorname{minFac}(1)=1\).
This is not a family of different machines indexed by \(k\).
The all-input runtime follows since the given time function is
length indexed. The [frozen solution](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/Solution.lean)
uses its own re-proof of the relevant counting engine; the paper
does not import either external ETH preprint as an axiom. The
authors report the usual three Mathlib axioms. The present note
checks the statement and its transfer, not a fresh build of the
formal project.

For Shunia, the [author's submitted TeX, Corollary 5](https://hexagonmath.org/api/v1/works/2610.00711v1/source?path=deterministic_factoring.tex)
makes the integer-rounded bound unambiguous:
\[
 C2^{\left\lfloor Cn/(\lfloor\sqrt{\lfloor\log_2 n\rfloor}\rfloor+1)
                   \right\rfloor}.
\]
A PDF-to-text rendering can misplace the nested floor and square
root. The denominator is \(\Theta(\sqrt{\log n})\). Converting
fixed polynomial overhead, a constant number of tapes, or
polynomially many calls on inputs of length at most \(n\) does
not change this exponent scale. That bound is
\(\exp(O(\log N/\sqrt{\log\log N}))\), not a bound of the
form \(L_N[\alpha,O(1)]\) with fixed \(\alpha<1\), and not
a polynomial-in-\(n\) theorem. This comparison is about the
displayed bounds, not a lower bound on any faster algorithm.

Two elementary nonimplications are worth making explicit.
First, the single-machine quantifier pattern by itself cannot
establish the stronger quantitative rate. The numerical rate
\(T(n)=2^{\lfloor n/\log_2\log_2(n+16)\rfloor}\) obeys
\(T(n)\le C_k2^{\lfloor n/k\rfloor}\) for every \(k\), by choosing
\(C_k\) to cover the finite initial segment where
\(\log_2\log_2(n+16)<k\). It is not bounded by
\(2^{C n/\sqrt{\log n}}\) for any constant \(C\).
Second, a uniform time bound does not imply polynomial space
for its witness machine. For example, a finite-alphabet machine
for the constant-zero function can undertake a deterministic
wasteful computation using \(2^{\lfloor\sqrt n\rfloor}\) work-tape
cells before returning zero. It obeys even
\(2^{O(\sqrt n)}\) time, allowing polynomial overhead, and hence
both time scales in the table, but the chosen machine uses
superpolynomial space. Neither example is a lower bound on
the underlying function. In the conventional finite-alphabet
machine model the qualitative time theorem does imply the
trivial subexponential space upper bound \(O(n+T(n))\), not a
polynomial-space guarantee.

## 2. Quantitative transfer to the Shunia theorem

For the only needed part of Akshima et al.,
[version 0.2, Theorem 3 on PDF p. 8 and Lemmas 6–7 on p. 10](https://github.com/bochum-crypto/subexponential-ecdl/blob/1ee44e562b1b9a50ea339f3b8f81112b5a24b96f/subexponential-ecdl.pdf),
the authors' original PDF was read at the pinned commit. It has
523,581 bytes and SHA-256
82e273629b437660607117d5e99f400141ed7aa78b25c6749b03651f42deaa11.
The arithmetic network has fewer than \(1100(d+1)\) edges,
maximum degree below \(136(d+1)^{3/4}\), and deterministic
polynomial-time predicates for \(d\)-bit input blocks. Its
correctness proof uses canonical intermediate values to get
exactly one internal assignment for each legitimate set of
interface values. The graph and predicate descriptions are
generated by the explicit, polynomial-size wiring and local
parameters in that construction. Only this arithmetic theorem
is used here; no claim about other problems in that paper is
imported.

The [OpenAI October 25 source, Theorem D.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex#L16-L50)
has a size parameter \(s\), a budget of \(O(s)\) edges,
degree at most \(\lceil s^{9/10}\rceil\), polynomially many
vertices, and coefficient precision and truncation length
\(O(s)\). Its entry routines may themselves take
\(\operatorname{poly}(s+\mathcal L)2^{O(s^{9/10})}\) time
and must take polynomial space, where \(\mathcal L\) is the
description length. With fixed constants the theorem outputs
the contraction in
\[
 \operatorname{poly}(s+\mathcal L)2^{O(s/\sqrt{\log s})}
       \quad\text{bit time and}\quad
 \operatorname{poly}(s+\mathcal L)\ \text{bit space}.
\]
This is the direct tensor-network theorem, not the different
arbitrary-density CNF corollary with an extra \(\log\log n\)
factor in the exponent.

For applicability to the existing proof, after its prescribed
interface constraints the network still contains the distinct
interface edges, so its edge count \(s_0\) is \(\Theta(n)\).
Subdividing each edge by a two-port equality vertex makes the
graph bipartite with \(s=2s_0=\Theta(n)\) and does not increase
the maximum degree beyond \(\max(2,\Delta)\).
For large \(n\), \(O(n^{3/4})<s^{9/10}\), with fixed parameters;
finitely many lengths are immaterial for the uniform bound.
The network descriptions and entry work meet the polynomial
requirements. In the ordinary exact-count application
\(\ell=1\) and \(P_0=s+1\) suffice: every integer count is at
most \(2^s\). The size-\(s\) upper bound alone would not justify
taking \(P_0=s\): the abstract network with all predicates
identically one has count \(2^s\), coinciding modulo \(2^s\)
with the zero-count network. This toy observation is about
the universal bound, not the potentially smaller precision
needed for any specific problem.

Consequently any polynomial number of the already specified
count queries, with reusable workspaces, retains the displayed
time and space bound. There is no extra factor multiplying
\(s/\sqrt{\log s}\) from testing an interface condition or from
the polynomial number of queries. If only \(s=O(n\log n)\)
were certified, substitution into this theorem would instead
give an upper-bound expression \(2^{O(n\sqrt{\log n})}\);
this observation does not say that such an encoding necessarily
has \(n\log n\) edges or takes that much time.

## 3. An exact source-level obstruction at the leaf cutoff

Here is a narrow two-sided audit of the deterministic evaluator
described in the [pinned contraction proof](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex).
It concerns *literal traversal of all the summands and recursive
calls*, including those that a value-dependent optimization might
avoid. It does not give a lower bound for an arbitrary
implementation, including one with semantic pruning, or the
existence theorem D.1 itself.

Put
\[
 \lambda=\lceil\log_2 s\rceil,\qquad
 H=\lceil s/\lfloor\sqrt{\lambda}\rfloor\rceil,\qquad r=64 .
\]
The [parameter rule](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L73-L108)
makes \(M\le H\) a leaf, where \(M\) is the number of edges in
the current graph. An active call at \(M>H\) has at least one
positive-precision interpolation task. The zero exponent tuple
is included in the mode budget regardless of actual entry
values. For each such tuple there are \(r\) child factors.
Crucially, in the [definition of their graphs](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L484-L527),
there is one child edge for each retained old port of the
corresponding group. Every current edge has exactly two
ports, and every port belongs to one of the groups.
Unused packet slots have no ports. It follows that the sizes
\(M_1,\ldots,M_{64}\) of the 64 children obey the exact identity
\[
       \sum_{g=1}^{64} M_g=2M.
\]
This counts the two ends of an old edge separately even when
they happen to be in the same group: each acquires its own
edge to the packet vertex. Empty groups contribute zero.
No property of the tensor values or the input problem is
used. The source proves \(M_g\le3M/32\) for every \(g\).

If the root is active, follow a largest child of a zero tuple
at every active call. Its size is at least \(M/32\) and strictly
less than its parent's size. At the first leaf reached,
\[
                 H/32< M_{\rm leaf}\le H .
\]
At such a leaf the source's
[time analysis](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex#L557-L600)
prescribes direct summation over every Boolean edge assignment.
That one call alone charges at least \(2^{M_{\rm leaf}}\)
assignment visits. In particular, for root size \(\Theta(s)\)
and polynomial-size descriptions, the literal evaluator has,
between this lower bound and its own proof's upper bound,
\[
                 2^{\Theta(s/\sqrt{\log s})}
\]
cost in the model charging at least one step per visited
assignment. With a linear-size problem encoding this rate is
on the \(n/\sqrt{\log n}\) scale in the outer input length.
It is not an estimate of a concrete crossover.

Separately, the source upper bound on the number of admissible
weighted mode tuples at depth \(d\) has log-cost
\(O(M/\sqrt{u_d})\), with \(M\le O(s8^{-d})\) and
\(u_d=\Theta(\lambda/2^d)\); summing the log-cost bounds over
depths contributes \(O(s/\sqrt{\lambda})\). The worst allowed
old-entry cost \(2^{O(s^{9/10})}\) is of lower order in the
exponent. Thus both the mode-branch upper cost and the direct
leaf scale occur in the published upper analysis. The argument
above identifies an actually visited leaf on the latter scale
for the literal cost model; it does not infer a lower bound
from the overestimate on the total number of mode tuples.
Depth-first accumulation, bounded descriptions, and polynomial
precision explain why this time cost does not force exponential
space in the October 25 theorem.

This is distinct from the
[existing Rudich–Rousseau command-width audit](rudich-rousseau-uniform-counting-width.md),
which concerns a different engine, with the
\(11/12\) recurrence and a different bottom enumeration.
[Shunia, concluding paragraph](https://hexagonmath.org/pdf/2610.00711v1)
already identifies linear size as necessary to transfer the
stated upper expression. [Dias–Lima, Proposition 4.1 and
Appendix B](https://arxiv.org/pdf/2611.00517v1)
analyze constants of the certified bound and the mode count
when its envelope is attained. Their claimed barriers for the
clause-product interpolation scheme are expressly not lower
bounds for Boolean contraction. The observation here uses
mandatory port accounting to lower-bound a literal leaf visit,
independently of how many modes meet that envelope.

## 4. Evidence conventions

The two named papers are identifiable as Hexagon preprints
in their own bibliographic records (Rudich–Rousseau dated
29 October; Shunia's manuscript dated 30 October and indexed
by Hexagon on 2 November). By contrast, the older
[Harvey](https://doi.org/10.1090/mcom/3658) and
[Harvey–Hittmeir](https://doi.org/10.1090/mcom/3708) benchmarks
appear in *Mathematics of Computation*. This audit did not locate
a journal- or conference-refereed version of either title as
of 30 November 2026. A public Lean proof, including a
separate two-kernel replay of an exact machine-time statement,
is strong evidence about that specified theorem and not the
same thing as journal review. It does not by itself certify
the different proof chain or the separate space bound in
Shunia's preprint. The two machine-rate claims here are not
a ranking of all other late-2026 manuscripts.
