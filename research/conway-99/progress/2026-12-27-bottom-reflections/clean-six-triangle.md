# A genuine 125 has no triangle of double-clean positive pairs

Zhang, Yongxian

**Theorem (every rank and palette).** On the seven positive sites of a genuine 125, join two whenever **both** their common neighbors are isolated negative sites of the field. This graph is triangle-free. It follows that a pair of distinct genuine 125s with six or more equal isolated-negative receipts must share at least **four** positives. In particular the entire three-common-positive six-use class of the [previous reconstruction](https://github.com/mxym/math/commit/614956ce6a3a2ddd58193cd583568aad76542943) is empty, not merely small. This does not exclude every six-use field pair.

Suppose S is such a triangle of three positive sites. The two witnesses for each pair are six *distinct* isolated negatives R: at an isolated negative the 125 equation forces exactly two positive neighbors. The three positive sites of S are independent, because adjacent vertices have only one common neighbor. Each s sees exactly four R. Write A for the other four positives. For any three sites in A each needs at least six negative neighbors, none in R; any two share at most two. By inclusion–exclusion their negative-neighbor union has at least 3·6−3·2=12 sites. Only twelve non-R negatives exist. Equality holds for every such triple. Thus each member of A has exactly six negative neighbors (and so no positive neighbor), *each pair* of A has its two distinct common neighbors among those negatives, and no triple has a common neighbor. In particular there is no edge A–S. Let T be the twelve negatives outside R: each has two A neighbors, since the incidences total 24 and no site sees three A.

Let O be the 74 sites outside the full 25-point support. For each x∈O put r(x)=|N(x)∩R| and a(x)=|N(x)∩A|. All common neighbors of every pair of A are already in T, hence a(x)∈{0,1}. Three integer sums over O are forced:

1. Σ binom(r(x),2)=2 binom(6,2)−3 binom(4,2)=12. All R are nonadjacent. The only common neighbors inside the support are in S since R are isolated negatives, and each s sees four R.
2. Σ a(x)=4·14−12·2=32. A's only support neighbors are in T.
3. Σ r(x)a(x)=6·4·2=48. Every (r,a)∈R×A is a nonedge. Both of its common neighbors are exterior: inside the support r sees only S and a sees no S.

For integral n, binom(n,2)=n(n−1)/2≥0, including n=−1. Pointwise a=0 or 1 now gives
```
  0 ≤ Σ_O binom(r(x)−a(x),2)
    = Σ_O [binom(r(x),2)+a(x)−r(x)a(x)]
    = 12+32−48 = −4.
```
This contradiction proves the theorem. Neither mod-7 rank, short-vector classifications, numerical LP, nor an enumeration of candidate graphs is needed.

For the receipt corollary, any common isolated-negative receipt on a pair names one unordered pair of their common positives. With fewer than three common positives there are at most two receipts. With exactly three and at least six, each of their three pairs supplies two distinct actual roots and would give the forbidden triangle in either source. The earlier 016 seven-use bound and the other multiplicity classes are unchanged.

Run `python3 -IB clean-six-triangle.py` to reproduce the fourteen integer cases and strict sum.
