# A four-parent pattern forbidden at a repeated Fano flag

Zhang, Yongxian

Fix a maximal extension with exactly one eligible Fano line. Let three nonendpoint eligible Hoffman cocliques use the same physical Fano flag (p,q). They intersect pairwise in eight. A common exterior R point z cannot have both parent edges crossed against this flag: if i and j are its graph neighbors in the two Fano shores, it is impossible that i~q and p~j. Nine exact certificates give this and some additional necessary exclusions. Neither the whole triple nor the rank-42 palette is excluded by these certificates.

Use the W/F/R partition and two real R common children x,y of p,q from [the four-per-flag proof](../2026-12-22-fano-flag-at-most-four/README.md). R sites are labeled by both Fano parents (i,j), with exactly 2−A_ij sites per pair; r in R always has three W neighbors. The two anchor parent triples W_x,W_y are disjoint. In particular there are 52 eligible R sites outside N(p)∪N(q). The three selected cocliques' R parts have size20, pair intersections6, and triple intersection t=1 or2 by the general three-eight-overlap theorem. Put h equal to their summed R occupancy. On the 68 R sites excluding x,y, the respective h population counts at h=0,1,2,3 are (26−t,3(8+t),3(6−t),t). Choose any actual triple-common z in R, so h(z)=3.

## The exact projected station Gram

In the minus-four eigenspace remove the W and F station spans and then the two residual anchor marks of x,y. The coclique residual Gram at this point is 14I−(14/5)J on the three cocliques: the first projection gives 14I−2J and the anchor projection subtracts (4/5)J. For an R site u different from x,y, let k_x,k_y count its W neighbors in W_x,W_y; let v_x,v_y indicate graph adjacency to the two anchors; let a count how many F parents of u are p or q, and let e count their two crossed adjacencies to p and q. Its pairings with the three coclique residuals are η−[u∈C], with

    η = (4−3a−e−v_x−v_y−(k_x+k_y)/3)/5.

This follows by removing the x,y projection explicitly from the coordinates in the four-per-flag proof. The two pairings with the x/y stations *before* removing them are

    g_x=(4−3a−e)/49−v_x/7−k_x/21,
    g_y=(4−3a−e)/49−v_y/7−k_y/21.

Subtract the associated two-station projection using inverse (7/20)[[12,2],[2,12]]. Then project off the three coclique residuals using the inverse (1/14)(I+J/2). In a stationary pair product this last contribution is

    [3ηη′−ηh′−η′h+t0+(3η−h)(3η′−h′)/2]/14,

where t0 is the number of cocliques containing both sites, thus t0=h when the second site is z. To get pre-anchor stationary entries, use the original Π entry, subtract the W projection from its actual W-parent overlap, and subtract (3a′+e′−2)/49, where a′ counts parent coincidences of the two stations and e′ their crossed F adjacencies. These are respectively the W and F projection formulas from the four-per-flag proof.

The generator uses the exact scale 308700 for all final stationary entries. Every site signature must have nonnegative residual self-product. Every other station compared to z must have a positive semidefinite residual 2×2 Gram. These are purely necessary constraints and use no guessed residual dimension.

## Local signature rows and verification

An R signature at a station other than x,y,z gives its two F parents, its counts k_x,k_y into the two original W triples, its adjacencies to x,y,z, its occupancy h, and three intersections with the W-parent triple of z (split among W_x, W_y and their complement). The code checks the literal capacities, the exact codegree bound with each anchor, membership compatibility with the shared p,q label, and the station Gram above. Labels of z are reduced under the eight ordered-flag automorphisms of the Fano incidence table, under the duality that preserves the chosen pair, and under the swap x↔y. These are relabelings and neither assume nor imply further global graph automorphisms. Exactly twenty-three candidate z signatures result, before imposing the population rows.

The rows in generate.py count:
- Exact R parent-label capacities, with x,y,z removed, and the four h populations.
- The F-parent incidence sums for h, for contacts to each of the three fixed anchors, and for each W contact-set. A physical F site meets any absent Hoffman coclique in four neighbors; two F/R stations have 2−A common neighbors. Subtract contributions from fixed anchors and F-parent edges.
- The W group pair moments using exactly two common neighbors of any distinct W sites; the W-to-anchor edge caps using exactly one common neighbor on each edge; and coclique occupancy around each W site (four neighbors per coclique).
- The aggregate h-square and fixed geometric overlap moments. A remaining R site cannot share two W_x parents with z: those two parents would already have the common neighbors x and z. The same applies to W_y. The code enforces this safely while listing signatures.

Run `python verify.py`; it uses the standard library and exact arithmetic only. It rebuilds all nine selected systems and verifies each integer linear combination of equality rows is coefficientwise nonnegative with strictly negative right side. The six and three exclusions in the two t cases do not assert that any of the other profiles is realizable. The only candidate crossed-twice signatures are anchor numbers 0 and 1; they are excluded in both t branches. This is the asserted rank-free geometric obstruction.


The [exact replay archive](fano-triple-flag-crossed.tar.gz) has SHA-256 `e0ca4ac5b0bb34bbeeb5adf9f3865ac0e28769e1647b48ff6b82ff373bfba598`.
