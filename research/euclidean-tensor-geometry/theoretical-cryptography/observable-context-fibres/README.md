# Observable state compression for tree evaluations

A small set of possible observations does not mean there are few partial
evaluations or few representations of each observation. A partial value
only needs to be kept distinct when some feasible outside completion can
distinguish it.

For finite tree evaluations over one explicit number field, use two linear
span passes to select actual distinguishing contexts. The exact quotient
has at most r^h states per local label, where r is the actual number of
different observations and h is the computable number of contexts needed
(up to the local vector-space dimension). This cardinality bound is sharp.
The resulting DAG gives exact counts, tests uniqueness, and supports
ranked retrieval in all observation fibres at once.

A second arm handles ordered invertible matrix products on nonsplit local
rational algebras in time polynomial in the actual r. It uses cancellation
and a Galois-orbit bound; no common splitting field, reality assumption,
or supplied support bound is needed. Scalar additive observations are a
special case.

[Proof](PROOF.md) | [Prior work and scope](UPSTREAM.md) |
[Exact finite checks](RESULTS.txt)
