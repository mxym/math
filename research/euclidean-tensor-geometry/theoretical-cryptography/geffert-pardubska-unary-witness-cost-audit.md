# Unary witness positions and costs in Geffert–Pardubská

This audits the unary input, work-space and witness conventions in
[Geffert–Pardubská, RAIRO 47 (2013), 241–259][GP].
It does not give a binary factoring algorithm.

## 1. The three different outputs, and one branch-space correction

For \(N\ge2\), the input is \(1^N\) between two endmarkers, not the
binary representation of \(N\). Work space does not charge the input-head
position or (in the deterministic model) the single input pebble.
Section 2, p.244 permits placing, sensing and removing the pebble
at the input cell currently scanned.

The deterministic construction following Corollary 4.4, p.254 leaves
the **pebble** at the position of the smallest divisor \(>1\); the
last input cell encodes \(N\) itself for a prime. This is not a
query for a compressed binary answer. The optional write-only tape
there emits \(N\) **divisibility indicator bits**, not the list of
prime factors in binary. The output tape is not part of the claimed
work-space bound, but writing that vector takes at least \(N\) steps
in the usual one-symbol-per-step model.

The alternating convention in §4.2 and Corollary 4.7 differs:
a proper divisor \(X\) is represented by a halting input head at
position \(X\) on some branch of some accepting subtree. The
quantifier is per \(X\). It does not say that one accepting subtree
shows every \(X\), or that an arbitrary accepting branch shows a
divisor. The same proof convention applies when the paper discusses
a single self-verifying machine with both verdicts (§5, p.257).

