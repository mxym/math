# Recover hidden affine Gaussian guards by contraction support rank

A low-codimension affine chart can make every fibre of a
signed phase quadratic, even when no small coordinate
guard set works. This note gives a deterministic way to
**find** such a chart when an explicit exterior support
gap holds for the top form. It applies to all fixed
degrees, including cubic Boolean path phases, with at
most \(n2^k\) exact membership tests for \(k\) guard bits.
The complete ANF is then verified in the recovered
chart and only signed Gaussian sums are used, at the
true circuit scale. The rank-gap condition is a promise
on this structured subclass, not a theorem about
arbitrary BQP circuits.

## 1. An invariant test for free directions

Let \(\deg F=D\ge3\), and put
\(\Omega=F_{\mathrm{top}}\in\bigwedge^D V^*\),
\(V=\mathbb F_2^n\), by the usual square-free
degree-\(D\) coefficients. As in the
[two-guard calculation](FactorAffineQuadraticGuards.md),
the degree-\(D\) part transforms under linear
coordinate changes as an exterior form: repeated
coordinates after substitution contribute only
lower Boolean degrees.

For an exterior form \(T\), define its **support
dimension** as the minimum dimension of a subspace
of \(V^*\) whose exterior power contains \(T\).
It equals the rank of
\[
                    v\longmapsto \iota_v T .
\]
Indeed, in a basis beginning with the kernel of this
contraction map, the coefficients of all terms
involving any of those first directions vanish.
Thus \(T\) belongs to the exterior power of the
annihilator of the kernel. Conversely every
subspace supporting \(T\) annihilates into that
kernel. This both proves the minimal dimension
and gives its deterministic computation by binary
elimination on the coefficient rows. Contraction
and restriction to a smaller variable space are
ordinary linear operations on exterior forms;
restriction cannot increase their support dimension.

Suppose \(W\subseteq V\) has codimension \(k\)
and \(F|_{x+W}\) is quadratic for **every** \(x\).
Write \(A=W^\perp\subset V^*\) for its \(k\) guard
covectors. In a coordinate system adapted to these
guards, each degree-\(D\) term contains at least
\(D-2\) guard factors. Otherwise the coefficient
of a free monomial of degree at least three would
be a nonzero function of the guard assignments.
For any \(v\in W\), contraction of \(\Omega\) by
\(v\) preserves those guard factors and removes
one free factor. Group the terms with exactly
\(D-2\) guard factors by their guard support:
for each support the remaining factor is a
single linear form on the free coordinates.
Terms with \(D-1\) guard factors contract to
all-guard terms. This proves
\[
 \operatorname{suppdim}(\iota_v\Omega)
          \le T_k:=k+\binom{k}{D-2},\qquad v\in W.                \tag{1}
\]
Use the usual convention for the binomial coefficient
when \(k<D-2\) (no genuine degree-\(D\) all-fibre chart
can then exist).

Here is the sufficient *separation promise*:
\[
       \operatorname{suppdim}(\iota_v\Omega)>T_k
                                  \quad\text{for every }v\notin W. \tag{2}
\]
Under (1),(2), an exact contraction support rank test
answers membership in the hidden \(W\), without
receiving either a basis of \(W\) or its covectors.
For \(D=3\) this merely asks for the binary polar
rank of a contraction two-form and \(T_k=2k\).
Whether all outside directions satisfy (2) is not
assumed efficiently decidable; instead an algorithm
given the promised inputs recovers the chart, and
always directly verifies any chart it returns.

## 2. A complete reconstruction under that promise

Given access to the rank test, search for bases of \(W\)
and of a complement. Process standard coordinate
directions \(e_i\) in order. Maintain representatives
\(v_1,\ldots,v_t\) whose classes are independent in \(V/W\).
For the next \(e_i\), test all \(e_i+\sum_j c_j v_j\),
\(c\in\mathbb F_2^t\), for membership in \(W\).
If one lies in \(W\), record that vector as a new
basis vector of \(W\); otherwise append \(e_i\) to
the representatives. Under the promise the class
either has exactly one matching representative sum
or is not in the current span. At most \(k\)
representatives are needed. Each newly recorded
vector, or new representative, is \(e_i\) plus
earlier directions. Thus the resulting \(n\)
vectors are a basis of \(V\), and the recorded
vectors lying in \(W\) give its full basis.
This uses at most \(n2^k\) tests, rather than
enumerating all \(n\)-variable directions or all
codimension-\(k\) subspaces.

If at any time the representative count exceeds
the specified \(k\), return no chart from this
method. At the end substitute the basis into the
**full** ANF, and require that every monomial now
has free degree at most two. This proves the
all-fibre claim without enumerating the guard
values in the verification, even on an input
that did not satisfy (2). It is essential to
verify the lower-degree terms too. For example,
adding a pure free cubic to a top-separated
quartic leaves all the rank tests unchanged but
can invalidate the recovered chart.

