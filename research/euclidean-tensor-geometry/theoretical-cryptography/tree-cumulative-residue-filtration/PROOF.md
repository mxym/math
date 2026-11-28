# Cumulative size filtration for finite-ring tree observations

## 1. Model and results

Let \(R=\mathbf Z/M\mathbf Z\) for a supplied binary integer \(M\ge2\),
not necessarily prime. A finite ranked alphabet has explicit local
multilinear maps
\[
       A_\sigma:(R^d)^{k_\sigma}\longrightarrow R^d.
\]
Input lists the \(d^{k_\sigma+1}\) coefficients and the
\(k_\sigma\) argument slots for each symbol; a nullary is a
fixed vector. Ranks are not assumed constant, but no tensor
or argument list is given by a succinct larger encoding.
An ordered finite tree \(t\) is evaluated bottom up to \(v_t\in R^d\).
Each symbol has a supplied nonnegative binary cost \(c_\sigma\),
and \(c(t)\) is the sum of its node costs. Repeated identical
subtrees count with repetition. Use the expanded number of nodes
as an auxiliary second cost, denoted by \(|t|\), not the size
of any encoding of the tree.

For every nonnegative integer \(N\), define the cumulative module
\[
  U(N)=\operatorname{span}_R\{v_t:c(t)\le N\}.
  \tag{1}
\]
This is an output module, not a list of the individual attainable
vectors. A linear observation means a supplied row \(\lambda\),
evaluated as \(\lambda(v_t)\in R\).

**Theorem.** There is a deterministic polynomial-bit algorithm,
without factoring \(M\), giving one list of at most
\(\lfloor d\log_2 M\rfloor\) actual witness trees in directed acyclic
graph form and their associated vectors and binary costs.
Every prefix cut by \(c(t)\le N\) generates (1), for every binary
\(N\). In fact the algorithm produces the corresponding
two-component lexicographic filtration for \((c(t),|t|)\).
This is not two independent ceilings. The total length of the
list encodings is polynomial in the explicit input, even when
some minimal expanded trees are exponentially large.

In particular the algorithm computes, at any such budget, the
positive gcd of \(M\) and every attainable scalar residue.
For each supplied divisor \(D\mid M\), it finds, or rules out,
a true tree with \(\lambda(v_t)\not\equiv0\bmod D\) at **minimum**
expanded cost, and at minimum expanded size among trees of that
cost. It outputs a succinct witness, not an expanded tree or a
witness minimizing the number of distinct subtrees.

Two changes in the budget model give different decision problems:

* Exact expanded size, given in binary, with the same test of a
  nonzero scalar residue is NP-complete already for a fixed
  ranked alphabet of two nullaries, one unary and two binary
  symbols, \(M=2\), unit node costs, and deterministic one-hot
  transitions. Such transitions send every tuple of basis vectors
  to zero or to a single basis vector, and the observation is a
  single designated coordinate. The result is stated for that
  restricted deterministic class; we do not infer NP membership
  for arbitrary weighted models.
* With independent ceilings on **two** additive nonnegative binary
  costs, the decision version is again NP-complete on deterministic
  one-hot transitions over \(M=2\), even on a fixed ranked alphabet
  of eight symbols and fixed positive costs in both coordinates:
  only \((1,1),(2,1),(1,2)\) are used. This differs from ordering
  the lexicographic pair used in the algorithm, which has a single
  total-order cutoff.

## 2. Weighted generator filtering

Order pairs \(k(t)=(c(t),|t|)\) lexicographically, first coordinate
first. Addition of a fixed pair preserves order. A proper child of a
node has strictly smaller key: costs are nonnegative and the parent
has at least one extra expanded node, even when all these costs
are zero. The pair set is well ordered.

For a finite list of labelled vectors in \(R^e\), each with one
key, the **filtered list** is obtained by sorting by nondecreasing
key and keeping a vector only if it lies outside the \(R\)-span
of earlier kept vectors. At any cutoff the kept prefix spans
exactly every original vector up to that cutoff. Ties are harmless
as long as the cutoff includes the entire tied batch. Each addition
strictly increases a submodule, so the number kept is at most
\(\lfloor e\log_2 M\rfloor\): the ambient additive group has
\(M^e\) elements, and a strictly larger subgroup has at least twice
the cardinality. This bound does not treat \(R\) as a field.

