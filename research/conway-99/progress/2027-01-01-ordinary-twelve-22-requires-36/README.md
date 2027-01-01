# No twelve-tip ordinary star has 22 lines and 35 full pairs

Zhang, Yongxian

On every palette of a putative station-rank-38 SRG(99,14,1,2), a vertex with twelve active ordinary-016 tips, 22 through lines and five active mate pairs cannot have exactly 35 full pairs. At twelve tips the only other mate count is six; in that case the [six-mate bound](https://github.com/mxym/math/commit/92a71643d5d87d87e17aa8f73add0c9954df4a7c) is 20 lines. The lower bound 35 at 22 lines, from the published *The 22-line star loses s=34; two eleven-tip boundary prices* together with its [lower-tier input](../2027-01-01-ordinary-star-full-degree-split/README.md), therefore improves to 36. This excludes a full line-and-edge-count layer, not 22 lines for every full-edge count.

## Tip charges

The ordinary [full-edge rules](../2027-01-01-ordinary-star-full-edge-23/README.md) give a graph H on 12 tips with s=35 full edges. Every one of the m=22 selected four-sets is a diamond (five full pairs, one private nonedge), with distinct private pairs; two selected four-sets cannot share a triple. Mate pairs appear in no selected set; apart from the five mates there are 66−5−35−22=4 further nonedges used by no block (gaps). For each tip let e be 1 if its mate is active, 0 otherwise; denote by a its number of blocks, b its private occurrences, c its full degree, g its incident gaps. Then

    b+c+g=11−e,     sum a=88,    sum c=70,    sum g=8.

Deleting the tip leaves at most 18 blocks on eleven or fewer active tips by the [eleven-tip bound](../2027-01-01-ordinary-eleven-four-cap-eighteen/README.md). Hence a≥4. At least O≥s+2m−61=18 distinct positive labels are sent to inactive tips. Each of the two receivers can receive at most 11, and if i is such a receiver with active mate u then m+O_i−a_u≤24: its twelve far neighbors receive at most two negative lines each; its positive contacts count the m centers and the O_i additional labels. See the [full positive-label rules](../2027-01-01-ordinary-twelve-double-high/README.md). Thus at each unmatched tip a≥22+(18−11)−24=5, and their two a's sum to at least 2·22+18−48=14.

The link at each tip consists of triples with no repeated pair. A block uses one pair in the full neighborhood if private at the tip and three otherwise. There are at most six mate classes among its possible partners, giving the first two inequalities below. For a full pair the other two corners of each through-diamond are distinct and cannot be mates of either end: its load is ≤4 for any paired end and ≤5 otherwise. Adding the full loads gives the third inequality.

    3a−2b ≤ binom(c,2)−max(0,c−6);
    3a ≤ binom(c+b,2)−max(0,c+b−6);
    3a ≤ (5−e)c+b.

In particular c≥4, since 3a−2b≥a≥4. Delete the tip, and also all full edges among the three remaining corners of its blocks. The second operation deletes 3b+2(a−b)=2a+b distinct edges, leaving R=35−(11−e−g)−2a. A mate or gap partner keeps all its full degree ≥4; a private partner loses exactly two full edges and so keeps ≥2. For any x≤e+g and y≤b, choose that many partners from the two groups. Counting edges incident with them gives R≥4x+2y−binom(x+y,2).

The script charges.py checks all these small integral ranges directly. The resulting 83 paired types and 99 unmatched types satisfy: unmatched a−c≤2; paired a−c≤1 except possibly at c=4,8, where ≤2. At c=4 the only possibilities for (a,b) are (6,6),(5,5),(4,4),(4,3). We call a (6,6,4) tip a *six* and a (5,5,4) a *five*. At a paired six, g=0.

## Forcing two sixes

Use the [ten-tip diamond table](../2027-01-01-ordinary-ten-tip-diamond-triangles/README.md): a ten-vertex graph with ≤27 edges containing 11 or 12 admissible diamonds has at most 32 triangles. Two private-only tips meeting in a common block must form its private pair, so two fives or a five and a six cannot be full neighbors. Removing two fives leaves exactly 27 full edges, at least 12 blocks and at least 34 triangles. Removing a five and a six leaves 27 edges, at least 11 blocks and at least 33 triangles. Indeed each original block contributes two distinct full triangles and loses just one at a private endpoint. Both combinations are impossible.

Suppose no paired six occurs. Among paired tips let l count fives, w count degree-four tips with a≤4, and h count degree-eight tips. Since sum(a−c)=18≤14+h−w, we get h≥4+w. Unmatched full degrees sum to ≥10 since their a's sum to ≥14. Thus 70=sum c≥60−l−w+3h, giving l≥2+2w. This forces two fives, impossible. Fix a paired six q. Its full neighbors form a four-clique F: each pair in F gets a different block and a different private leaf. Each full neighbor sees q, the other three in F, and three distinct leaves, so its full degree is at least seven.

If t is another degree-four vertex, it is not full to q. If t is a five, the preceding ten-tip bound already excludes it. If a_t=4, then b_t≥3, and deleting it and q leaves 27 full edges, at least 12 blocks and at least 44−6−(8−b_t)≥33 triangles. This is again impossible. Hence each degree-four tip other than q must be a six.

For completeness, suppose q is the only degree-four tip. Now 18≤15+h, where h is the number of paired degree-eight tips. Also 70≥59+3h, so h=3. There are just two degrees above the minimum distribution (one four, three eights, eight fives), but q must have four full neighbors of degree at least seven. The degree multiset is therefore one 4, seven 5s, one 7, three 8s, and equality is required in every individual upper bound on a−c. At the three paired eights this means a=10 and g=0. At the two unmatched (fives or seven) a=c+2 forces g=0; at the other six paired fives or seven a=c+1 forces g≤1. Together with g(q)=0 this contradicts sum g=8. charges.py also tests every degree multiset and all placements of the two unmatched tips independently. A second six is forced; it does not have to be paired.

## The final two charts

Call the second six w. The pair qw is not full: q cannot have a full neighbor of degree four. Since q has no gap, qw must be a mate or a private pair. Delete q,w to obtain the ten-vertex graph U with exactly 27 full edges and at least 32 full triangles. In the mate case, at least 10 (in fact exactly 10) original diamonds survive on U. Each six specifies a four-clique F in U; the six pairs of F acquire six distinct leaves in U outside F, each adjacent to both ends of its pair. These are six reserved full triangles. The two marks reserve 12 distinct full triangles, none of which may occur in the ten residual diamonds.

In the private case the sole shared block consists of q,w and two adjacent members of **both** full-neighbor cliques. Thus one specified pair A is the same pair in both charts. In each chart its other five pairs acquire five distinct leaves outside F on U (the sixth leaf for A is the other anchor). Ten full triangles on U are reserved, all distinct, and 11 further diamonds must survive. The two full cliques need not differ. Enforcing only these incidence and triangle conditions is a relaxation: any actual star necessarily passes them.

## Reproduction

Run `python3 -IBu verify.py` (Python standard library and a C++17 compiler). The upstream ten-tip table must be checked separately; no files from it or external catalogues are read here. boards.cpp enumerates all 156 six-vertex graphs up to the full 6! action and all sorted cross masks to a designated four-clique, exactly as justified in that table (32 triangles force such a clique). Equal cached 45-bit codes imply identical adjacency matrices after explicit relabelling; unequal codes need not represent different graph isomorphism classes. For every 27-edge graph reaching 32 triangles it tests that ten diamonds can be packed before sending it to the next stage, also flagging whether eleven fit. two.cpp enumerates all four-cliques, every injection of eligible full leaves, both q,w roles, and every compatible pair of resulting charts. On each chart pair it branches over at most one diamond on each of the 18 nonedges, trying every admissible choice **and** nonuse when enough other nonedges remain. It forbids all repeated triples, including each reserved full triangle. All recursions are finite and unbudgeted, with no floating-point tests. options --workdir DIR and --stop-after-boards expose the stream for independent rechecking.

An independent run on the complete nauty catalogue (not an input to the proof): among 596,191 isomorphism classes with 27 edges, 1,473 meet the triangle and ten-diamond filters and 43 allow eleven. It tested 1,474 compatible pairs of mate charts and 61,532 compatible pairs of private charts. Neither role gave a model. The standard replay may retain more isomorphic graphs; its own exact ledger and reconstruction digest are in expected.txt.
