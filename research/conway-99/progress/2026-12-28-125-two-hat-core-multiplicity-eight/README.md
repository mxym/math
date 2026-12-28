# Two-hat cost-32 125 pairs: only two physical singleton cores, at most eight decompositions per fixed axis and centres

Zhang, Yongxian

In the [distance-32 real-pair invoice](https://github.com/mxym/math/commit/d72fc83abc9f820094e1a24e179688d252ebf1fd), retain the one-hat estimate but replace 2,310 H2 by **220 H2**:
```
 C32 <= 900 H1 + 220 H2 <= min(900 Z, 1580 G226 - 680 Z).
```
Here G226 counts all positive-charge genuine 226s, H_i the ones with i zero common neighbours of their two positives, and Z=H1+2H2. This bounds genuine unordered 125 pairs having two common physical keys, not just abstract difference lines. No rank or absence is used. On rank 38 the two quantities on the right are explicit original-chart linear forms by the cited paper. There is no assertion that every remaining core extends.

## No third common positive on the two-hat line

Let f=Y−U be a difference at 32 with two positive and two negative doubles, and p,q the distinct good-key centres. Its equal nonzero sites number thirteen. There are at least ten shared negatives in N(p) union N(q), thus either two or three common positives. Suppose there are three. Assign the following ten disjoint vertex classes: p,q; the extra common positive; all common negatives; (Y,U)=(+,0),(0,+),(−,0),(0,−),(+,−),(−,+); and (0,0). The sizes in that order are
```
 2,1,10,2,2,6,6,2,2,66.
```
The two negative six-sets at the centres cover exactly the ten common negatives. Thus every common negative sees at least one centre, and no (0,0) point sees two (all two common neighbours of p,q are common negatives). Only common negative or common zero neighbours occur at either centre, six and eight respectively.

For a vertex of class i enumerate its possible ten neighbour counts d_j. They sum to fourteen, obey the class size minus its own site, and for each field its count of negative neighbours equals its positive count + 2 + 4 times its value. Independent of rank, a positive/zero/negative site of a genuine 125 has at most 1/3/4 positive neighbours by the [125 local theorem](../2026-12-27-125-zero-centre-graph/). Hence at most seven neighbours are common negatives. The preceding centre restrictions give all other filters. Each column contributes 1 to its class population and gives signed directed-edge equalities by symmetry. For class j the sum of d_j(d_j-1)+[i=j]d_j over all vertices is 4 binom(n_j,2), by the two/nonadjacent and one/adjacent common-neighbour counts. For classes j<k the corresponding coefficient is d_j d_k+[i=j]d_k with total 2 n_j n_k. All sums have nonnegative integer vertex multiplicities. The attached 74 nonzero integer prices have nonnegative product with all 1,200 columns in these 110 rows; their product with the exact RHS is −5,846,325. Therefore three common positives are impossible. The checker reconstructs the columns, not an optimizer status.

## The entire twenty-station difference support

There are now exactly two common positives K={p,q} and eleven common negatives L. By the earlier two-hat theorem the double quartet a,b (positive) and c,d (negative) is a square with exactly the four cross edges; each sign has eight singleton stations, and both signed shores are independent. The four singleton neighbours of each opposite double partition that sign into two four-sets. Each singleton has opposite weighted load four, thus is adjacent to its opposite double and precisely two opposite singletons. These two singletons lie in *different* four-sets: if both were attached to the same like-signed double x, then x and our singleton would share those two neighbours and its opposite double, three in total. The four-set pairs therefore give four genuine perfect matchings. Relabel the four sites within each class in turn around the four-cycle of classes so that three consecutive matchings are identity; the fourth is a permutation of four objects, defined up to simultaneous conjugacy. This covers every core and nothing in the test conditions depends on a particular vertex numbering.

On the positive singles choose three S that are positive in Y; on the negative singles choose three T positive in U. The positive shores of both Y,U are independent: their other positives are K (blind to f and mutually nonadjacent), together with their two respective positive doubles. For any 125 the induced negative edge total is exactly three more than its positive edge count. Sum AY=−4Y−2 over all 25 support vertices: the internal signed sum is 2e_pos−2e_neg, and the RHS is −6*7+2*18=−6. Thus each mother has exactly three negative edges.

At the Y-negative doubles c,d, the positive-neighbour counts are 2+the numbers of S on their respective four-sets. Each negative needs two more positive neighbours than negative neighbours. There is no negative neighbour on f at those doubles; precisely |S|=3 edges from c,d to L are forced, already *all* the negative edges of Y. Consequently L is independent, and every negative singleton outside T, which is negative in Y, has no Y-negative neighbour. It sees its one positive double and hence must see exactly one S. The reversed argument says that every positive singleton outside S sees exactly one T. The three sites in S supply six opposite-singleton contacts; five go one each to the singles outside T, hence exactly one edge joins S and T.

Exhaust all 24 permutations and the 56 times 56 actual S,T assignments; no extra completion assumption enters. The output lists (number of legal ordered S,T selections, number of distinct S, number of distinct T) for each cycle type:
```
 1111: (0,0,0)    112: (0,0,0)    13: (12,6,6)
   22: (0,0,0)      4: (16,8,8).
```
For fixed f and K, S alone determines Y: its seven positive sites are K, a,b and S, and a genuine 125 is [uniquely determined by its positive shore](https://github.com/mxym/math/commit/4dd630ff251b928332bcebd6a76fd5129ea4e4c1). Then U=Y−f. Thus at most eight actual pairs per K, at most 55*8=440 per two-hat line (the 11-blind cap). As every such line spends two distinct 226s and each 226 gives only one such line, this proves the 220H2 coefficient. For the displayed chart bound use H2>=(Z−G226) and H2>=0 in 900Z−1580H2.

Run python3 -IB verify.py. Only Python's standard library is used.

Independent maintainer-side replay exited 0, checked 1200 columns with strict target −5846325 and all 24 permutations × 3136 selections; the two surviving cycle types have exactly the stated capacities.
