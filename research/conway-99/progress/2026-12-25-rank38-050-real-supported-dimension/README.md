# The real subspace on an actual 050 support has dimension at most twelve; all signing lines together number at most twenty

Zhang, Yongxian.

On the rank-38 seven-family palette let U, m, s and e denote a used 50-site support of an actual same-positive-pair 337 exchange-25, its number of physical positive pairs, the number of its signing lines, and the internal edges of either 25-site sign shore. There are sharp distinctions between the whole-real-space bound below and the finite-rank restriction used later. No equality instance is asserted.

| actual e | dimension of real -4 fields supported inside U, at most | all s, at most | s when m>=2, at most |
|---|---:|---:|---:|
|13–15|9|13|12|
|16–18|10|15|14|
|19–22|11|17|17|
|23–25|12|20|18|

There is no e above 25. If a_U is the number of 020+030 splits among unordered pairs of signing lines, then every actual U with s=15,16,17,18,19,20 pays at least 15,37,62,90,121,154 such pairs respectively, even using the weakest row's real dimension 12. These are actual counts, whose m-weighted sum over all U uses the one [physical radius-15 budget](https://github.com/mxym/math/commit/25892a8137b70205aafe0572e55d8263388d4090). The table restricts, but does not exclude, the seven-palette or the rank.

### The elementary edge window

Use one positive pair P and its ten stationary negatives T (the two common hats and the four remaining private neighbors of each root) as in the [actual trace identity](https://github.com/mxym/math/commit/51bfcc90639a4333769d7c9279d0774fb0521174), giving e=13+e(T). For clarity, each hat has one cap from each private 12-deck, since its single local matching partner at each root is a private neighbor; the four caps are distinct. Among the 24 private sites, each ordinary noncap has a mate in its own deck and two neighbors in the other private deck (two common neighbors with the opposite root), but does not see either hat. A cap sees its own hat instead of a private mate, and precisely one opposite private neighbor, the other common neighbor with the opposite root being its hat. No private site sees both hats; their two common neighbors are already P. Thus a selected ordinary private site has at most three neighbors within T; a selected cap has at most two. If a of the eight private T sites are caps, the total T-degree at the hats is precisely a. Therefore 2e(T)<=3(8-a)+2a+a=24, giving e<=25.

Write s_x for the same-sign degree at x in U, so its full U-degree d_x=4+2s_x. From the summed pair equation (A+4I)(2*1_P-2*1_T-1_U)=-12 we get s_x=2+d_P(x)-d_T(x). Thus 0<=s_x<=3, and s_x=3 requires one of the sixteen private U sites adjacent to P. Put n_j=#sites with s_x=j. Then sum n_j=50, sum j n_j=4e, n_3<=16. The number of U-edges is M=100+4e. In the local graph 7K2 at x, at least max(0,d_x-7) of its edges have both ends in U; these count triangles through x. Therefore the number tau of U-triangles satisfies 3tau>=n_2+3n_3.

### A real third-moment dimension certificate

Pi=(3I-A+J/9)/7 is the orthogonal projector onto the real -4 eigenspace. Its U-principal block K is positive semidefinite, with eigenvalues between zero and one; real supported -4 fields restrict to its eigenvalue-one space. Let d be this multiplicity. With n=50, its three traces are
```
 t1=200/9,      t2=(41650+126 M)/3969,
 t3=[27n+18M-6tau+sum_j n_j(1+2j)^2/3+(n/27)(3n-2M)+n^3/729]/343.
```
For the last formula expand tr(3I-A_U+J/9)^3 cyclically, using tr(A_U³)=6tau and the squared row sums of (3I-A_U). After deleting the d unit eigenvalues, Cauchy on the remaining nonnegative eigenvalues gives (t2-d)^2 <= (t1-d)(t3-d). The resulting bound on d is at most (t1*T-t2²)/(t1+T-2t2) for any upper bound T on t3 with positive denominator (substitute T directly into that inequality since t1-d is nonnegative). Enumerate all integer n_j above and take tau at its lower ceiling. The denominators are strictly positive for all these upper bounds; the exact integer floors after maximization for e=13,...,25 are 9,9,9,10,10,10,11,11,11,11,12,12,12.

### A weighted rank inequality and a finite clique

Take one orientation of each of the s signing lines, with real Gram H. All fields lie in the preceding subspace. Since H is positive semidefinite, its trace squared is at most d times its trace of the square. The actual dot magnitudes on the 020+030 or 022+028 pair types are 10 and 6 respectively, giving
```
 (50s)^2 <= d [2500s + 72 binom(s,2) + 128 a_U].
```
In particular the numerical lower bounds on a_U in the introduction are rounded upward, never estimated from the number of potential axes.

On the other hand the graph having just the 020+030 pairs has clique number at most six, or four if m>=2. Work in the [physical norm-one complement](https://github.com/mxym/math/commit/12d1a59f30838071745fb5136c91c0afe1210e1d), over F7 of dimension five (or four) with diagonal form (1,...,1,3). Normalize the first vector of a pure 020+030 family to e1 by a reflection as in the cited proof. Every other line has a unique orientation to dot 3 with it. Of 350 or 42 such candidates respectively, compatible pairs have finite dot 3 or 4. The independent standard-library maximum-clique search in verify.py yields a total family of at most six or four including e1. Two lines represented by the same oriented candidate cannot both belong to this clique, since their finite product would be one. The search uses a greedy independent-set coloring as an upper bound at each recursion, with no assumed answer. Consequently Turán on K+1 forbidden vertices gives at least sum_{i=0}^{K-1} binom(floor((s+i)/K),2) missing edges, for K=6 or 4 as applicable. Combining this upper bound on a_U with the real inequality, and the preceding physical caps 24 or 18, gives the table.

Run `python3 -B verify.py` for all fraction checks, both finite cliques, and the actual integer tariffs; no third-party software is needed.