Membership and basis changes in a module over \(R\) are exact:
lift its input generators to \(\mathbf Z^e\), add all \(M\) times
the unit coordinate vectors, and compute an integer Hermite
normal form. The inverse image lattice thereby specifies the
original module. Integer HNF algorithms are polynomial in the
bit sizes; there is no division by a prospective unit of \(R\).
The compressed representatives and all matrix arithmetic can
be reduced modulo \(M\). Observations can be taken on the original
kept witnesses instead of on lattice basis vectors.

The filtering rule also handles **many ordered factors** without
listing their full Cartesian product. Suppose a current list \(S\)
of actual state vectors has a key for each vector. For any rank
\(k\), consider the pure tensors
\[
          g_{i_1}\otimes\cdots\otimes g_{i_k},\quad
          g_{i_a}\in S,
\]
keyed by the sum of their \(k\) keys. Start with the scalar \(1\)
at key \((0,0)\) for \(k=0\). For each next slot, multiply the
kept prefix tensors by every member of \(S\) on the right, add
their keys, and apply the filtering rule in \(R^{d^j}\) after the
\(j\)-th slot. Store pointers to the original factor tuple with
every kept tensor. This preserves exactly the span of the full
tuple list at every key cutoff: for any specific final factor,
expand the earlier prefix tensor in kept prefix tensors of key
no larger than that original prefix key. Multiplying all terms
by this factor preserves their cost order, and tensoring is
linear on the prefix space. Conversely each kept tensor is a
genuine pure product of available factors. This proves the
claim by induction, including composite \(M\).

There are at most \(\lfloor d^j\log_2 M\rfloor\) kept tensors at
stage \(j\). Constructing a stage takes at most the prior kept
count times \(|S|\) before filtering, not \(|S|^j\). Since every
\(d^j\), \(0\le j\le k\), is bounded by the explicit tensor size,
this procedure is polynomial even when the rank varies with the
input. On reaching all \(k\) slots apply the flat \(R\)-linear
map induced by \(A_\sigma\). At every key cutoff the resulting
images span the images of **all** tuples up to that cutoff.
For root candidates add \(k_\sigma^{\rm root}=(c_\sigma,1)\)
to the key of the tuple. Nullaries are handled directly. Order
of slots is never permuted.

## 3. Greedy construction from actual trees

Begin with an empty list, whose module is \(U=0\). In each round
generate the root candidate lists from §2 for each symbol using
the currently kept states as possible children. Pick an image
outside \(U\) of smallest key, if any. Append its actual root
to the list, with ordered pointers to the child witnesses used.
Update \(U\) by adjoining that image, and repeat. This may
recompute the finite tensor filters each round. If no candidate
is outside \(U\), stop.

We prove the central assertion: the chosen key at each round is
the **least key of any actual tree whose state is outside the
current module**. Necessarily every candidate is an actual tree,
since the tensor truncation kept genuine tuples. For the other
direction, suppose a tree outside \(U\) exists, and choose one
with minimum key \(\eta\). Its proper children have strictly
smaller keys and hence are in \(U\). We need more than that
ungraded assertion: each child can be expressed by kept states
of key no greater than the child's own.

To verify this stronger statement, use induction on the previous
rounds. If a child's key is at least the last accepted key, then
every kept state is allowed. For a smaller child key, take the
first earlier accepted entry whose key was strictly larger than
the child's. The induction assertion at that round says that
all state vectors of this child's key or smaller were already
in the module just before that larger entry, generated only by
keys small enough. In the first round the present argument has
no earlier entries, and any child of smaller key must have state
zero by the definition of \(\eta\); the same claim holds. The
accepted keys are nondecreasing by the induction assertion,
since the ambient prohibiting module only grows. This also
covers any ties and zero states.

Expand the children of that minimum-key tree in their allowed
kept generators. Multilinearity writes its state as a linear
combination of root images from true tuples with key at most
\(\eta\). This implies that some image is outside \(U\).
The filtered prefix tensors preserve the span for the cutoff
\(\eta\) after adding the fixed root key, so some explicit
candidate outside \(U\) is found with key at most \(\eta\).
This proves the minimum-key assertion for the current round.
If no root has such a candidate, the same argument rules out
any remaining tree outside \(U\).

