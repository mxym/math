# Variance-relative tree-law approximation

A rational tree observation can have exponentially many exact outputs.
This algorithm builds a small discrete approximation using only the
directions observable through the exterior second-moment form. It
clusters in relative-size shells and replaces each cluster by its
exact weighted centroid. The full output then moves by conditional
expectation, so squared errors add rather than accumulate as a
worst-case product of operator norms.

The output keeps the original mean, is smaller in convex order,
and has quadratic Wasserstein error at most epsilon times the
original standard deviation. The difference of exact second moments
certifies the squared error of its particular coupling. Runtime
depends on the observable rank and accuracy, not on the exact output
range cardinality or the numeric value of a worst-case output bound.

[Proof](PROOF.md) | [Prior work](UPSTREAM.md) | [Exact finite checks](RESULTS.txt)