In a verified chart, enumerate the at most \(2^k\)
guard responses, compute a normalized signed
quadratic Gauss sum on each fibre, and use their
uniform weights and the exact original multiplier
\(\Gamma'\) in \(\beta=\Gamma'\mathbb E(-1)^F\).
Zero radical branches, all quadratic signs, and
the case of exponentially large dyadic
normalization are included. No guard assignment
is reported as the original circuit value.
At fixed \(D\) the bound is
\(2^k\operatorname{poly}(n,\text{written size})\)
binary operations and polynomial-bit arithmetic
per term. It is deterministic polynomial time
when \(k=O(\log(\text{written size}))\). A family
of compiled circuits may use this exactly at
its physical \(Z\)-bias, not at a fixed
tolerance for the raw phase. The required
uniform chart and gap are not known for every
compiled circuit.

For background compare degree-drop structure in
[Carlet–Feukoua–Sălăgean](https://doi.org/10.1007/s10623-025-01702-z).
In degree three the Hessian slice threshold \(2k\) and
rank-profile recovery of randomly planted independent
spaces by sampling are prior [Algorithm 1 and Theorem
67](https://arxiv.org/html/2609.39918v1); that work's
Theorem 41 also gives the Gaussian branching once a cubic
independent space is supplied. The present distinction
is support dimension for general fixed degree, and
deterministic coset-basis extraction under the stated
pointwise separation promise. There is no priority
claim for the cubic rank indicator or the known-chart
Gaussian branching. There is no claim of a general
recognition of maximum Gaussian fibres. At the
absolute minimum possible \(k=D-2\), one can
instead recover candidates without a gap: every
guard covector must exterior-divide the top form.
Its common wedge annihilator has dimension at
most \(D\); enumerate its finitely many
\((D-2)\)-subspaces and check the full ANF. This
is the fixed-degree version of the
[two-guard quartic argument](FactorAffineQuadraticGuards.md).

## 3. Positive dense families and a physical gap

Take \(k\ge2\) independent guard parities
\(A_0,\ldots,A_{k-1}\), each the parity of
\(g\) fresh bits. For each \(i\ge1\), give it a
disjoint private data block of \(2p\) bits with
a matching quadratic \(Q_i\) of polar rank \(2p\).
Use the quartic phase
\[
                         F=\sum_{i=1}^{k-1} A_0 A_i Q_i .
\]
The common kernel of the parities is a valid
all-fibre direction space. To see the exact
gap (2), let \(v\) have a nonzero guard response.
For some \(i\), at least one response to \(A_0,A_i\)
is nonzero. In \(\iota_v\Omega\) there is then
the term \((A_0(v)A_i+A_i(v)A_0)\wedge Q_i\).
Restrict the argument space of this three-form
to the private block \(i\) and one guard direction
on which that nonzero linear combination is one.
Other private blocks vanish, and any term with
two guard factors vanishes in the one-dimensional
guard restriction. What remains is one guard
covector wedged with the full matching two-form
of support dimension \(2p\), of total support
dimension \(2p+1\). Thus if \(2p+1>T_k\), all
outside directions pass the strict separation,
no matter what their private coordinates are.
The invented membership test therefore recovers
all \(k\) dense parity conditions automatically,
including after affine mixing of the inputs.

A coordinate guard set needs at least
\(2\min(g,p)\) coordinates: in a single edge
\(A_0 A_i Q_i\) choose that many independent
requirements by pairing distinct coordinates of
each guard with distinct private matching pairs.
There are \(\min(g,p)\) disjoint quartic supports,
and every support needs at least two guarded
coordinates. These monomials are not cancelled
by other blocks. Taking \(g,p\) large separates
this cost from the recovered \(k\) affine bits;
it is only a coordinate lower bound for this
written phase, not an algorithmic lower bound.

This phase is a real diagonal circuit, using
reversible parity computations, controlled
Boolean products, and uncomputation, or the
[coherent quadratic work gauges](FactorQuarticPrincipalRank.md).
Its one-bit interference with the identity has
positive physical bias
\[
                  \frac12+\frac12
                   \left(\frac{1+2^{-p}}2\right)^{k-1}>\frac12 .
\]
Condition on \(A_0\): the zero case is constant
and the one case is a product of independent
matching averages over the other guards and
private data. The sign flip gives the opposite
decision gap. There is no postselection, and
the dynamic chart preserves the entire bias.

A cubic family also exhibits the same rank
principle: use \(\sum_i A_i Q_i\) with disjoint
matching blocks. For an outside direction
restrict its contracted two-form to one private
block whose guard response is nonzero. It has
rank \(2p>2k\) when \(p>k\). The exact signed
bias is a product of the matching averages, and
the algorithm recovers the hidden affine chart
without requiring it to be visible in the ANF.

## Replay

Run `python3 verify_factor_exterior_guard_recovery.py` in
the full research directory in normal Python mode.
It checks six exact cubic or quartic examples
through 115 variables, up to six recovered guards
and hundreds of rank-separation evaluations; it
computes their signed values with Gaussian sums.
It also tests all directions after 35 invertible
linear coordinate changes, recovers each hidden
chart, and rejects a false chart whose top signal
survives but whose lower cubic violates the guard
requirement. The scope is exact structured guard
discovery, not the unresolved general compiler.
