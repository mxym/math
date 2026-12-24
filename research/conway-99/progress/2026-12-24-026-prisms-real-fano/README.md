# A Fano move cannot change a saturated three-cube word

Zhang, Yongxian

Fix an actual oriented frame of three disjoint signed cubes in a hypothetical srg(99,14,1,2), with the three sources `u_i=t+w_i` a triangle of true, independently shored 026 fields of pairwise half-distance eight. Consider another such triangle `u_i′=u_i−g` on the same named, oriented frame, where (g) is a genuine signed Fano field. These hypotheses and the majority mask (a) of parameter (q) are as in [the cross-word theorem](https://github.com/mxym/math/commit/2b8549556affd3b186f504bfecb017be60c3d8ac). We prove, without a rank or missing-shell assumption:

1. A Fano move cannot join parameters 1 and 3. In conjunction with [the 2-to-4 obstruction](https://github.com/mxym/math/commit/c47b2f5ebe7a5b7a36e531f25e946b1e1f1f9708) and the cross-word theorem, **every Fano move changes the parameter by at most one**.
2. If either word has parameter 4, **the entire 24-site word is unchanged**. Thus the no-337 [fixed-word no-edge theorem](https://github.com/mxym/math/commit/f0b838387165c89c889e386f1862f88d64ba06f0) gives an isolated vertex in the full fixed-frame translation graph, not just in a fixed-word induced graph. With 337 allowed, all possible moves at such a vertex are still fixed-word moves; at rank 38 their degree is at most three by [the four-star obstruction](https://github.com/mxym/math/commit/0c28d8d6545e5d90a87ffe5d2e554bfcb7c2d7a1).

Neither conclusion rules out the parameter-4 source triangle itself. No absence of 018 or 020 is used. The finite computations below only reject necessary physical placements; there is no graph-generation or oracle assumption.

### Coverage of the 24 frame sites

Use the [36 normalized matching frames](https://github.com/mxym/math/commit/e83c8e2fdb846f76200f41083ab9f6fddee1ed96): the three inter-cube edges in each sign are matchings; fix the positive matchings on pairs 01 and 02 to be the identity, and require the two sign matchings to differ by a 4-cycle on each pair. Cube permutations, simultaneous label conjugation and simultaneous sign reversal give 36 orbits of 5,184 possibilities. The script reconstructs these orbits, not just the survivors.

At a site (v) in cube (j), the permanent sign is the intrinsic sign times ((-1)^{a_v}), and its activity in source (i) is (a_v) toggled when (i=j). No cross edge has two majorities. Let (L(v)) be the three internal cube neighbors, (C(v)) its two cross neighbors. Its required degree to the common 18−q exterior support is
- (3-|L(v) ∩ a|) if (v ∈ a);
- (1+|L(v) ∩ a|-|C(v) ∩ a|) otherwise.

Reject negative demands. The q=3 cube mask has both signs by [the real q1–4 theorem](https://github.com/mxym/math/commit/199b6e7ceaea0cf2b2b4fbdbb2f46ee637d0a9e1). In case 3→1, exactly two old majority sites per cube are removed and none added, by the cross-word theorem, so all target masks lie among the subsets retained by the first loop. For 4→3 or 4→4, try all distinct masks. The case of unchanged q=4 mask is *not* included in the search or claimed to be impossible without an extra hypothesis.

The changed sites (G=a △ b) are the entire intersection of the Fano with the frame. Their Fano signs are their old permanent signs. Apply the cross-word signed-cell and separate-shore mass bounds at each cube. Each unchanged core site sees at most one Fano neighbor of either sign. Sites inside (G) cannot be adjacent on a common Fano shore. Next embed (G), as an induced signed subgraph, in the actual 14-site Fano complement: the nonzero vectors and covectors of (F₂³) with adjacency at pairing 1. Enumerate positive images up to putting the successive rank-increasing vectors into the named coordinate basis, an invertible change of basis with the corresponding contragredient on covectors. Enumerate **all** negative images with their exact matrix of pairings. This skips no embedding. The first rapid pair-of-shores test can accept an oriented embedding with either shore listed first, but never rejects a true one.

### Physical extension on the union of both supports

Each exterior Fano site (x) is present in all old sources (old class) or all new sources (new class); its actual sign is its Fano sign in the old class and the opposite sign in the new class. This follows from signed unitarity at each Fano site in (u_i-u_i'=g), and from the common component outside the frame. Among all old sources the transferred positive count (k) is simultaneously 3 or simultaneously 4 by the cross-word theorem; seven old sites are removed altogether. For each embedding and both (k), enumerate every choice of old-class exterior sites consistent with these two counts in (u_1). The other choices are the new class. This does not assume no 337.

For each exterior Fano site (x), choose its full 24-bit frame neighbor row (m_x). In each cube there is at most one neighbor of each intrinsic sign, since two like-sign cube vertices already have both common neighbors inside. The signed sum of the three rows over the three cubes is the same in each cube, because (w_i-w_j) vanishes at (x) and is a neutral eigenfield. Thus either there is a single same-sign contact in each cube, or there is a pair of opposite contacts in every cube of some subset and no others. These are exactly the 128 single and 4,913 balanced trial words. They include all possible rows before the following necessary tests:

- On (G), every row must agree with the labeled Fano adjacency. Each core site visited by an old row must have permanent sign opposite the occupant and positive old exterior demand; use its new permanent sign and new demand for a new row. This is because the row belongs to the common exterior support in its active family and every core site occurs in some member of that family.
- In each of its three occupied sources, the neighbors of (x) already specified in the frame and among its exterior Fano neighbors in the same class number at most four. Each source induces a 4-regular bipartite support.
- No row may add a common neighbor to a core pair that has already exhausted its codegree on the frame. A same-shore Fano pair already has both common neighbors in the Fano; an opposite-shore pair has no Fano common neighbor. More generally for any pair of known vertices in the extended graph the known codegree is at most 2 minus their adjacency indicator. In particular at an exterior Fano site (x) and core site (v), the known count is the core neighbors of (v) on (m_x), plus the exterior Fano neighbors (y) of (x) whose row contains (v). This expression is monotone as rows are assigned.
- Each unchanged core site must see either no Fano sites or exactly one of each sign (its Fano neighbor sum is zero, and same-sign Fano pairs have already exhausted both common neighbors on the Fano). Rows in either old/new class may not jointly exceed a core site's prescribed exterior demand in that class. Pairwise arc consistency only removes rows with no compatible row in another required position; the final search tests all remaining choices.

All these are necessary conditions at actual graph vertices, with integer calculations only. No test of a random exterior, numerical linear programming or explicit construction of the other graph vertices is used.

| Branch | Target word pairs after frame mask/demand | Signed cells and mass | Visible core | Embeds in the 14-point Fano | Embedding/class assignments with each row separately nonempty | Joint extensions |
|---|---:|---:|---:|---:|---:|---:|
| 3→1 | 213,956 | 73,888 | 3,203 | 1,035 | 283 | 0 |
| 4→3 | 19,800 | 1,924 | 50 | 50 | 11,080 | 0 |
| 4→4, distinct words | 336 | 96 | 96 | 96 | 1,184 | 0 |

The last-but-one column counts labeled Fano extensions and old/new assignments, not distinct input words. Among the 50 surviving 4→3 words the positive/negative frame contains 2+3 Fano sites in 38 cases and 3+0 in 12; all 96 surviving 4→4 words have 3+3. The 1,035 words in the first branch all have 3+3. To replay, use unmodified standard Python: `python3 -I verify.py q1-3` and `python3 -I verify.py q4`.
