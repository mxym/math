# Rank 40: one four-type face and two further triples are empty

Zhang, Yongxian

Let the original Seidel rank over F7 of a hypothetical SRG(99,14,1,2) be 40. The support among the twelve selected **genuine signed-unit** types is not contained in any of

* {018,024,125,228},
* {018,024,127},
* {018,024,226}.

In particular the three formerly listed exact triples {018,024,X} with X=125,127,226 are excluded. The four-type result also reproves the previously known X=228 exclusion; we do not count this as new. Other shells, including 022 and 028, are not presumed empty. This does not exclude all rank-40 palettes.

## The physical counts

Write N=G018/2 for the number of unoriented actual 018 lines. In each palette the raw 016,020,026 and genuine 337 counts vanish: the only nonunit contribution to raw 026 is 8G121. Distinct unoriented 018 lines have absolute product at most 10 (rank-free angle 11 obstruction in 57fc760e); 9 is impossible by the entire two-panel exclusion bae7f7c4, 10 would give a true 016, and 5 would give a raw 026. Thus the pair inventory is exhausted by a0,a1,a2,a3,a4,E6,E7,E8 at absolute products 0,1,2,3,4,6,7,8. The last entry vanishes here, since it gives 020. A pair with a=6,7,8 is equivalently a decomposition of its short axis of norm 24,22,20 into two signed 018s (quotient simultaneous sign and swapping).

Write T0,T1 for actual mixed (020,024,028) boxes, U0,U1 for the complementary (022,022,028) boxes; subscripts mark whether the 028 has zero original residue. T0=T1=0 in these palettes. For unoriented pairs at 3 or 4 write c3,c4 for the count on a single projective original residual line. Orient so the real product is positive. Since 018 has norm 4 mod 7, same-line then means opposite at 3 and equal at 4. In particular c4 counts decompositions on the native 028s. All counts are of *actual* fields, not finite surrogates.

On each 028, all pairs of its decompositions give either one T or one U (the only other permitted difference would require a real angle 9 or 10). Thus for any integer t>=0, as C(m,2)>=tm−t(t+1)/2, we have
```
T0+U0 >= t c4 − t(t+1) C028/4,
T1+U1 >= t(a4−c4) − t(t+1)(G028−C028)/4.
```
The factor 4 uses oriented C028 and G028. Similarly 2 sum(a_j)+(1−2t)N+t²=(N−t)²>=0 where all eight pair classes are included.

We use the published [rank-40 simultaneous 022/024 splitting table](../2026-12-24-rank40-split824/README.md), generated without raw 016 or 026. Its tuples are (n,d,e,j), where n counts decompositions on the short axis, d,e count native and nonnative boxes, and j=C(n,2)−d−e. For 024, no actual 020 means d=e=0; for 022 it means j=0 because such a distinct remaining pair uses the actual 020,022,030 box (absolute half product 5/2). Filtering the complete two necessary tables gives respectively n<=2 and n<=10. The same 022 table also gives n+d<=29 and d+e−n<=40; each complementary box is counted on both true 022 axes. The file cap-check.py is the published finite-table replay with these four exact maxima appended. No local optimal configuration is presumed to lift to a graph.

L024=G024/2. To express the graph-wide count L022 of unoriented true 022 axes in the original rank-40 chart, use the universal fixed-extension four-sector identity on each H:
```
16 L018,H =1316+56 F_H+7 L020,H
            +2(L022,H+G333,H)+(L024,H+G335,H).
```
This specialization assumes only the three absent raw groups above. The 50 rank-40 extensions see each nonsingular residual direction 8 times, each nonnative Fano direction once, and each native Fano direction 50 times. Summation gives
```
L022 =4G018−8225/2−7G014/4−343C014/4
       −7G020/4−G024/4−G333−G335/2.
```
In particular no rank-38 normalization or C014=0 is imported. For the original sector relation see 7dca05b6; rank specific atlas normalization is described in [the rank40/42 original-three-station atlas](../2026-12-21-rank40-42-original-three-station/README.md).

## Full finite–real angle kernels

The original rank-40 space of residue directions is the nonsplit four-space Q=diag(1,1,1,3) over F7; every genuine 018 gives a vector X of norm 4 with finite product equal to its ordinary integral product mod 7. For fixed sphere Q(w)=h and signed real function g on F7 of parity d, the kernel K(X,Y)=sum_w g(w·X)g(w·Y) is positive semidefinite. Multiply entrywise by the positive semidefinite real spherical kernel of degree d=0,1,2 on these actual vectors in the 44-dimensional real eigenspace, namely 1, a/18, or (44(a/18)^2−1)/43. Both sign parities agree, so the product is independent of orientations. Its sum over all actual lines is nonnegative. The diagonal contribution is N K(X,X). At a=3,4 correct the independent-vector evaluation by the actual count c3,c4 on the same projective line; all other same-line cases are impossible. Each off-diagonal contribution is doubled.

For independent norm-4 vectors at each given pairing, including degenerate span, an isometry of their two ordered spans extends by Witt's lemma. Thus enumeration with fixed X=(2,0,0,0), one independent Y for each of seven products, and ±X covers all possibilities. The verifier calculates these Gram sums over the entire 2401-vector space by ordinary integer arithmetic. Unlike single-residue counts, these kernels use actual graph multiplicities.

## Exact replay

Restore the original rank40.json.gz with restore.py in the [original atlas](../2026-12-21-rank40-42-original-three-station/README.md), then run from this directory:
```
python3 -I cap-check.py
python3 -I verify.py path/to/rank40.json.gz ../2026-12-21-rank38-unrestricted-colored-cover/replay.tar.gz
```
The second atlas is used only for unconditional colored-neighborhood rows (physical atom keys are identical); no rank-38 equality is used. Labels for absent *actual* populations multiply each fixed-extension U row by 50; only the explicitly listed raw absences are set to zero. The 026 zero-capped positive-edge atom 3703 vanishes without 337 as proved in the original chart. The supplied rational certificates use 139 original affine coordinates plus 14 new physical coordinates, dimensions 153 in all. Their positive/signed support sizes for the three displayed palettes are 42/81, 25/81 and 25/81. A fourth standalone certificate for the 125 triple uses 40/82 and is redundant with the first claim. Each weighted sum is identically (0,...,0,−1); all inequality prices are strictly positive. No optimizer is needed to verify.

Independent cold replay: 42 and 356 local capacity rows, additional 2/10/29/40 maxima; all four entire 153-coordinate certificates strictly −1. Rank40 gzip SHA and color atoms SHA both verified.
