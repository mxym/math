# The possible companions of a large 19-cut in the 47–48 range

Author: Zhang, Yongxian.

## Result

Let S be a 118-point cap in PG(6,3), with maximum hyperplane width h≤48. Take **any** hyperplane H of width 47 or 48 and **any** actual projective four-space K in H containing 19 cap points. Then in the four-member pencil through K:

* either all three other widths are at most 43;
* or exactly one of the three is 44 and it contains a solid (projective 3-space) with nine points of S. The other two widths are at most 43.

In particular the possible sorted companion triples for a 47 are (43,43,42), (44,43,41), (44,42,42); for a 48 they are (43,43,41), (43,42,42), (44,43,40), (44,42,41). Every 44 in this list needs the nine-point solid. This result does not rule out that marked 44 case, the existence of a 19-cut, a width-47/48 hyperplane or a size-118 cap.

## Inputs and application

The following references are to mxym/math. Call width at least 44 large, and a hyperplane marked if it contains a nine-point solid.

1. At size 118 all solids have at most nine points, a four-space with at least 19 points contains no nine-point solid, and all hyperplanes of width at least 45 are unmarked. These are the solid and marked-cut exclusions at 9c7b21213266e25a8e82eb2ea91e4128d77532de, 6f54604c8482bd552f23b70989891282244d06c3, 159e902e6994813f1d06b7287a688b1244bc9c62 and the marked-hyperplane exclusion at 0a927c2e57feb82efcb97355acb1e749f6379f56. The commoncut local completion result of add49445486c2b428dcb3683525174fd72d747e7 therefore precludes four-spaces of width above 20. The 20-cut pencil theorem of 439091f0e39dec87f5ff8bc831d27db9673be92f excludes width 20 here, because h≤48.
2. At most two members through K can be large. The theorem of 5066cf2628e2afea27e4f4df004278ee8605b3c6 rules out three including a marked one under precisely the conditions now obtained. For three unmarked ones the combination in the same proof still works at this h: their leading banks each have at least 25 labels, and the fourth has **at least** 175−3·48−19=12 actual labels. Thus use the two signed 25-triple tests of 977bec411913bbafca5c80ba271e1417ec586772 and 663a631e09854871db211dbb897790aa8e10d831 which preclude even one remaining label. The use of 46 instead of 48 in the earlier application to these unmarked triples was only for positivity of that last bank.
3. Suppose another member is large and unmarked. In a single identification of the unique auxiliary completion of the actual K with a chart D, use the punctured single-bank threshold from commoncut. On each of the two large members the actual 25-element subsets of the exterior lie in signed translates of the same model A; one-label exchanges with 24 common points give a single parent in each member, since distinct such translates meet in at most 20. The missing point q is **not** inserted. As in the above 20-cut proof use independent choices of transverse lifts e and f to bring both banks into A: a bank contained in t+σA along an old e₀ is represented after scaling by σ along σ(e₀+t). This does not constrain the order of the sum and difference rays e+f and e−f. The production and control scripts use lexicographic five-trit indices, first coordinate most significant, and the very same literal chart arrays as in that proof.
4. The leading widths u,v are 55−r,55−s with r,s the two deletion counts from A. Therefore 7≤r,s≤11 and min(r,s)≤8. The two remaining banks C,Z each have at most 43−19=24 labels and their total is 27+b for b=r+s. The local tests in FRACTION.md and HOLES.md now give a contradiction. The former uses neither the side quotas nor a prescribed puncture. The latter allows every puncture consistent with the prefix, and both assignments of the quotas. This rules out a second unmarked large member. Any marked large member must have size 44. Counting widths by 118+3·19=175 gives the displayed triples.

## Reproducibility

Extract into an empty directory and run with assertions enabled (Python 3.9+ and GNU C++17):

    python3 -B -S verify.py
    python3 -B -S verify.py --full

Short verification checks file and chart digests, every recorded root interval, the physical controls and prior byte pins. The full command also builds and runs all searches in a fresh directory and compares complete stdout. One core, about three CPU minutes. There are no external downloads. The two files intact0.txt and intact1.txt are copied **unchanged** from the earlier verified sum-ray calculation of 439091f0e39dec87f5ff8bc831d27db9673be92f along with its y.cpp, here named intact.cpp. Their reuse in the no-direction-pair case of size ≤23 is explained in FRACTION.md; their root counts are not included in the six new records below.

All native runs take charts.txt on standard input and the arguments: chart number 0 or 1, total budget upper bound 19, split number (6 for sum tests, 7 for difference), first root 0, exclusive root count shown below, expansion limit 1000000000. A ROOT row gives root id, the two actual labels, and cumulative expanded nodes. T, if present, counts labels and table-generating triples. DEPTH gives depth, visits, candidates examined and retained; X also reports an open counter, but failure in **any** native search would signal OPEN or LIMIT and terminate nonzero instead of reaching END. OLD counts the sharper endpoint tests. COVERS counts calls and cover recursion nodes, CTEST counts partial covers subjected to the sum-label test; COVER prints d, B, status (0 for closed) and the prefix, for the first two such calls. The ygap traversal uses pair stabilizers rather than a triple table. All production segments finished normally.

|file|source|chart|roots|expanded|exit|
|---|---|---|---:|---:|---:|
|yg0.txt|ygap.cpp|Delta|29|925673|0|
|yg1.txt|ygap.cpp|Gamma|11|262244|0|
|y240.txt|y24.cpp|Delta|168|1324743|0|
|y241.txt|y24.cpp|Gamma|45|1352899|0|
|xx0.txt|x19.cpp|Delta|145|28034932|0|
|xx1.txt|x19.cpp|Gamma|32|8507589|0|

The Delta X run had 45 exact-X cover calls, 1,933 cover recursion nodes and 77 partial-cover leaves entering the C test. Gamma had no such call. Neither chart depends on presuming the existence of a true C or a joint extension at any such prefix.

## Independent local controls

The script control.py also checks physical examples using literal seven-coordinate lines:

* In each chart it locates a repeated affine-axis edge at the missing direction and a selected triple in the sum ray certifying a weight-two affine edge. For the latter it checks that both old labels are forbidden and that each of the two row-column assignments would actually give three collinear points.
* With Delta X=(4,5,108,169,170,205,206), test all twenty punctures and enumerate the maximum number of compatible signed axis labels directly. At q=114 there are twelve, the global maximum for this fixed X. Their union with X and the nineteen actual directions is a genuine local cap. This makes a non-vacuous endpoint control.
* Any completion with exactly this X thus has b≤16. Split the true difference edges by columns instead of rows; there are only four covers of size at most 16, all of size 16. The C bank would need at least 24 points. For these four covers the raw C pools after just the two surviving leading banks and the seven extras are fixed have sizes only 3,2,2,3. In this diagnostic the twelve optional endpoints and common cut are *not* used to shrink the C pools.

No local control is a 118-cap.

## Archived verifier

```
printf '%s  %s\n' 939bdb67b869d9e0ac61ad1e7f1ce2b9ddd8d10c282dd9c56fb8e7d3078b28b4 guard19public.tar.gz | sha256sum -c
mkdir k19-replay
tar -xzf guard19public.tar.gz -C k19-replay
cd k19-replay
python3 -B -S verify.py --full
```
