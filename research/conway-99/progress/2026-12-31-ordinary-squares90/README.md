# Ordinary 016 square multiplicities and 90-axis bound

Zhang, Yongxian

Suppose rank 38 and the actual 020, 024, and 026 shelves are empty. Genuine 121, 018 and 228 are **not** excluded. Let d count unordered-up-to-sign ordinary 016 fields, F the Fano axes, E the positive edges on genuine 123 fields (counting each field-edge incidence), and n0 the number of genuine 226 fields with both common caps of their positive pair zero. Then
```
92d <= 8316 + 12F + n0,
56d - 4158 <= E + 6F.
```
In particular if genuine 226 is absent, d<=90 (previous universal no026 bound 148); F<=1 here since all distinct Fano absolute products are 1,2,4 and respectively require true 026,024,020. The [all-intersection theorem](../2026-12-24-no-orthogonal-fano/README.md) handles zero. These are necessary bounds, not exclusion of the 121-present spectrum.

By the [physical same-shore slot theorem](../2026-12-28-no026-ordinary-star-148/README.md), every same-shore pair of sites used by more than one ordinary axis must carry its full physical square on both axes: both actual common neighbors are on the other shore. Orient two axes acutely. Their absolute product is at most 4, not 3 on this face and not 4 because the shorter sum/difference would be neutral 24 (any double there would translate below the charge-one minimum). The [complete overlap accounting](../2026-12-29-rank38-016-active-overlap-star/README.md) at 0,1,2 gives:
* 0: each of the four intersection sign cells has at most one site;
* 1: at most two agreements and at most one opposition;
* 2: either two agreements and no opposition, or a whole agreement square and two oppositions, one per sign. These two sites must be blind to the square: an edge to any agreement would be within a same-sign shore on one of the axes.

Write Be, Bn for the last case when the opposition sites are adjacent, nonadjacent. By the [two real invoices](../2026-12-28-no026-no337-low020-low016/README.md), 2Be<=E and Bn<=3F; only the physical bounds, not that document's no337 application, are used. All squares below are unordered induced squares of the actual graph. An exceptional pair determines exactly one such square.

Fix a physical square S on an ordinary f. Orient f and each other axis through S to agree with its alternating sign. The four agreements force product +2, not a negative product (acute oppositions have size at most two). The graph on the support of f is the standard ordinary C8 incidence board. On this board there are only two positive and two negative sites blind to S (also checked directly below). Each other axis through S uses one of each with opposite sign. Two other axes cannot reuse either, since they would have a fifth agreement. Thus every square has multiplicity at most three. If three fields f,g,h meet S with positive diagonal p,r, form X=d_p+d_r-f-g-h. Its squared norm is 50+48+12-84=26 (the station-column sum has norm 50 for a nonedge; d_p·f=7f(p)). X has charge 2; X(p)=X(r)=0 and X=+1 on the other diagonal. Such an X is signed-unit: a positive double or worse shifts down to charge one of cost at most 13, a negative double or worse shifts up to charge three of cost at most 29, below the respective floors 21 and 33. Since X has exactly two positives, its positive pair and their two common neighbors recover S uniquely. Reversing all signs and using the opposite positive diagonal constructs a second, distinct clean 226 field. Thus if s3 counts the physical squares with three axes, 2s3<=n0. This step does not delete nonunit neutral 026 on the basis of absence of true 026.

Each f has 56 same-shore unordered site pairs. Of these 16 are deficient (only one common cap in this core, hence no reuse), 40 are square diagonals. Across the entire graph there are at most 4158 nonedges available. On a square used by i=1,2,3 axes, merging the two diagonals costs 2(i-1), while there are binom(i,2) exceptional pairs. Hence
```
56d - 2(Be+Bn) + 2s3 <= 4158.
```

**Local bound per fixed f.** From every different square with an adjacent-opposition partner select one such partner. Each selected field is determined *on support(f)* by its four agreements and its two opposite-sign sites in the 2+2 blind set. There are 80 such signatures over 20 squares, and 48 with the opposition sites adjacent. Build a compatibility graph by forbidding the same square and checking whether, in either orientation, the known partial intersections of two partner signatures fit one of the three overlap cases above. The exceptional case requires its known agreements to be part of a sign-compatible complete bipartite 2+2 and no adjacency between agreements and oppositions. This is a necessary test only; compatibility does not assert extension.

The standard-library checker uses the C8 incidence table (negative-site masks 43,86,89,101,149,172,178,202). The graph on the 48 adjacent signatures has clique number 10; direct elementary increasing-index counting independently counts 8293,1640,136,0 cliques of sizes 8,9,10,11. The unrestricted 80 have clique number 16 (this last number is not needed). Each f has at most ten distinct adjacent-partner squares. Any extra adjacent partner on the same square requires a three-source square, at most one extra per incident f on that square. Therefore 2Be<=10d+3s3. Combining with the nonedge count and Bn<=3F gives 92d<=8316+12F+2s3<=8316+12F+n0. Substituting 2Be<=E instead proves the other inequality, in fact with +2s3 on its left. Neither argument assumes that E and F are exact counts of these exceptional pairs.

Run `python3 -IB verify.py`. No numerical optimization or graph-isomorphism tool is used.
