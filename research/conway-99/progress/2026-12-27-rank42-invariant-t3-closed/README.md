# All equal shores at rank seven, t=3, are excluded inside X itself

Zhang, Yongxian. Retain the selected rank-42 E=C=212, true (u,m,n,r)=(35,1,36,7) setting, C=N_O(p), F=f(C), t=3. We exclude the entire case C=F. The one-intersection and two-intersection cases have separately been excluded; disjointness is now necessary for t=3. This note does not exclude disjoint shores.

Let X be the original 36-site set. At every x∈X with h neighbors in X, let τ_x be the number of edges among those h neighbors. There are binom(h,2)−τ_x nonadjacent pairs among its neighbors. Each has a unique other common neighbor z (besides x); these z are distinct since x and each z already have their two common neighbors and z cannot be adjacent to x. At most |X|−1−h of those z are in X. Hence x is the unique inner common neighbor of **at least binom(h+1,2)−|X|+1−τ_x** nonadjacent pairs in X. This is also valid for partial stars (no assertion all neighbors lie in X). Summing positive parts over centers gives a further global refinement.

At p the values are h=11, τ_p=4+δ where δ=e(C)∈{0,1}; the complete matching of its fourteen neighbors proves τ_p by splitting pairs across U=N_X(p) and C. Thus R_X≥27−δ. On the other hand, if C=F the [published equal-shore reduction](https://github.com/mxym/math/commit/690c1513392a044f85edb48db03f00a2db0b1c49) leaves 34 signed residuals, with only five distinct (e_X,T_X). The exact integer joint spectrum/run of each 36-set gives the maximum possible R_X=(M−2e)/2−3T−4C4 (see the [one-overlap open-pair proof](https://github.com/mxym/math/commit/848991e50a1c66f3276ee8bd4b4ff1a2300c320a)):

| (e_X,T_X) | (118,6) | (119,6) | (119,7) | (120,8) | (121,9) |
|---|---:|---:|---:|---:|---:|
| maximum possible R_X | 0 | 15 | 2 | 3 | 5 |

Every upper bound is below 26. No sign realization, shape of C, or ordering of identically-sized shores is implicitly assumed. Run `python verify.py path/to/2026-12-26-all-minus4-six-at-least33 path/to/equal-shore-spectral-verifier`; the second path is the source published in 690c151. It reconstructs all 34 retained keys from that theorem's previously certified price ledger and recomputes each displayed maximum, with standard-library integer arithmetic.