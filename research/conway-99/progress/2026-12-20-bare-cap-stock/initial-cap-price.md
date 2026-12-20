# Pricing the missing clean double hats against the actual zero-cell stock

Zhang, Yongxian · 2026-12-20

Use the 57-price's physical U edge losses, virtual cap reorientations and notation m′,L,c,N. Let Z0 count all zero cells over positive roots. A good eligible 2V edge has a cap whose associated axis lies in a single zero cell: on each whisker there are exactly two U and they both pair at the cap, so b=h=p=0,z=1 on that axis. A zero cell has two axes, and a given axis of that cell can cap at most the physical edge between its two signed neighbors. Thus the number of good eligible edges is at most 2Z0 (no global distinct-cap assumption). There are at least Σ(c−N)/2 eligible physical edges: every locally clean end is incident to one, unless its opposite endpoint supplies a dirty 2V side; a dirty side at one endpoint can cancel at most one good endpoint. Each remaining BAD eligible edge costs 228, supplied by the already proved disjoint loss or split-preservation receipt. Keep the unspent ≥3U whisker reserve 114ΣL from the full clean-axis proof. This time spend 228 on the bad edges themselves, NOT again on their V angles. Therefore in old 205 excess units,
    E ≥ Σ [m′+114L+114(c−N)−57v] −456Z0.
If the intermediate count of missing edges is negative, replacing the true nonnegative number by that possibly negative lower bound remains valid.

At each admitted support point,
    m′+114L+114(c−N) ≥ 114v−300s.
A two-stage integer check is supplied. Unlike a K-priced test, no unsigned C/C corner coupling is needed: each axis contributes 114(c−N)+114L−57Σφ directly. The analytic totals are balanced (2v,2z,o,o); m′=292v+198r−1128+84E_mark−57Σφ. The coarse 7-axis DP discards only the nonnegative root marking price and incompatibilities. Among 483 balanced point types only 21 coarse prices fall below the proposed local threshold. The second program enumerates those supports up to coordinate permutations, all V/zero/one roles, single orientations, and every allowable side split. Its exact 21 results, in (v,r,margin) format:
0 2 9999999
0 4 0
0 6 378
0 8 300
1 0 9999999
1 2 9999999
1 4 140
1 6 260
2 0 9999999
2 2 124
2 4 220
3 0 0
3 2 180
3 4 468
4 0 140
4 2 314
4 4 548
5 0 160
6 0 12
7 0 404
8 0 340

Combining Σv=4V and Σs=σ gives E≥228V−456Z0−300σ. Use the source stock from the preceding heavy selection: all ≥6 ends together need 3(6j+2ell) single cells, and the other selected ends need 2(2k). A single cell preserves on exactly one axis. Therefore Z0≤Zmax=δ−9j−2k−3ell. This is an upper bound on Z0, so it is safe to put Zmax into the negative term. The new independent gates are Zmax≥0 and
    E≥228V−456Zmax−100z, where z=3σ.
They were not added to the 60σ or selected-RR prices. From the 405/very-small-z domain of 78 pairs / 33,039 rows at n3=1641, Zmax≥0 alone leaves 70 / 27,868; intersection with the quantified clean-cap gate leaves 57 / 14,159. Minimum V stays 26. g=50..54 have respective V ranges (minimum and maximum only) 51–52,38–50,34–48,30–44,26–37. These counts are not existence or nonexistence certificates for the remaining finite graph problem.

Replay, C++17:
    g++ -O3 -std=c++17 stock_domain.cpp -o domains
    g++ -O3 -std=c++17 stock_exact.cpp -o check
    ./domains 300 114 > inputs.txt
    ./check 300 inputs.txt 114 > actual.txt
    awk '$3<0' actual.txt  # no rows; 21 checked.


This initial calculation is strengthened by the [bare-cap check](./README.md).
