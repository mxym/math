# No edge of a fivefold ordinary square can support eleven axes

Zhang, Yongxian.

Assume a putative SRG(99,14,1,2) of station 7-rank 38 has **no ordinary light pair**, i.e. two ordinary 016 axes sharing a full square and having absolute scalar product two. Then **each edge of every fivefold ordinary square carries at most ten ordinary axes**. This holds without a restriction on how many axes use the edge peripherally. It does not assert that ten can be attained or exclude eleven axes on other edges.

## Take any six more occupants

Fix an edge pq of a square carried by five different axes, called the sources. If the edge has at least eleven occupants, retain the five sources and any six of the others. Orient all eleven positively at p and negatively at q.

On the p side, the 12 exclusive neighbors of p are in six mate pairs. By the [fivefold wing description](../2027-01-02-fivefold-ordinary-edge-packing/), the sources all use the other tip a of the square at p and have two further tips each. Those ten wings are all distinct, and only the mate of a remains. Another occupant cannot use a, and cannot use two wings of the same source. Its three tips therefore consist of either three wings or two wings and the mate of a. This concerns **the tips on one side**, not three full labels: private tips remain allowed.

For any two occupants, a common extra tip on either side implies a common full square through pq, hence also a common extra tip on the other side. This is the same-shore implication: two common vertices of one sign force the full square, and the two common vertices of the other sign must include the already shared one. They cannot agree on three vertices of either sign. Thus two p-side triples with two common tips are impossible, those with one common tip give product 4, and those with none give product 0, 1 or 2 by the [signed common-edge rule](../2027-01-02-ordinary-no-uniform-four-edge/).

## Two simultaneous capacity tests

The eleven axes each have eight sites outside p,q, their triangle cap and their two sets of twelve exclusive neighbors: four positive and four negative. Indeed p and q have four neighbors each on an axis, the shores are independent, and the triangle cap cannot be used. There are 72 such remote stations. No two axes agree at a remote station, since together with p or q this would force a square through pq whose sites are local. Hence a remote station is used at most twice, and then with opposite signs. There is no cancellation among the local sites since either exclusive neighborhood has a fixed sign.

Consequently for a pair with product w its number of remote cancellations is 0 for w=4 and 2−w otherwise. (A pair sharing a square has four agreements; one with disjoint tip triples agrees only at p,q.) Sum these counts once over unordered pairs to get C, and write dᵢ for the sum charged to axis i. Necessarily

    C ≥ 11·8 − 72 = 16,        max dᵢ ≤ 8.

Both conditions matter. Source pairs are all at product 4.

## Finite calculation

Use the [six-dimensional form and five-source inverse](../2027-01-02-ordinary-coedge-cap-twelve/). With products v against the sources and residual coordinate z in the norm-one line, the product of two additional axes is

    3(v·v′) + 4(Σv)(Σv′) + zz′   modulo 7.

Require self-product 2. At each source choose product 0,1,2 or choose one of the two wings for product 4. Retain the stated two- or three-wing patterns and test all seven z. This gives 1,480 rows. Compatibility uses just the intersections of tip triples and the residue test above. In particular **we do not require any physical mate matching on the ten wings**, or any test for unused wings. The four possible products have distinct residues, so the cancellation count is exact on every physical configuration.

Distinguish one of the six new axes. Permuting the five sources, interchanging their wing names independently, and negating the common residual coordinate allow its v to be sorted, each chosen wing to have the first name, and its z to be in {0,1,2,3}. Only this first row is normalized. Choose the five other compatible rows in increasing order, including indices lower than the distinguished index. Distinct axes cannot require the same row, since that would repeat an entire tip triple.

Of 48,304 completions, only 548 satisfy the total test:

| C | max dᵢ | completions |
|---:|---:|---:|
| 16 | 13 | 44 |
| 18 | 11 | 248 |
| 19 | 12 | 256 |

All violate the individual test. This proves the bound by contradiction. The counts refer to the indicated search with one distinguished row, not to isomorphism classes.

**Replay.** Run `c++ -std=c++17 -O3 eleven.cpp -o eleven && ./eleven` with GCC or Clang and assertions enabled. The code generates its entire row set and compatibility table from scratch. The final line must be `total 48304 large 548 possible 0`.
