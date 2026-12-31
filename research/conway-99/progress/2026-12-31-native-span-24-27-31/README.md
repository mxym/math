# Native Hoffman span at 24, 27 and 31 selected labels

Zhang, Yongxian

**Theorem.** At station 7-rank 38, choose n distinct original-native Hoffman 22-sets in any putative Conway graph. Their centered real rank has the following unconditional lower bounds:

| n | 24 | 27 | 31 |
|---:|---:|---:|---:|
| Real rank at least | 19 | 20 | 21 |

There are no missing-marker assumptions and the chosen collection need not be the full family. We use a low-dimensional geometric obstruction to three binary eight-words, not a claim that every binary dependence lowers real rank.

Let (n,r) be one of (24,18), (27,19), (31,20), and suppose the centered real rank is at most r. Let D be the binary kernel on the chosen columns. Since the integer centered columns 9χ−2 reduce to the indicators, D has dimension at least n−r. Recall the [short-weight exclusions and six/eight theorem](../2026-12-31-native-six-excludes-eight/): the nonzero weights are 6,8, or at least 12; there is at most one six-word and a six-word excludes every eight-word.

### First remove the six-word case

If a six-word exists, projecting off its six coordinates gives a code of length n−6, dimension at least n−r−1 and distance at least nine. Indeed each nonzero image lifts to two words of weights w+i and w+6−i, each at least twelve. At n=24,27 the length bound Σ_{j=0}^{k−1} ceil(9/2^j) for dimension k already exceeds n−6. This follows by projecting off the support of a minimum word as in the cited projection argument.

At n=31 take a dimension-ten subspace on the remaining 25 coordinates. Distance ten would require at least 26 positions by the same binary Griesmer bound. Thus a minimum word has weight nine. Project off it to give a length-sixteen code of dimension nine and distance at least five. The disjoint Hamming balls of radius two about its words have size 1+16+120=137, exceeding the available 2⁷ per center. Thus no six occurs in any case.

### A positive kernel forces at least three octads

Use the binary polynomials
~~~
 K_j(w) = Σ_i (−1)^i binom(w,i) binom(n−w,j−i).
~~~
Summing K_j(weight(x)) over x∈D gives a nonnegative number: each j-subset contributes the sum of a sign character of D and this sum is either zero or |D|. For f=Σ_j a_j K_j, take the following positive integer coefficients, all others zero:

| n | Nonzero coefficients j:a_j | f(0) | f(8) |
|---:|---|---:|---:|
|24|0:36432, 1:16445, 2:1430, 3:6, 21:247, 22:1606|1,781,120|226,688|
|27|0:30537, 1:15457, 2:3682, 3:726, 24:405, 25:465|5,211,648|482,560|
|31|0:7523502, 1:4336542, 2:1795640, 3:622860, 4:157851, 5:28455, 27:7188, 28:8841, 29:4613|13,846,339,584|543,907,840|

Direct integer substitution gives f(w)≤0 at **every** integer w from 12 to n, including odd w. Thus the number m of words of weight eight satisfies
~~~
 m ≥ (2^(n−r) a_0 − f(0))/f(8) = 17/7, 27/5, 201/70
~~~
in the three cases respectively. In particular m≥3.

### Three octads would occupy too many real dimensions

By [no mixture](../2026-12-31-native-octads-no-mixture/) and [at most two matched octads](../2026-12-31-native-at-most-two-matched-octads/), the three selected octads must all have complete bipartite singleton diagram. By [coherence](../2026-12-31-native-bip-octad-coherence/), they admit a common two-coloring and their union spans as many real dimensions as it has labels (at most 24). Since pairwise overlaps are at most two, the union size u is at least 24−3·2=18. Hence 18≤u≤r≤20. The intersection graph on these three words is connected: a disconnected triple has an isolated word, requiring at least 24−2=22 labels.

By the exterior signature rule an additional label X has singleton intersections with one entire hand of each word. At a shared label of two words those choices have to agree, so X has one of only two product rows on the union: one for each color. Within either class the orthogonal projection onto the span of the union is fixed. The residual vectors lie in at most r−18 dimensions, have a common norm and are distinct. There are only two possible pairwise products, since the original centered products are −5 and 4 in the normalization of the coherence theorem, and the same projection is removed.

In dimensions zero, one and two the respective capacities of such a class are 1,2,5. For the plane, a nonzero radius fixes a circle and each of the two products with one chosen point gives a line cutting that circle in at most two points. The zero-radius case permits only one vector. Therefore the whole selection has size at most r+2, r+4, r+10 respectively, namely 20,23,30. Each is strictly smaller than n. This proves the result.

**Replay:** `python3 -IB verify.py` checks the finite polynomial values, exact fractions, distance bounds and dimension arithmetic using the standard library. The rank conclusions concern the centered real span, not the unconditional binary rank.