For any cutoff key, take the round just before the first
accepted key strictly beyond it, or the terminal list if there
is none. The minimum-key assertion shows that all genuine states
up to the cutoff are already in that prefix span. Every prefix
member is a true state up to that cutoff, giving the other
inclusion. The single cost cutoff can be understood directly
by retaining all entries with first coordinate at most \(N\);
it includes every expansion size at that cost. This proves
(1) and the lexicographic refinement without running the
algorithm again for each \(N\).

There are at most \(\lfloor d\log_2 M\rfloor\) rounds adding
a root. Each adds one directed acyclic graph node, with
at most the supplied arity many pointers to earlier nodes,
allowing repeated child pointers. Every node and arrow is of
polynomial representation size. To bound the binary key size,
let \(k_{\max}\) be the maximum input rank and \(C\ge1\) bound
all node costs. After \(j\) accepted nodes, their expanded sizes
are at most \((1+k_{\max})^j\) when \(k_{\max}\ge1\), by the
root recurrence \(1+\sum|\text{child}|\); with no positive rank
sizes are \(1\). Costs are at most \(C\) times that bound.
Even the unaccepted immediate tuple candidates require only
one more such bound. Thus the bit lengths of keys, all HNF
work, and the explicit tensor arithmetic in §2 are
polynomially bounded, including for zero costs. With no
nullaries the list is empty, as there are no finite trees.
For a sharp unfolding test already on one-hot binary trees,
use just L producing q_0 and B(q_i,q_i) producing q_(i+1)
for i<r. A tree producing q_r has exactly 2^(r+1)-1 nodes,
yet the repeated-child DAG has r+1 vertices.

Reducing a row modulo \(M\) and taking a gcd of \(M\) and its
selected prefix readouts returns exactly the gcd of all attainable
readouts: taking a module span does not change the ideal generated
by the row values. Similarly, for \(D\mid M\) the row map modulo
\(D\) is linear. The first selected witness on which it is
nonzero, if any, has minimum key for that failure. A smaller
nonzero tree could not be in the span of earlier row-zero
witnesses. The chosen DAG can be evaluated directly modulo
\(M\) and its expanded key by additive recursion, without
materializing the expanded tree.

A bounded denominator corollary is useful. Suppose a rational
tree readout \(f\) comes with an explicit input finite-ring model
for \(E f(t)\bmod M\) for a known positive multiplier \(E\).
Interpret this as, for all \(t\), a rational reduced denominator
of \(E f(t)\) coprime to \(M\), and the given model computing
its modular residue. Let \(E_M\) be the \(M\)-supported part
of \(E\), obtained by repeated gcd stripping, and assume
\(E_M\mid M\). The \(M\)-supported part of the cumulative
least denominator of \(f\) is
\[
              E_M/\gcd(E_M,G(N)),
\]
where \(G(N)\) is the gcd just computed for the model. This
is because \(v_p(G(N))\) is the minimum of \(v_p(M)\)
and the minimum observed \(v_p(E f(t))\) under the budget,
for each \(p\mid M\). The truncation is harmless since
\(v_p(E)\le v_p(M)\). Empty collections give \(G(N)=M\).
We do **not** claim a polynomial computation of the promised
integral finite model from a general rational tree series.

## 4. A fixed alphabet obstruction for exact size

Use Subset Sum on positive binary integers \(a_1,\ldots,a_s\)
and a binary target \(T\). The rank alphabet below has exactly
two nullaries \(L,S\), one unary \(U\), and two ordered binary
operators \(B,J\). Every node has unit weight. We describe
deterministic one-hot partial transitions; remaining basis
tuples go to zero and all operations extend multilinearly
over \(\mathbf F_2\). A valid state of a true tree is therefore
always zero or a basis vector.

First build a polynomial-size shared state dictionary \(q_n\)
with exact-size representatives for \(n=1,a_1+1,\ldots,a_s+1\)
and the smaller sizes recursively needed. Set \(L\mapsto q_1\).
For \(n=2\) if needed set \(U(q_1)\mapsto q_2\). For odd
\(n=2k+1\ge3\), use \(B(q_k,q_k)\mapsto q_n\). For even
\(n=2k+2\ge4\) first obtain \(q_{n-1}\) by that odd rule
and use \(U(q_{n-1})\mapsto q_n\). Each requested size introduces
at most two sizes before reducing to a roughly half-sized
problem, so only polynomially many states are required. Equal
integers \(n\) share the same labelled state \(q_n\). This
cannot create inconsistent transitions: the label and child
states determine the intended size by the exact size rule.
Induction at the root shows a state \(q_n\) can be attained
only by block trees of expanded size \(n\), and at least one
such tree is provided by the recursive construction.

