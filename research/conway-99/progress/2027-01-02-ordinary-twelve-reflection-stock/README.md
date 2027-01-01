# Short fields forced by twelve ordinary axes through an edge

Zhang, Yongxian

In a hypothetical rank-38 Conway graph, an edge traversed by twelve ordinary 016 axes forces (i) at least 38 distinct genuine, unoriented 024 axes and (ii) a genuine 020 or a genuine 026 axis. More precisely, if there is no genuine 026, then it forces at least one genuine 020 and 46 distinct genuine 024s. If there is no genuine 020, it forces at least two different genuine 026s. These are whole-graph banks arising at a **single** edge; do not sum over several edges without a reuse argument. We do not exclude twelve axes altogether or claim realization of the surviving frames.

## An exact signed-combination test for arbitrary edge loads

Orient ordinary axes f_i at a physical edge pq with value +1 at p and −1 at q. Put D=d_p−d_q for d_v=(3I−A)e_v; then D has norm squared 56 and f_i·D=14. The 27 stations in the union of the two closed neighborhoods are p,q, their triangle mate, and two exclusive banks of twelve tips each. The outside set has 72 stations. Each f_i has four positive and four negative entries outside. At each such station at most one through axis has each sign: two agreeing positives there and at p would force them to share the full square through p containing that positive station; they already agree negatively at q and the known square intersection would put the station adjacent to q. Reverse signs for the negative case. The same argument is also explicit in the [twelve-axis front](../2027-01-02-ordinary-twelve-endpoint/README.md). We use the unconditional [rank-38 same-shore theorem](../2026-12-28-rank38-ordinary-016-cap142/README.md) here; no transfer of that premise to another rank is needed.

Let G be the signed product matrix and let X_i,Y_i be the three additional negative and positive tips at p and q of axis i, respectively. For different axes i,j, define

    C_ij = 2 + |X_i ∩ X_j| + |Y_i ∩ Y_j| − G_ij,
    d_i = Σ_{j ≠ i} C_ij.

The positive contributions to G_ij on the 27 named stations are exactly the displayed three terms before subtraction. Outside, every coincidence is opposing, so C_ij counts actual stations, including multiplicity two when both orientations occur. Of the eight outside occurrences on axis i, exactly d_i have another owner and the rest are private to i.

Take any integer coefficients a_i and k, and form Z=Σ a_i f_i−kD. Outside the 27, the complete absolute-value multiset is obtained by taking |a_i| with multiplicity 8−d_i and |a_i−a_j| with multiplicity C_ij for each unordered pair. Fill any unused stations to 72 with zeros. This works for signed coefficients and does not require guessing which direction occurs on a singly opposing pair. At p,q the values are opposite numbers with first value Σa_i−4k; at the triangle mate the value is zero. At a tip j on the p side its value is k−Σ_{i:j∈X_i}a_i, and on the q side it is −k+Σ_{i:j∈Y_i}a_i. These formulas give the exact maximum absolute entry, and

    ||Z||² = aᵀGa −28k Σa_i +56k².

All statements here apply also to eleven through axes, peripheral or central, with their actual X and Y. The count of twelve-axis frames below is rank-38 specific.

## Physical receipts

The [rank-38 twelve-axis front](../2027-01-02-ordinary-twelve-endpoint/README.md) and the [published checkpoint](../2027-01-02-ordinary-twelve-endpoint-seventeen/input.txt) supply 58 physical incidence representatives and 165 signed Gram lifts. All twelve axes are central there, so X_i and Y_i are the same triple under the physical matching of the banks. The [rank-free no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/) supplies the premise, for every palette. The verifier pins both inputs and regenerates all 165 products rather than trusting a list of shell counts.

Test differences of two axes, and for a set I of size 3,4,5,7,8,9 or 12 test Σ_{i∈I} f_i−kD, with k the nearest integer to |I|/4 (rounding up on a tie). It suffices to test this subset; we make no assertion that these are all points of a lattice. In 16 records the twelve-axis sum minus 3D has nonzero squared norm 6 or 10 (four or twelve cases), below the integral neutral minimum 14. In five further records a generated signed-unit vector of norm squared 16 has absolute product strictly between 4 and 16 with a through ordinary. Both the putative new axis (the test checks that its entries are unit) and the old axis are genuine 016s, contradicting the [all-rank product classification](../2026-12-28-all-rank-016-product-three-excluded/README.md) for distinct genuine axes. Thus 144 records remain.

For every tested signed-unit Z of norm squared 20,24 or 26 we have a genuine axis in the indicated shell, not merely a raw norm. Distinctness is certified conservatively: record the actual inner products of Z against every through axis and D, identifying a row with its negative. Distinct resulting keys cannot represent the same unoriented axis. No independence of a lattice basis and no floating-point test is needed. Where an impossible short vector or angle is detected the whole Gram record, not an individual candidate axis, is excluded.

Of the 144 remaining records 132 exhibit a genuine 026. In order from zero in the pinned 165-record table, the other twelve are listed below. Entries are certified lower bounds, not exact populations in the graph.

| Record IDs | Genuine 020 | Genuine 024 |
|:--|--:|--:|
| 5, 6 | 1 | 46 |
| 28, 29, 30 | 6 | 53 |
| 31, 32, 33 | 4 | 48 |
| 108, 122 | 1 | 48 |
| 123, 125 | 3 | 47 |

Across all 144 accepted records the number of distinct exhibited 024s is at least 38 and twice the exhibited 020 count plus the exhibited 026 count is at least two. This proves the statements above.

**Reproduce.** Standard Python 3.10+ and a C++17 compiler. Run `python3 -IBu verify.py` with the two upstream directories alongside this one, or pass `--up PATH --checkpoint FILE`. This recomputes the shell counts with integer arithmetic. To regenerate the 58-frame checkpoint itself, use the full front-end replay in the first upstream directory.
