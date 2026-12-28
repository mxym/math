# The signed edge crown uniquely reconstructs any two-edge / two-edge 125 reflection

Zhang, Yongxian

**Theorem.** Fix an edge e=uv in a hypothetical SRG(99,14,1,2). Prescribe the signs at the 24 tips (neighbors of u or v other than u,v and their unique common neighbor c). At most one ordered genuine 125 reflection pair (Y,Y') at e has this prescription when both positive shores have two edges. There is no modular rank, marker palette, cycle, negative-shore or number-of-crossings assumption. The theorem distinguishes actual fields, not merely their induced diagrams up to isomorphism.

A genuine 125 has seven positive, eighteen negative, seventy-four zero sites and satisfies AY=−4Y−2·1. Reflection in a positive edge gives Y'=d_u+d_v−Y, with d_x=(3I−A)e_x. The positive edges form a matching; foundations are in the [fixed-four positive ends theorem](https://github.com/mxym/math/commit/53ae1155ce0a454783b0eac75854b4334a397b9c). Each positive edge end therefore has seven negative neighbors. The cap c must be negative (d_u+d_v gives −2 there). The 24 tips are a pair of 12-sets, each containing six red (old negative) and six blue (old zero); their signs interchange in Y'. Outside the closed neighborhoods of the roots, called *blind* below, Y has 5 positives P and 5 negatives Q, while Y' reverses them. Both P and Q induce exactly one edge. A blind vertex sees four tips if nonadjacent to c, two otherwise, by the two common-neighbor equations with u,v. No adjacency between two blind vertices is prescribed in advance.

**Signed difference.** Suppose two distinct pairs with the same signed crown exist. Denote their blind sets by P,Q and R,S (old positives first), and put a=|P∩R|, b=|Q∩S|. The two old fields already share c and twelve negative tips; the two reflected fields do too. By [fifteen negative coordinates determine a genuine field, in all ranks](https://github.com/mxym/math/commit/aae3d3bc1da3091174e9ce53f1046b9516a7db84), a,b are each at most one. The difference W between the two old fields is supported on blind sites and satisfies AW=−4W. Write its positive and negative absolute weights as p_i,n_i, respectively, on disjoint shores; individual weights are 1 or 2. Crossed sites P∩S or Q∩R are **not** assumed absent: they receive weight two. Both shores have total weight s=10−a−b. Write D₊,D₋ for the numbers of double sites and E₊,E₋ for the sums of weight-products on internal edges of the respective shores.

At every W-zero vertex, the positive and negative neighbor weights are equal. Write C for this common number at c. For a tip t write k_t for its common number. Double-counting incidences from the positive shore to the 24 tips gives Σk_t=4s−2C. Let Z denote the total binomial pair counts, **both signs summed**, on W-zero vertices other than the tips and c. For example a W-zero seeing three positive and three negative units contributes 6 to Z, whether or not two units come from one double vertex.

**All 99 vertices are priced.** Total positive neighbor-pair units, summed over their centers, are
~~~
 Σ_x binom(Σ_(i~x) p_i,2) = s(s−1)+12D₊−E₊ .
~~~
To see this, two distinct positive sites of weights p_i,p_j have 2−1_(i~j) common neighbors. At each double site, the pair of its two units has its fourteen neighbors for centers. At a negative site of weight n_i, positive neighbor weight is 4n_i+t_i by AW=−4W, where t_i is its total negative neighbor weight. Thus binom(4n_i+t_i,2)≥binom(4n_i,2)+4n_i t_i. The negative-site contributions total at least 6s+16D₋+8E₋. The tips and cap contribute at least 4s−2C−24+binom(C,2) by binom(k,2)≥k−1 at every tip. Contributions at positive sites are nonnegative and may be discarded. Add this inequality for the two orientations to obtain
~~~
  9(E₊+E₋) + 4(D₊+D₋) + Z
    ≤ 2·[s²−11s+24 + 2C−binom(C,2)].
~~~
For every nonnegative integer C, 2C−binom(C,2)≤3.

Each of P,Q,R,S has one internal edge. If a=0, the edges in P and R survive on opposite W shores. If b=0, the same holds for Q and S. Hence E₊+E₋≥4−2(a+b). This remains true if one positive edge in P coincides with the positive edge in S: both ends then have W weight two, supplying 4, not just 1. More generally each edge whose two occurrences are uncancelled contributes their product to the relevant positive book.

* a+b=0: s=10 and the last display would give 36≤34, impossible.
* a+b=1: s=9 and the lower bound 18 matches the absolute upper 18. Necessarily E₊+E₋=2, Z=0. By symmetry of old and reflected fields assume a=1,b=0; write x for the common positive point. The edges in Q and S already account for two units. The internal edge of P must contain x, since otherwise its endpoints survive on W's positive shore and supply an additional edge unit, even if the edge coincides with one already counted (product multiplicity). Thus x is a positive matching end and has seven old negative neighbors. At most four can lie among the red tips and c: if x is adjacent to c it sees only two tips, otherwise four. At least three neighbors lie in Q, all contributing negative units of W since Q∩S is empty. But x is W-zero and blind, so Z≥6, contradiction.
* a+b=2: s=8 and the upper bound is 6. Since each weighted edge costs nine, both W shores are independent. Write x for the common P,R point and y for the common Q,S point. Each P and R edge must contain x, each Q and S edge must contain y. The positive end x has at least three neighbors in Q as above; at least two lie in Q minus {y}. In addition x sees its R-edge mate in R minus {x}. Together these supply at least three W-negative units even if a site lies in both sets (double weight). Hence x contributes at least 6 to Z. Applying the same reasoning to the reflected pair, y contributes a further 6: the difference of the reflected fields is −W and y lies outside the tips and c, distinct from x. This contradicts Z≤6.

These cases exhaust all possibilities. The actual 24-tip sign vector plus the rooted edge suffices, not two separately reconstructed halves of its neighborhood. This does not say that each such sign vector occurs or that the total supply of 125s is already contradictory.

**Check.** `python verify.py` uses only the standard library to check the weighted ticket identities, the integral cap maximum, multiplicity debit and all three incompatible prices. The proof is otherwise purely combinatorial.
