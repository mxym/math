# Both hats lie in the 18-site component under the (5,5) girth-seven split

Zhang, Yongxian.

Assume a true337 without signed-unit 026 has two negative components, each of edge excess five, and negative girth at least seven. The [previous ball result](../2026-12-22-337-two-components-girth-seven-ball/README.md) gives their orders 17 and 18, with at most one hat in the 17-site component. We now exclude one hat in each component: **the two hats must both be in the 18-site component**. This is rank-independent; the resulting distribution itself is not excluded here.

Suppose there is one hat H in the small component. By the prior hat-root ball pruning, a=0,b=4: its four negative neighbors are degree-two sites, and each is followed by a distinct private cubic negative in level two. These four are four isolated sites in the induced graph on lows, and the tree reaches the full component. The eight level-three frontier sites are the four remaining privates and four remaining lows. The six extra edges on this frontier form a forest; a girth-seven cycle would require seven edges. Its degree sequence is four 2's (the privates) and four 1's (the lows). Thus it consists of two paths. If any edge joined two lows, one path would be P2 (both are endpoints) and the other P6. Four disjoint pairs of sibling frontier sites, one pair for each level-two parent, need distance at least five or must belong to different paths. At most two such pairs use the P2 sites and at most one lies in P6, impossible. No low–low edge is possible in the 17-site component, and the hat there has zero high neighbors.

For the 18-site component rooted at its sole hat, write a for the hat's number of high neighbors and s for the number of edges between low sites. Use the previously certified, pure-Python radius-three enumeration `two-components-girth-seven-ball-verify.py`; no private-root coloring, inequality solver, or isomorphism reduction is required. Every legal physical component occurs (tree arms at fixed root sorted, possible degree assignments in frontier/outside and all short-cycle-compatible completions exhaustive). On its 4,516 ordered completions `count-18-onehat.py` gives the following complete histogram:
```
(a,s)    (0,0) (0,1) (1,0) (1,1) (1,2) (1,3) (2,1) (2,2)
count     2304  1296   192   464   152     8     8    92
```
In particular s+a≤4 in every completion. By the [exact cross-wing identity](../2026-12-21-337-far-components-at-least-nine.md) for the full 337, e(Zp,Zq)=12−c+a_total, where c is the number of components of the low-vertex forest and a_total is the total number of negative hat–high edges. Equivalently the two hats contribute 4−a_total edges to the near-zero decks, and the paired-forest equation is e(F)=e(K)+1. Because the 17 lows form a forest, c=17−s_total. Therefore s_total+a_total≥5. The small component contributes zero to both terms, contradicting s+a≤4 in the large component.

Run `python3 count-18-onehat.py two-components-girth-seven-ball-verify.py`. The larger previous certificate's full zero list is not rerun by this driver. Source inputs: the earlier 16+19 / 17+18 ball capsule, and the exact cross-wing count in `2026-12-21-337-far-components-at-least-nine.md`.

Independent pure-Python replay reproduced all 4,516 completions and this histogram in 18.6 seconds.
