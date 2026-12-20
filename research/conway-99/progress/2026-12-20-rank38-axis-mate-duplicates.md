# Two whole triangle wings can identify at most one physical mate pair on the third wing

Zhang, Yongxian · 2026-12-20

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2), G = 3I − A + 4J over 𝔽₇, and denote the **whole graph** column at vertex v by gᵥ. Choose any triangle and call its three 12-point wings P,Q,R. Write U = span{gᵤ : u ∈ P ∪ Q}; its dimension is 24 by [the two-wing independence theorem](2026-12-20-rank38-two-wings-independent.md).

**Theorem.** Of the six mate pairs {u,v} in R, at most one can have gᵤ − gᵥ ∈ U. In fact the two P/Q mate matchings and the three transverse matchings already determine the only possible unordered label pair, if there is one: the other five R mate edges are not input to the test. This concerns equality of the two images in the quotient, not proportionality with arbitrary coefficient, and makes no assertion about nonmate pairs. No symmetry, Fano subgraph, modular rank, or particular triangle is assumed.

**Rooted-axis consequence.** Fix a vertex with seven mate axes in its neighbourhood. For an axis i = {x,y}, let Uᵢ be the span of the 24 far sites (from this central vertex) with a parent in ({x,y}). Let dⱼ be the difference of the two endpoint columns of axis j, oriented arbitrarily. Then dᵢ ∈ Uᵢ, since G(A+4I)=0 and (A+4I)(eₓ−eᵧ)=3(eₓ−eᵧ)+1_P−1_Q. Among the other six, Uᵢ contains at most one dⱼ. The seven root differences are mutually orthogonal of norm 1 modulo 7. This consequence restricts seven different subspaces and does not say that one ambient 24-space contains at most two arbitrary vectors.

## Finite reduction

Label P→Q and P→R by the identity on indices 0,…,11; the remaining edge is Rᵢ—Qπ(i). Fix an alleged collapsed R mate pair a,b. A full relation, after a common scaling, has R profile rₐ=1, rᵦ=−1, all others zero, and unknown P/Q profiles p,q. Other coordinates including the three roots are zero. The R-root equation forces the total coefficient sum to vanish, and the other roots give separate zero sums in P and Q. Thus the relation reads Af=3f. Put c=π(a), d=π(b) and let P,Q also denote the two physical mate involutions. The near equations are

    3pᵢ−p_P(i)−qᵢ = [i=a]−[i=b],
    3qⱼ−q_Q(j)−pⱼ = [j=c]−[j=d],
    pᵢ+qπ(i) = 4 at a, −4 at b, and 0 elsewhere.

The union of the two mate matchings on the index set is alternating cycles, possibly doubled edges. Its cycle lengths are twice the parts of an integer partition of 6 (on the actual 24 P/Q sites the cycle lengths are **four times** the parts). For each of the eleven partitions, enumerate 12²·11²=17,424 choices of (a,b,c,d); one may quotient by even rotations, colour-preserving reflections, exchanges of equal cycles, and simultaneous sign reversal exchanging a/b and c/d. The checker confirms complete coverage of 17,424 for every partition, uses the actual permutations, and enumerates every modular solution of the two driven recurrences and the two special R equations by row reduction. The other ten values must pair oppositely. Nonnegative old common-neighbour capacities further restrict the sources. For example if P(a)=b=c then P_b and R_a would already have three common neighbours, P_a, Q_c and R_b, which is impossible. Interchanging the signs and P/Q accounts for the analogous tests. No nontrivial automorphism of the hypothetical graph is used.

## Two relaxations with integer certificates

Each of the 60 far points touches two nonmates of each wing; in each wing every nonmate pair is used exactly once. The two ten-element far-neighbour sets of Rₐ and Rᵦ are disjoint because those adjacent points already share the R root. Thus the far points have R charge 0,+1,−1 with multiplicities 40,10,10. At such a point the P and Q pair values sum to minus its R charge. Write Dᵢⱼ for the number of far points contacting Pᵢ and Qⱼ. The exact physical equations include

    D_ij = 2 − [i=j] − [P(i)=j] − [Q(j)=i] − [π(i)=j].
    #far common to P_i and R_a = 2−[i=a]−[i=P(a)]−[i=c]−[i=b],
    #far common to Q_j and R_a = 2−[j=c]−[j=Q(c)]−[j=a]−[j=d].

Swap a/b and c/d for Rᵦ. These are the common-neighbour budget 2 minus the adjacency indicator and the witnesses already lying on the three wings. For the Pᵢ–Rₐ pair the three possible near witnesses are Pₐ, Q_c and Rᵦ (according to the indicated indices); the Qⱼ formula is the symmetric one.

1. **Field-value counts.** Classify a far point by its unordered pair of p values, unordered pair of q values, and R charge. In each shore attach its required pair totals; between shores sum Dᵢⱼ in the corresponding p/q value classes. The term involving π is known without choosing π, since qπ(i) is prescribed by pᵢ and the R equation. Similarly attach the P/R and Q/R charge totals above. For a column of multiplicities Aℓj its integer count is nonnegative and at most uⱼ = floor min{bℓ/Aℓj : Aℓj>0} for the required right-hand side b.
2. **Labelled counts.** Use individual P/Q pairs and R charge, with 0/1 columns; include 0/1 variables for the entries of the still-unknown transverse permutation, with its row and column sums. Its entry in Dᵢⱼ goes on the left-hand side and its allowed positions satisfy the R equations. In a far word that contacts Rₐ, Pₐ and Q_c cannot both be present: the new point and Rₐ would be adjacent with at least two old common neighbours. The same physical cap applies at Pₐ and Q_c and at the negative source. All word exclusions are local upper bounds; no choice of the other five R mates is made.

For both relaxations an integer vector w certifies infeasibility of Ax = b with 0 ≤ x ≤ u whenever wᵀb > ∑ⱼ uⱼ max(0, (Aᵀw)ⱼ). The [certificate file](2026-12-20-rank38-axis-mate-duplicates-certificates.json) gives nonzero coordinates with each signed gap. The [checker](2026-12-20-rank38-axis-mate-duplicates-check.py) verifies every strict inequality with Python integers. Of 64 source profiles after the first reduction, 3 fail a scalar capacity, 25 have the first certificate, 9 require the second, and 27 are retained. It is not necessary to prove feasibility of a system on the retained list.

## The uniqueness check on the original labels

For each retained profile enumerate every matching of the ten remaining labels satisfying qπ(i) = −pᵢ and the physical pair capacities. Expand them back under **all** colour-preserving relabellings of the input cycles. For each fixed permutation, take the union of unordered source pairs permitted by all retained profiles and labellings. The checker asserts this union has size 1, not just that individual profiles contain one pair.

|Partition of 6|Retained profiles|Profile-permutation records|Distinct marked records before expansion|Permutation orbits|Labelled permutations after expansion|
|---|---:|---:|---:|---:|---:|
|(1,5)|3|12|12|10|80|
|(1,2,3)|8|80|74|12|222|
|(2,4)|16|384|384|48|1,536|
|All other eight partitions|0|0|0|0|0|

The 1,838 permutations are counted in the respective standard mate labellings, not as different partial graphs. No retained position is claimed realizable; these are upper lists for a particular local coincidence. Reproduce with Python 3, NumPy and SciPy (sparse integer matrices only; no optimization solver is called):

    python3 2026-12-20-rank38-axis-mate-duplicates-check.py 2026-12-20-rank38-axis-mate-duplicates-certificates.json
