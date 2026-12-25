# The uncorrected short-pair count holds throughout rank 38

Zhang, Yongxian

At any nonadjacent positive root pair in a hypothetical rank-38 Conway graph let m be the number of genuine 337 fields at those roots (or the size of any chosen subfamily), and N_m the number of unordered pairs of these fields whose exchange radius is at most 18. Then **3N_m ≥ 4m−73**. With N the actual total over the 4,158 possible roots and B the genuine 337 population this gives
~~~
                       3 N ≥ 4 B − 303,534.
~~~
This has **no isolated-radius-seven correction**, no correction for exceptional root positions, no absent colors and no restriction on bad hats. The proof closes the actual matching exceptions in the [preceding whole-rank theorem](https://github.com/mxym/math/commit/38fcc51728a04860c038d44675dd428e15ed2b17); it does not eliminate a whole rank-38 entry.

There is also real information at equality. At **15 cross-long groups**, at most 13 can switch, and realizing 13 requires at least seven distinct true radius-seven switches. Consequently any nonzero number of equality fibers of size 28 must pay for at least seven original isolated Fano edges *per such fiber*.

## Which small faces need to be checked?

Assume there are 15 mutually cross-long groups with fourteen of them switchable, retaining two genuine endpoints in each of those groups. For uniform independent choices of representatives let W=Σ(r−19) on the 15-long transversal. Always W≥24. From the [whole-rank mixed-hat theorem](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02), with integral field f=6D_P−4·1−Σb, ||f||²=135−2W, the physical lower bound ||2 E f||²≥88 gives
~~~
              v = 4 mean W + Σr_j ≤ 226 .
~~~
Only the cross-group radii are assumed long. A switch of radius seven is a real Fano difference; two such switches on different groups cannot be the same unoriented Fano because the absolute real inner product is the absolute mixed second difference of cross weights in 0..6, at most 12, whereas the norm is 14. Their product is nonzero by the [unrestricted physical Fano exclusion](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394); its absolute value is in {1,2,4}.

With all other choices frozen, the following are **lower bounds on four times the face average**, independently of all surrounding switches. The radii are added separately in v; there is no double counting.

| Actual switch radii of face | Lower bound |
|---|---:|
| Single 7,8,9 respectively | 118, 106, 108 |
| 7,7 | 129 |
| 7 and either 8 or 9 | 128 |
| Any three among 8,9 | 118 |
| Any four among 8,9 | 124 |

The 7+7 entry deserves care. The finite chart checks every face with a least corner W≤31 up to normalized cost 128 and finds none. If the least corner is ≥32 and the normalized cost is at most 128, all four corners equal 32, so the two physical Fanos would be orthogonal, impossible. For all other stated floors ≤128, every face omitted by the ceiling already costs at least 128. It is not asserted that any equality in the table occurs in a genuine graph.

## Exact finite search at minimum corner W≤31, including the five-axis stratum

The five/six-axis coordinate model and prior anchored budget comparisons are in the [broad component ledger](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775). The six-dimensional native Gram has diagonal 2; between long sources its least nonnegative residue is exactly the physical excess r−19. Grouping by maximal number k of pairwise orthogonal labels:

* k≤3: the zero-pair graph is K4-free with at least 105−31=74 edges, within one of the 15-vertex Turán number 75. Choose a triangle. The twelve exterior points have at most 48 edges and at most 24 triangle incidences. If every exterior point meets two triangle vertices the missing vertex colors it. Otherwise the exterior is complete tripartite (4,4,4). Each triangle vertex misses at least a whole part. If two chosen missed parts coincide, an unchosen four-point part needs at least four further nonincidences to stop its points meeting the whole triangle, but there are at most 13−12=1 available. Thus the zero graph is tripartite. The three color parts consume at least 30 nonzero pairs. The finite Gram differs from the block-diagonal I+J by at most one symmetric off-diagonal pair, giving rank at least 15−3−2>6.
* k=4: nineteen comparison boxes, no cost-two outsiders, all closed by 8,413 integer nodes.
* k=5: thirty-three preliminary boxes. In contrast to the sixteen-group proof, these **do not all close**. Enumerate every finite completion of the predecessor DFS, not merely whether its floor is feasible. Six boxes leave respectively 1,2,3,1,8,1 coordinate lists before frame symmetries. Permuting the first five labels while preserving the chosen duplication tuple and reflecting the sixth coordinate gives **seven actual-candidate charts**. Further identifications are unnecessary. There may be repeated native coordinates even though all sources are distinct.
* k=6: the published native cost sieve at W≤31 leaves at most one off-axis point. Generate all signed multiplicities and all congruent individual outsiders: this gives 33 charts. The seven additional five-frame charts above must not be dropped.

The checker applies a single generic face enumerator to all 40 charts, representing each as a length-15 list of six-digit labels. For one through four specified moving positions, it tries their occupancy up to identical repeated entries, and every alternate norm-four label matching a physical width in 7,8,9. An unchanged oriented residue cannot have radius seven because a native square-14 field is absent at rank 38. One-flip W must lie between the selected corner and the physical L(15) upper bound. For multi-switch faces the cost calculation is exactly 4 EW: single-single weights are counted fourfold, single-moving weights twice per endpoint and moving-moving weights once per each corner pair. Pairwise Fano absolute-product filtering applies only to genuinely specified 7+7 switches. All partial cost floors are termwise minima. The k=5 enumeration is source-hash-pinned and only its first-solution exit is replaced by recording all completions. This is an integer face relaxation of the graph, not construction.

## Fourteen are impossible; thirteen must pay actual Fano edges

If two of fourteen switches have radius seven then v≥129+14·7=227, impossible. With exactly one seven the one-face value gives v≥118+7+13·8=229. If there is no seven but at least three cheap widths 8/9, then v≥118+14·8=230. Otherwise at most two radii are below ten and v≥4·24+2·8+12·10=232. This closes all fourteen-switch possibilities including bad hats and allowing 12,13 (even long internal choices are harmless to these lower bounds).

With thirteen switches and at least two sevens, the double-Fano bound forces Σr≤97; if at most six are sevens that sum is already at least 6·7+7·8=98. If exactly one is seven, a further eight/nine costs ≥128 on that pair and the full span is at least 103; without such a second cheap switch the span is ≥127, far above budget with the single Fano. If no seven occurs and at least four switches are 8/9 then v≥124+13·8=228. With one to three cheap nonsevens, the one-face cost is ≥106 and the minimum span is 3·8+10·10=124. With none the only possible equality is all thirteen radii ten and every transversal of W=24. The minimum charts consist solely of six wholly oriented axes of sizes 2,2,2,3,3,3. Flipping a ten between two such charts fixes the frame (each axis survives deletion of one source) but must reverse a sign within one repeated axis, contradiction. Therefore a thirteen-switch realization must use **at least seven sevens**. Charges are distinct source pairs; no distinctness of Fano axes across different roots is assumed.

## Equality and integer slack

In the short graph, remove vertices of degree at least two until the remainder is a matching and isolated vertices. Each restoration increases 3N_m−4m by at least two. A matching with t components and k disjoint edges has m=t+k, N_m=k, and slack 73−4t−k. The established actual caps k≤1/4/9/13 for t=18/17/16/15, and k≤t otherwise (t≤18), imply nonnegative slack always. Summing over all original roots proves the header.

No deleted vertex is possible if the slack equals 0 or 1. Slack zero allows only (t,k)=(18,1),(16,9),(15,13), so m=19,25,28; slack one allows only (18,0),(17,4),(16,8),(15,12), so m=18,21,24,27. These are necessary matching shapes, not proven realizable. In particular every equality root at m=28 contains at least seven *original isolated* radius-seven edges and hence their number is at most floor(I7/7). For any actual fiber-size histogram one may charge the least residue (73−m mod 3) in {0,1,2}; add three further units when m≡1 mod 3 but m is not 19,25,28, or when m≡0 mod 3 but m is not 18,21,24,27. These are units of 3N_m, not single edges. No root is assumed to occupy any specified size.

### Replay
~~~
python3 -I -B verify.py PATH_TO_fourth-short-circle/verify.py PATH_TO_full-fiber-price/verify.py PATH_TO_broad-component-prices
~~~
Only Python standard-library modules and a C++17 compiler are used.
