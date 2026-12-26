# Four genuine 018 decompositions per one-double 026, with red included

Zhang, Yongxian

Let Q be any unoriented neutral raw-026 axis with exactly one site of magnitude two in an SRG(99,14,1,2). There are at most **four** unordered decompositions of Q into two signed-unit 018 fields. This is at every rank, allowing 016,018,026,337 and every other marker. In particular it is *not* the earlier no-red cap three or the stronger equiangular result that needs absences.

Fix the orientation of Q positive at its unique double. For every genuine splitting write (Q+w)/2,(Q−w)/2. The [complete single-double 29-site diagram and six exterior sites](https://github.com/mxym/math/commit/617e6b0d75aacbf9f5d65c852a653621b4912f2c) apply to each individual splitting without a red restriction. Its w²=46 and the old-site representation has zeros at the double and six inactive tips, and ±1 at the other 22 singles. Six further sites carry ±2. Different splittings may have products ±14 as well as ±6,±2; all six are explicitly admitted at both the pair and simultaneous signed-Gram stages. At a projected old signature of lower norm q, the safe multiplicity bound used is (46−14)/(q−14) when q>14, since the square of the sum of m consistently oriented vectors is at most 46m+14m(m−1) but at least m²q. Only the 29-site projection's conservative candidate weight is used. A candidate whose individual search or simultaneous search budget is inconclusive is retained.

For completeness, actual 22-signature multiplicity is unconditionally one by a short separate argument, not required by the computation. If two genuinely distinct decompositions had the same oriented signature, their difference of first endpoints would be supported on the union of the two six-site exterior sets. Its squared cost is (46−w·v)/2 from the possible six products, so at least 16. If this cost is at most 24 it must be signed-unit, impossible on at most 12 sites. Otherwise it exceeds 24, whereas the difference of two six-site ±1 arrays has square at most 24. Opposite signatures reduce to the same case by exchanging endpoints. Likewise an 18-signature on a two-double axis is distinct even when red and unit 026 are allowed: a first-endpoint difference supported on two 7-sets has squared cost at most 28; at most 24 is again signed-unit and impossible on ≤14 sites. The only remaining possibility 26 has at most two doubles by the known actual inversion, and hence cannot be so supported (equivalently its cost equals 14+2(O−I)≤18 in the notation of the equiangular proof). This last observation does not assert unrestricted equiangularity.

The exhaustive checker requests a five-split family on each of the four physical 29-site orbit classes. All 71,616 / 140,154 / 122,588 / 7,436 complete boards are visited, and none supports even a relaxed family of five. The maximum conservative multiplicities in these four searches are 1/2/1/1, not all one. All negative decisions use rational/integer witnesses; floating operations retained from the original checker only suggest bounded integer test forms. No six-site parent words, positive/negative exterior degree case or actual sign of a red product is removed by assumption. Code changes from the linked six-site checker are the permitted-product list, weights, target and full-replay assertion.

There are exactly 3g one-double and g two-double unoriented raw nonunit 026 axes, where g is the count of true positive-charge 121s. The published [unrestricted two-double cap 35](https://github.com/mxym/math/commit/93da27eb047d7fe8a52867957f924e9060f14dac) remains valid, so all ranks satisfy **E5_non ≤(3·4+35)g=47g** rather than 92g. If genuine 026 is absent this bounds all E5, with no ban on genuine 016 or 337. This does not exclude any entire rank.

    c++ -O3 -std=c++20 check.cpp -o check
    ./check 0 1
    ./check 0 2
    ./check 0 4
    ./check 5 4

Exit 0 from all four runs, with the full counts and zero unresolved, is required. The 16 cap for the 18-signature uses additional marker absences and is not substituted here.

Independent full cold replay: rebuilt the C++20 source, all four complete disjoint orbits exited 0 (71,616 / 140,154 / 122,588 / 7,436), zero unresolved in each, maximum conservative multiplicities 1/2/1/1. This reproduces the all-rank cap including red, not only the previously proved red-free bound.
