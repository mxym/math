# Weighted finite projection stability

For arbitrary real atom weights and a fixed support-size cap, a finite list of linear pushforward observations is injective if and only if it compares to the full Wasserstein distance with a uniform lower Lipschitz bound, for every transport exponent. The proof uses a shared-marginal polytope for all plans and finitely many linear coincidence kernels. It gives an exact rational criterion and bounded-bit rational witnesses of ambiguity.

In addition, almost every list of O(d log(s) log log(s+2)) scalar directions separates all laws on at most s points of R^d, with no restrictions on the weights. A weighted-degree-one version of the colored graph argument makes the number of vertices depend on support size, not rational mass denominators. In fixed dimension the same polylogarithmic order, at a larger support cap, gives stable comparison even against an unrestricted competitor and a rational LP decoder on an explicit grid. The elementary switching lower bound is included with standard credit.

See PROOF.md, UPSTREAM.md and RESULTS.txt. The results concern abstract finite laws; the exact polynomial-time inversion is for fixed dimension and exact rational observations, not an algorithm for noisy data or a fixed-dimensional Euclidean feature embedding.
