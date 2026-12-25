# A global price for actual 337 dark-projection double fibers: twelve per true 024 line

Zhang, Yongxian

Use good 337 fields (positive on one square diagonal P and negative on the other), so in the absence of *true* 026 this covers all of them, irrespective of rank. Each actual 337 has one positive pair. Let L₂₄ count actual *unoriented* 024 lines, and let d(P) count distinct subsets of the 51 dark sites occurring as negatives of good fields on P. For m(P) such fields,

    Σ_P (m(P)−d(P)) ≤ 12 L₂₄.

Unlike just charging the number of **squares** with an ambiguity, this pays for every actual duplicate pair, including different dark subsets using the same line on one square. More precisely a line on a four-height-three square pays at most 12; a line on an alternating 4/2 square pays at most six. We do not assert either multiplicity is attained.

## Templates and the blind-square restriction

By the [dark-square theorem](https://github.com/mxym/math/commit/23eba5856778320634c79f7d3cd98162093cb7f5) every non-single fiber is exactly a double, its difference is a true 024 with independent shores, and any fixed such difference line supports at most **one** physical square across the entire graph. On that square fix a diagonal P, an orientation for the difference f and the ensuing order of the original 337 pair. Its fields coincide on the four edge mates M and all of the dark region D (51 points); if e of M are negative, the two fields' A-zero sets of size 4+e are disjoint and are the two signs of f on that 20-point P-private region. On the other private region B the two B-negative sets of size 8−e likewise are determined by f. Thus a fixed assignment of M gives a template with all nondark values fixed for **each** endpoint. Distinct double fibers within it correspond to different (9+e)-subsets S of D. Their differences are signed neutral eigenfields supported wholly in D.

The four-height-three square has e=2 whichever diagonal is chosen. Each root p∈P has three varying zero sites in its private wing, and hence exactly one zero mate among its two M sites to make its four zero neighbors. Each h on the other diagonal sees four negative neighbors, precisely three varying negatives in its private wing and one negative in M. Thus the 2×2 square-edge array has one of each in every row and column, leaving just two M templates per choice of P. For the alternating square the height sum on P is 4+e, so the two diagonals give respectively e=0 and e=4; each has just one M template.

Here is a useful height cost for **any** signed-unit neutral field having a square of completely blind sites. If its two shores have size s and e₀ edges each, and W is their total number of same-shore wedges, then

    s²−15s+52 ≥ 9e₀ + W + Σ_{h≥4} binom(h−2,2) n_h.

Indeed the [zero-neighbor height sum](https://github.com/mxym/math/commit/9815e9e8465759fcb6841e068151d8db38a867cc) around each blind vertex is 2s. All of its neighbors are zero, two are other blind corners, and the sum of (height−1) over its twelve outside neighbors is 2s−12. In the four such sums only the four square-edge mates can be repeated, at most twice. Let n_h count zero sites of height h. The sum of the positive parts (height−1) over all zero sites is 12s−99−4e₀+n₀. The extra positive parts from the four mates are at most 4+Σ_{h≥3}(h−2)n_h (each contributes at most a baseline one plus its excess over height two). The global height budget replaces n₀ by s²−19s+99−5e₀−W−Σ_{h≥3}binom(h−1,2)n_h. Comparing to 8s−48 proves the inequality.

In particular a genuine neutral field with blind square has s≥10; for s=10,11 both shores are independent. This weaker conclusion needs no independence assumption in the input. Therefore distinct dark subsets in the same template exchange at least ten sites. At size nine (e=0) there can be at most one subset.

## The size-eleven template

At e=2 the dark subsets have size eleven and meet pairwise in at most one site. Four different subsets would have at least 4·(11−3)=32 sites that are in exactly one of them. For such a site x in subset S_i, each of the other three subsets S_j must provide at least four opposite neighbors in S_j minus S_i, by the neutral eigen-equation of their difference. Hence x requires at least twelve neighbor incidences counted with multiplicity. A dark site has degree 6+c_x within D, where c_x is the number of square-edge mates it sees: it has two common neighbors with each of the four corners and a neighbor meeting two corners counts twice, giving 8−c_x distinct nondark neighbors. So its D-degree is at most ten and each private x needs at least two excess neighbor incidences from repeated dark sites.

If k_y counts how many chosen subsets contain dark site y, the entire possible supply to these private sites is at most Σ_y deg_D(y)(k_y−1)_+ ≤10 Σ_y binom(k_y,2) ≤10 binom(4,2)=60. The demand is at least 64. This rules out four and gives **three** per fixed e=2 template. The two cap assignments and two diagonals therefore give at most 12 doubles per line in this case.

## The size-thirteen template

At e=4 let S_i be m dark subsets of size thirteen, each pair meeting in at most three, and let k be the sum of their indicator vectors. Thus Σ k_x=13m and Σ k_x²≤3m²+10m. All four M sites are negative. Whenever k_x>0, x is dark-negative in some source and sees only two negatives in that source, so c_x≤2. Conversely each negative M site sees three negatives (it meets exactly one positive corner), including its negative neighbor on the other diagonal. It therefore sees at most two sites of each S_i. Summation gives Σ c_x k_x≤8m.

Write A_D for the adjacency matrix restricted to D. All differences of the subset indicators are −4 eigenvectors there. Their quadratic identities, summed over unordered pairs, give

    4(13m²−Σk_x²) = kᵀA_D k − m Σ_i 1_(S_i)ᵀA_D 1_(S_i)
                   ≤ Σ_x (6+c_x)k_x²
                   = 8Σk_x²−Σ_x (2−c_x)_+ k_x².

The positive-part replacement is valid because k_x=0 at c_x>2. For the final term we have Σ (2−c_x)_+ k_x≥18m. Also Σ_D c_x≥40: each of the four M sites sees its two square corners, at most two other nondark sites by the cap-slot argument of the dark-square theorem, and thus at least ten dark sites. Moreover Σ_D binom(c_x,2)≤12 by the two-common-neighbor bound on the six pairs of M. Therefore Σ_D (c_x−2)_+≤4 and Σ_D (2−c_x)_+≤102−40+4=66. Cauchy's inequality gives Σ (2−c_x)_+ k_x²≥(18m)²/66. Combining all terms,

    52m² ≤ 12(3m²+10m) − 324m²/66,

which implies m≤5. Together with the opposite e=0 template, at most six double fibers are spent on one alternating-square 024 axis. This proves the global price.

Run python3 -B verify.py to replay the small shell, size-eleven overlap and exact size-thirteen tariff arithmetic.
