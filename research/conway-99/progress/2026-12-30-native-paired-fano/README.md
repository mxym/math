# Paired Fano lines are forbidden in the native Hoffman code

Zhang, Yongxian

Take any family of J distinct original-native Hoffman cocliques in a putative seven-rank-38 Conway graph, at any palette. Its binary relation code consists of the subsets whose 99-site indicator sum vanishes modulo two. Let r be the binary rank of the incidence columns (not the graph's station rank). The following facts apply to any chosen subfamily, not only to the set of all original-native cocliques.

1. It is impossible to find fourteen labels grouped in seven pairs indexed by the nonzero points of F₂³ such that **each Fano line gives a six-word**, using both members of its three pairs.
2. If there is an odd relation and c is its minimum odd weight, put s=r+1−c. Then c≥13, s≥0, and
~~~
J−c ≤ 0                    if s=0,
J−c ≤ 1                    if s=1,
J−c ≤ 3·2^(s−2)            if s≥2.
~~~
In particular, for r at most 14, 15, 16 or 17, an odd relation respectively forces J at most **16, 19, 25 or 37**. Otherwise the entire relation code is even. These same implications hold with an upper bound on the centered real span in place of r, since the integer columns 9χ_C−2·1 reduce to χ_C modulo two and have precisely the centered real rank. The numerical thresholds do not assert that the boundary families exist; they are new conditional population bounds, not an exclusion of the whole kw support.

### Seven pairs

By the [six-word theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6), the six native sets in a six-word split into two triples with equal integer indicator sum. Each triple has singleton intersections inside, and across triples all intersections are eight. Use the scaled centered vectors x_i=(3/√7)(χ_i−2·1/9): their Gram has diagonal 22, singleton entry −5 and other entry 4.

For each indexed pair (x,x′), fix v=x+x′ if its two labels meet in one, v=x−x′ if they meet in eight (fix either order). The norm squared is respectively 34 or 36. Let S index the sum type. In each proposed Fano line the six-word relation gives ±v_i±v_j±v_k=0, with no zero coefficients: the relative sign within each pair is the same on every line by its actual intersection. Either there are no sum pairs on a line or there are two, because each side of a genuine 3-versus-3 relation has exactly three terms. In particular any two of the seven vectors generate the vector indexed by their binary sum. Thus three vectors indexed by a basis of F₂³ generate all seven over the reals, so their span has dimension at most three.

On a line, the absolute product of two v's is half the absolute difference between the third squared norm and the sum of their squared norms. This equals 18 except when both are sum type, in which case it equals 16. The Gram matrix of the seven symmetric rank-one tensors v_i v_iᵀ consequently equals
~~~
324·11ᵀ − 68·1_S 1_Sᵀ + diag(900 on S; 972 elsewhere).
~~~
It is positive definite: the negative summand has operator norm at most 7·68<900. This would require seven independent symmetric tensors in a space Sym²(ℝ³) of dimension six. Contradiction.

### An odd word and its complement

Let K be the full binary relation code of this family. Choose a smallest odd word supported on I, |I|=c. By the [short-word theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6), [nine-word exclusion](https://github.com/mxym/math/commit/79e9ef4a600b821f1a6e1c365cac7685c5776ef2), and [eleven-word exclusion](https://github.com/mxym/math/commit/96bdcaeb649fa5e89bbdea8bfa546f1b599e940c), every nonzero word has weight at least six and c≥13. Project the even subcode onto the h=J−c coordinates outside I. For an even word written (v,u) inside/outside, adding the chosen odd word gives another odd word with weight c−|v|+|u|≥c. Thus |v|≤|u| and this projection is injective. Its image Q has dimension J−r−1 and distance at least three: if u≠0 then 6≤|v|+|u|≤2|u|. The inside part is a linear map φ(u) with |φ(u)|≤|u|.

Take a full-row-rank parity check for Q. It has s=h−dim Q=r+1−c rows. Distance at least three means the h columns are distinct and nonzero. Seven of these columns cannot constitute all nonzero vectors of a three-dimensional subspace. Indeed restrict Q to words supported on those seven columns (all other positions fixed to zero). This is the dimension-four Hamming code H on those seven sites, containing all seven Fano lines as weight-three words. For each line L, |φ(L)| must be three, since its nonzero even lift has total weight at least six and |φ(L)|≤3. Distinct lines meet in one outside point; distinct true six-words meet in at most two by the cited six-word theorem. Thus any two image triples meet in at most one point. They use at least seven inside coordinates, since their 7·3=21 unordered point pairs must all be different.

Across the 16 words of H every active coordinate is one eight times. Therefore the contraction |φ(u)|≤|u|, summed over H, shows that at most seven inside coordinates are active. Exactly seven are active, with equality |φ(u)|=|u| for every u. The inside and outside seven coordinate functionals on H agree as multisets: the sum of the seven characters (−1)^ell(u) is 7−2|u| on either side, and distinct characters are independent (sum against each character over all 16 words). A permutation pairs each inside coordinate to its identical outside functional. The seven six-words provided by the lines are therefore precisely the paired Fano configuration already ruled out.

Finally, a set of nonzero vectors of F₂^s with no complete seven-point plane has size at most 3·2^(s−2) for s≥2. If it contains a full three-point line L minus zero, each other coset of the underlying two-space L contributes at most three, or together they would complete its Fano plane. If it has no such line, translation by any one element sends the set disjointly from itself, so it has at most 2^(s−1) elements. The empty set and s=0,1 are immediate. Maximizing the resulting bound over odd c from 13 to r+1 gives the stated thresholds.

**Exact replay.** Run `python3 -IB verify.py`. It checks all Fano type sign patterns, the seven Gram diagonals and all 21 off-diagonals, the shortened Hamming-code and character counts, the independent parity-check maximum through dimension four, and the rank thresholds. No external data or solver.
