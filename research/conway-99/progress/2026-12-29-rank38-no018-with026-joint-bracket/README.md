# A two-sided joint polygon for the 026-positive, 018-free rank-38 entry

Zhang, Yongxian

Let B be the number G337 of positive-charge 337 fields (no division by two), T the number L26−4g of genuine unoriented 026 axes, and F the number of unoriented Fano axes. Suppose the rank of 27I+J−9A over F7 is 38, genuine 018 is absent, and T≥1. The following are simultaneous necessary conditions, not examples.

| inventory | F≤54 | F=55 |
|---|---:|---:|
| B range | 4,416…99,189 | 4,387…99,213 |
| T upper | 104,650 | 104,755 |
| B+T upper | 152,982 | 153,100 |
| B+2T lower | 90,916 | 92,083 |
| B+3T lower | 91,808 | 92,887 |
| B−T range | −89,746…94,105 | −89,825…94,121 |
| 2B+T upper | 240,695 | 240,835 |
| B+2T upper | 249,544 | 249,785 |

These cases exhaust the entry by the [Fano-55 bound](../2026-12-28-rank38-fano55-and-no018-337/). The latter case also needs T≥301. Include the earlier [whole-entry prices](https://github.com/mxym/math/commit/d784fb78a69681bf903606d751227e0f541cdaed) B+T≥69,038 and 2B+T≥90,086. In particular, if T=1 then **91,805≤B≤94,106** (first column only). If B=4,387 then **81,312≤T≤94,212** (second column only). The slopes matter: the extrema in different rows need not occur together and none are asserted attainable. Equivalently, at fixed B use all applicable rows as integer lower and upper bounds for T and take their intersection. This does not close the entry.

## Physical input to the prices

Use the notation and unconditioned 221-coordinate rows of the preceding whole-entry prices: absent genuine 018 kills its pair and triangle coordinates, D≤141, g+8D≤2772 and the ordinary angle count satisfies 2Σb=D(D−1)≤140D. Here g=G121. The sharpenings below use literal grid and native-field counts; none is imported from a no-026-only calculation.

In the [whole-entry nonliteral-042 correction](../2026-12-25-rank38-independent-042-whole-entry-bracket/) use S=C123−99, E=693a770, θ=693a3803, ψ=295218a912−96S+10E, J=C222, W=C028/2−6S+E and r=693a486−26S+6E+2θ+4ψ. Write

    base=C042/2−560S+132E−14θ−27ψ−1155J−140W+3r−4158.

The nonliteral inventory correction gives base≥ℓ where ℓ is literal 042 stock; 4158 counts the physical four-cycles, and is not a second allowance for literal stock. See the [native grid incidence ledger](../2026-12-27-native042-grid-incidence-stock/). The [28 physical grid prices](https://github.com/mxym/math/commit/f6541c4b89be67c37dbaab04a297c0edb8c3f9f5) give ℓ≥1921. Alternatively use ℓ=3696−K−b1−4b2+H3, where K is the squared triangle-grid-degree sum, bj counts *nongrid* prism field classes of multiplicity j and H3≥0. Multiplicities are at most two. The leftover L=C339−231−22J counts all available remaining native fields, not physical prisms: b1+4b2≤4L.

A second independent upper bound is b1+4b2≤4I+J1 where I=98,406a1023, J1=49,896a1823. These are exact counts of charge-3 cost-39 fields with respectively independent or one-edge positive triple. Indeed Σh(h+1)/2=3, so three positive singleton sites consume the entire budget and force all others to be 0 or −1. There is exactly one positive triple, and the two multipliers count the underlying unordered triples. By the [native C339 prism-fiber classification](../2026-12-22-native-C339-prism-fibers.md) an independent positive triple can account for multiplicity ≤2 and a one-edge triple for multiplicity ≤1; triangle types are not needed for these nongrid fibers. The no-three-equal nongrid result is used here without any palette exclusion. Thus the coefficients 4 and 1 bound the **squared** multiplicity in the two cases, not just the number of prisms.

Universally K≤830; also K≤776+9H, where H counts physical triangles of grid degree at least four. Every edge in one of these triangles is non-double-121 by the [rank-38 local grid theorem](https://github.com/mxym/math/commit/490cfacc9e8bbdf9db0ebf516adee0e4b1477b1c), so 6H≤2772−g (distinct triangles share no edges). See the [high-grid tariff](../2026-12-28-high-grid-triangle-tariff/). This proves the four nonnegative rows base−1921, base+4L−2866, base+4I+J1−2866 and base+4L+3(2772−g)/2−2920.

At F=55 the [Fano endpoint ledger](../2026-12-28-rank38-fano55-and-no018-337/) gives d=7−e_X≥4 and a=293+2(c+d) from its 1,485 pairs and b+3(c+d)=1,192. Each product-one pair pays distinct genuine 125 and 026 fields, with three internal edges on each shore of the latter. Thus a≤min(G125,T,E26/3), E26=119196a478−6g, and c+d≥4 also consumes available V230/2 and U228/2+G335/4 in the published ledger's normalization.

## Reproduce

Run `python3 -IBu verify.py` in this directory in a checkout (standard library, assertions enabled). Or supply the three published inputs explicitly: `python3 -IBu verify.py atlas.zip base.py stock.py`. The four chunks decompress to SHA-256 `9ad10d9e7182508f1658e733e51beaeb5a3a4218095d422d3d8cca599970f23c`. The checker reconstructs all 221 original coordinates and checks exact rational equality, nonnegative multipliers on inequalities, and endpoint/slope rounding for each of the 20 duals. Final line: `PASS 20 original 221-coordinate certificates; 2144 terms; [4387, -99213, -104755, -153100, 90916, 91808, -89825, -94121, -240835, -249785]`.
