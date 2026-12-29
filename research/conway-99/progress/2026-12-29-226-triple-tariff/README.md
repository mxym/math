# A short-free two-cap triple must have balanced intersections and nonadjacent common tips

Zhang, Yongxian

Assume the rank-38 L+226 palette and take any three genuine two-cap 226 fields on one square such that the pair sharing its complete positive pair is not at half-distance eleven. The [physical hole theorem](https://github.com/mxym/math/commit/17ba9dc45a2d2e7b95001d3f1a737796a632a176) gives square positives P={p,q} for fields b,b′, opposite pair H={h,z} for c, four independent leaves, four ten-tip wings, and the 19-site far reservoir T. Let X₁,X₂,C be the three ten-sets, R=X₁∩X₂ of size two, and o the unique site outside X₁∪X₂, necessarily in C. Each P-wing has exactly one common selected free tip of b,b′; these two tips see o and no other site in T. Write a=|R∩C| and rᵢ=|Xᵢ∩C|, and interchange b,b′ so r₁≤r₂. The opposite-diagonal bound [rᵢ≤6](https://github.com/mxym/math/commit/f752773c53adbfc1e493ec8cd2316bc4497123d0) and r₁+r₂=9+a leave only (a,r₁,r₂)=(1,4,6),(1,5,5),(2,5,6).

**Only (1,5,5) can survive, and the two common free tips are nonadjacent.** This is a necessary condition, not an existence statement. In particular every such triple pays a genuine 127 on the marked-hole inverse of the preceding theorem; the alternative 030 payment is no longer available. Neither the whole three-cap-pair configuration nor the larger L+226 support is excluded.

### Complete aggregate domain

Color every t in T by its nonzero three-bit membership i in X₁,X₂,C (weights 1,2,4). The seven category sizes in mask order are
~~~
8−r₁+a, 8−r₂+a, 2−a, 1, r₁−a, r₂−a, a .
~~~
The other 32 vertices W outside the four corner/leaf stars and T can be grouped together. In each P-wing the four membership classes 0,1,2,3 among the three mothers' tip selections have sizes 3,3,3,1. In each H-wing they are 0 and 4 with sizes 6 and 4. These are partitions of actual vertices, not equitable-partition assumptions.

For each pair i≤j of nonempty disjoint T masks put one nonnegative variable for the number of internal T edges between the classes. Edges with overlapping masks are impossible because each ten-set consists of isolated negatives. For each i, each wing and each unordered feasible pair (l,h) of its tip masks disjoint from i, put one variable for the number of i-sites with exactly that pair of neighbors in that wing. Every T-site has two neighbors in each wing, six in W including T. Every actual tip pair can be used only once (the two tips already have the wing root as a common neighbor). Thus the corresponding column limits are class-size products, or binom(n,2) within a tip class; all variable bounds used by the verifier follow literally. The common selected P-tip on either side sees the single type-4 site o. At a T-site absent from any one of the three ten-sets the associated field vanishes and sees no positive neighbor, so it has precisely four neighbors among that field's selected tips and ten-set together. A site in that ten-set has none. All these relations are summed within each mask class but never imposed pointwise on a fictitious “average vertex.”

### Moment and Gram cuts

For a ten-set X let d_X(v) count its physical neighbors at v. The three count vectors have exact scalar products
~~~
⟨d_X,d_Y⟩ = 12 |X∩Y| + 200 − 1_Xᵀ A 1_Y
~~~
by A²=12I−A+2J. The last term is a linear form in the T-edge counts, with both orientations included. The sums of the d_X over each T class and wing-tip class are the incidence variables above. The residual W exterior sum is 60 minus the T–T incidence sum into X, since every member of X has precisely six W neighbors. They are zero on the eight corners/leaves. For any supplied primitive integer triple u, set d=Σu_i d_Xi. In every nonempty part with integer level j use d(v)²≥(2j+1)d(v)−j(j+1); sum over all 91 non-corner/leaf stations. The verifier regenerates the tidy ordering of primitive triples from [−2,2]³ and all coefficient rows directly.

The other cuts are literal nonnegative squares of specified integer sums of: the eight corner/leaf station fields, the sums of station fields in each T class, the three genuine fields, and the constant vector. With d_v=(3I−A)e_v, equal stations have norm 23 and unequal pairs have dot 2−7A_vw; d_v·b=7b(v)+4, d_v·1=−11. The 226 pair products are 12,r₁,r₂ (s=14 on the repeated diagonal; opposite-pair corner and leaf terms cancel). In the last price only, take the two common free tips as supplementary individual stations and assume they are adjacent. Each sees its own corner, neither the leaves nor another corner, and only o inside T. Its coordinates on the three fields are (−1,−1,0). The resulting strictly negative bound rules out precisely this adjacency on the balanced table.

For each candidate `verify.py` constructs all necessary columns and the exact rows, combines the supplied integer weights (nonnegative on upper bound rows), and uses the trivial per-variable upper bounds if a residual coefficient is negative. The totals have gaps 200, 232 and 29596 on 78, 69 and 78 columns. Solvers are not used in checking. Run `python3 -B verify.py` with NumPy. These certificates require no enumeration of feasible extensions and do not assert that any feasible relaxation is a physical graph.
