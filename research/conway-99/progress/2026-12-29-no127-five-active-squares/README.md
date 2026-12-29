# Hundreds of double-121 edges must carry at least five active clean squares

Zhang, Yongxian

Suppose the rank-38 graph has genuine 018 and neither genuine 026 nor genuine 127. If genuine 020 is also absent, at least **161 distinct double-121 edges each lie on five or more distinct active clean-226 squares**. If genuine 230 is absent instead, at least **324** such edges occur, and at least **201** double edges each carry six or more active squares. The counts refer to edges, not independent or vertex-disjoint collections. We do not assume that five co-occupants are impossible.

Write g,G,d for the counts of positive-charge genuine 121 fields, positive-charge genuine 226 fields, and double-121 edges, respectively. The [physical incidence proof](https://github.com/mxym/math/commit/59aa7055d7fc84d974ebd59b0071e3187c7754e4) gives: g≤2772 and is even; d≥g/2−693; all genuine 226 fields are clean and come in diagonal-switched pairs; there are G/2 active squares, each meeting four edges and at most eight on one edge. Thus the incidence I on the double edges is at least 2G−8(693−d).

Two exact original-221 prices on the corresponding absence subfaces are:

|Additional absence|Exact lower bound on 3g+2G|Consequent even lower bound|
|---|---:|---:|
|genuine 020|154405497372330 / 13163264939|11732|
|genuine 230|4455927138636980876181872553466 / 359928819810413522191189053|12382|

These use the [no127 inventory](https://github.com/mxym/math/commit/dc8c60141ff2aca1c6dccfe4ccc3abc0ceb718e6). The extra zero row for 020 is only its actual axis count L20=0. For 230 the extra zero is only its genuine count G230=0. Neither equality imposes any raw station-tagged zero or any vanished mixed-pair row. Neither price assumes an upper bound less than eight on the occupancy of a double edge.

Let h_n count double edges of occupancy ≥n. Subtracting the first n−1 incidences allowed on each double edge gives, for 3≤n≤6,

    (9−n) h_n ≥ I−(n−1)d ≥ 2G+(9−n)g/2 − 5544−693(9−n).

For the right side, 2G+(9−n)g/2=(3g+2G)−(n−3)g/2; use g≤2772. For no 020, this implies h3≥339, h4≥268, h5≥161. For no 230, it implies h3≥447, h4≥398, h5≥324, h6≥201. A universal cap at four in this physical setting would therefore exclude both subfaces; such a cap is not proved by these prices.

Reproduction: run `python3 -IB verify.py` in a full checkout (or pass the same five source paths as in the linked no127 inventory). The verifier checks every original coordinate and the complete integer accounting.