Introduce disjoint prefix states \(F_0,\ldots,F_s\), using
\(S\mapsto F_0\), and for each \(i=1,\ldots,s\) define
\[
 J(F_{i-1},q_1)\mapsto F_i,\qquad
 J(F_{i-1},q_{a_i+1})\mapsto F_i.
\]
There are no other transitions between blocks and prefixes.
Take the scalar row selecting \(F_s\). Every nonzero tree
corresponds to a prefix taking exactly one of the two choices
per item, and both choices can always be realized. Its size
is precisely
\[
              2s+1+\sum_{i\in I}a_i
\]
for that selected subset \(I\). The initial leaf contributes
one, each join contributes one, and the right block contributes
\(1\) or \(1+a_i\). Thus exact size \(2s+1+T\) has a nonzero
readout if and only if the Subset Sum instance is positive.
The explicit deterministic maps on a binary rank alphabet
are polynomial-size tensors (0/1 entries); the binary
integer computations used in constructing the state set
are polynomial. No coefficient encodes \(a_i\) as a field
element; the numbers are in the expanded **tree sizes**.

For membership in NP in the stated general deterministic
one-hot subclass, build a context-free grammar with one
nonterminal per state and an explicit terminal \(a_\sigma\)
per ranked symbol. For every nonzero transition of \(\sigma\)
from ordered child states \(q_1,\ldots,q_k\) to \(q\), add
\(q\to a_\sigma q_1\cdots q_k\); for a nullary the right
side is just \(a_\sigma\). Start in the designated observed
state. By induction a generated word is exactly the preorder
label word of a tree with that state, and conversely every
such tree produces a word. The Parikh vectors therefore
give precisely the possible count vectors of symbols.
The polynomial-size existential Presburger description of
this Parikh image (Verma–Seidl–Schwentick) with the additional
linear equation summing terminal counts to the binary size
gives an existential Presburger satisfiability instance.
That problem is in NP, proving membership with binary sizing
without a long expanded certificate.

## 5. Independent ceilings, even with small fixed positive weights

Use the same prefix mechanism, but two disjoint colors of
the block dictionary and two color versions of \(L,U,B\).
Construct \(q^{(c)}_{a_i}\) of size exactly \(a_i\) for each
item and each color \(c\). There is one initial leaf \(S\)
and one shared binary \(J\) for prefix construction, giving
eight symbols total: three nullaries, two unary and three
binary. Define \(J(F_{i-1},q^{(1)}_{a_i})\mapsto F_i\) and
\(J(F_{i-1},q^{(2)}_{a_i})\mapsto F_i\). Set every color-1
node's cost vector to \((2,1)\) and every color-2 node's to
\((1,2)\). Both prefix symbols have cost \((1,1)\).
All costs are fixed, positive and independent of the numbers.
If \(A=\sum_i a_i\) and \(x\) is the sum of items using color 1,
the two expanded costs of an accepted tree are
\[
          (s+1+A+x,\qquad s+1+2A-x).
\]
Using ceilings \(s+1+A+T\) and \(s+1+2A-T\) forces exactly
\(x=T\), for all \(0\le T\le A\); obvious out-of-range
instances can be excluded. Thus this decision problem is
NP-hard even with both bounds cumulative, and with no large
symbol costs. NP membership follows from the same grammar
and existential Parikh formula with two linear inequalities.
This argument does not contradict the single scalar or
lexicographically ordered filtration: the feasible vectors
here have a genuine trade-off and no one initial segment in
the lexicographic order describes both ceilings.

## 6. Scope relative to previous methods

Ordinary field-span reachability, a DAG witness for inequivalence,
and context-free compressed membership are established results.
The algorithm here does not claim a new equivalence test for
tree automata over fields, does not select the smallest DAG
representation, and does not say all attainable values
can be listed. What is provided is the **entire cumulative
graded module**, with true expanded-budget witnesses and arbitrary
composite moduli, in deterministic polynomial bit time. The
prefix-tensor filtering bound is what removes the exponent
in the rank for a dense explicit tensor input. The fixed-alphabet
reductions localize precisely which two changes of budgeting
destroy this compression in an otherwise much narrower 0/1
setting. The qualitative rational-tree denominator problem and
the compact binary-length result for associative words are
separate; one cannot substitute the word product-span identity
at exact length for a general tree expression.