Section 2 distinguishes **accept space** (all branches of every
accepting proof tree are bounded) from **strong space** (every
computation path is bounded, regardless of acceptance). Some prose
at the ends of Lemma 4.5 and Theorem 4.6, pp.255–256, extends the
\(O(\log\log N)\) bound to rejecting subtrees. That extension cannot
hold for the written guess-and-count construction: the guessing
phase expressly permits choosing input position \(g=N\) and then
stores its binary count before checking it. That path uses
\(1+\lfloor\log_2 N\rfloor\) counter bits and thus
\(\Omega(\log N)\) work cells on a fixed alphabet. For all
sufficiently large \(N\), it is a wrong guess since the correct
\(g(N)=p_{m'}\le p_m<N\), by Lemma 4.1 and (3.7)–(3.9). This is consistent with p.257,
footnote 9, which explicitly allows a wrong guess to use
\(\log N\) space. The **accept-space** theorem and divisor-witness
claim do not need the stronger sentence. This is not a claim
that every possible construction must use large rejecting space.

## 2. The cost forced by a physical unary tape

Put the input head initially at the left endmarker, at position 0,
and the right endmarker at position \(N+1\). The machine is fixed,
uses one-step head moves, has no length parameter, and observes
the input tape only at its head.

**Endmarker observation.** Every halting deterministic decision
run for unary primality or compositeness reads the right endmarker,
on every input \(1^N\) with \(N\ge2\). Likewise, every finite
accepting proof tree for either of the two languages has a branch
that reads it.

For the deterministic claim, otherwise all observed input symbols
are the same on every longer unary input. Since the pebble acts
only at scanned positions, it does not change this prefix argument.
The same trace would give the same verdict on all longer inputs,
but there are both arbitrarily large primes and arbitrarily large
composites. For the alternating claim, transplant the whole finite
accepting tree to a longer input: at every visited configuration
the local transition relation is identical, including the set of
universal successors. It remains accepting on an input of the
opposite status, which is impossible.

Consequently the deterministic time, and the maximum branch length
of **each** accepting tree, are at least \(N+1\) in the left-marker
convention. This is a statement about some branch of the tree; the
particular leaf carrying the output mark need not lie on that branch.
For a binary input of bit length \(b\), \(2^{b-1}\le N\), so a literal
step-for-step virtual execution inherits an exponential number of
source transitions. This says nothing about the time of unrelated
machines that can inspect the binary digits of \(N\) directly.

There is an elementary useful upper envelope also. With at most
\(s=O(\log\log N)\) work cells on a fixed alphabet, the bounded work
tape and its head have \(\exp(O(s))\) possible descriptions.
The choice of input-head position has \(N+2\) possibilities; the
pebble has at most \(N+3\), including “not placed.” Therefore the
deterministic construction has at most
\(N^2(\log N)^{O(1)}\) core configurations, and cannot repeat a
core configuration on its halting run. A write-only forward output
that provides no feedback does not affect this argument. The
resulting bound counts source transitions, not bit operations of
an implementation. In a literal binary configuration description
the input-head and pebble coordinates need \(O(\log N)\) bits;
their storage did not count as work space in the unary model.

## 3. Marked proof height is a two-status quantity

On a fixed input, truncate an alternating configuration graph by
declaring a transition outside the allowed \(s\) work cells to
lead to a rejecting sink. No accepting \(s\)-bounded tree is lost
or introduced. This graph (without a pebble) has
\[
 C=N(\log N)^{O(1)}
\]
configurations at the space scale in [GP]. Mark a prescribed set
of accepting leaves, for example those with head position \(X\).
For an arbitrary finite graph with \(C\) configurations and
nonempty successor lists at internal nodes, the following holds:

* A configuration admitting any finite accepting tree admits
  one of height at most \(C\).
* A configuration admitting an accepting tree with a marked
  leaf admits one of height at most \(2C\). This is an
  **existence** bound for the shortest proof of that kind,
  not a cap on every possible accepting computation tree.

The standard unmarked least-fixed-point method is from the
configuration interpretation of alternation; see [Chandra–Kozen–Stockmeyer,
§2 and the proof of Theorem 3.3][CKS]. To track the witness, use two sets
\(U_k,V_k\): configurations having respectively an accepting tree,
or an accepting tree with a marked leaf, of height at most \(k\).
Start at \(k=0\) with accepting terminals and marked accepting
terminals. At an existential node use one child in \(U_k\), or
one in \(V_k\) for the marked case. At a universal node use all
children in \(U_k\), and additionally require at least one child
in \(V_k\) for the marked case. This rule is exact by joining the
corresponding child trees, and the sets are monotone in \(k\).
There are at most \(2C\) additions across both sets, so either a
round adds a status or the fixed point has already been reached.
The unmarked case needs only \(C\) statuses.

One cannot in general replace \(2C\) in the marked statement
by \(C\). For \(k\ge1\) take a chain
\(e_1\to\cdots\to e_k\to e_0\); at \(e_0\) an existential node
chooses either an ordinary accepting leaf \(A\) or a universal
node \(U\). The successors of \(U\) are a marked accepting
leaf \(M\) and \(e_1\). There are \(C=k+4\) configurations.
From \(e_1\) the shortest unmarked acceptance has height \(k+1\).
To have a marked leaf, some visit to \(e_0\) must take \(U\).
Even on the first possible visit, the second successor of \(U\)
requires another traversal of the chain followed by a step to \(A\).
Thus the shortest marked proof has height \(2k+3=2C-5\).
The example with a root existential node choosing between two
differently marked accepting leaves also shows why an existential
claim per mark is not a simultaneous claim.

As a fixed check, an independent enumeration of possible
leaf-mark sets at each height agrees with the two-status recurrence
for all 4,913 graphs on three labelled states with terminals
accept/marked-accept/reject or a nonempty existential/universal
successor subset (39,304 height checks). The example above gives
the exact height pairs \((2,5),(3,7),(6,13),(10,21)\) for
\(k=1,2,5,9\).

For the unary theorem, this analysis bounds the height of a
small proof realizing **one prescribed valid mark** between the
endmarker lower bound and \(2N(\log N)^{O(1)}\). It does not
convert alternation to sequential bit time at that height,
require a single tree proving all marks, or produce a
binary factorization. The elementary configuration and
prefix arguments are independent of the paper's arithmetic.

[GP]: https://www.numdam.org/item/10.1051/ita/2013038.pdf
[CKS]: https://people.cs.umass.edu/~immerman/cs601/alternation.pdf
