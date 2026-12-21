# Cross leaf caps in the 337 companion forest

Zhang, Yongxian

Let b be a 337 with positives p,q, in a graph or fixed maximal seven-extension with no unit 026. Write C for their two common negative neighbors, L,R for the two four-site exclusive zero decks, and F for the 17 far negatives. Let K=C∪L∪R be the ten-site positive companion shore, inducing the already established path forest with component size at most four. Put D=3I−A and v=b−d_p−d_q, charge one and norm 35, with precisely two negative doubles at p,q and no positive doubles.

Take a cross edge xy of K, x∈L, y∈R. Its cap s is far from both p and q: a cap adjacent to p, for instance, would give the edge xs two common neighbors, p and y. The same argument works at q. Set w=d_x+d_y−v. Then w has charge one and norm 35, because the edge translation has norm 36 and inner product 18 with v. On x,y the values of w are +1, also +1 on the old p,q (each sees just one end). The other positive sites are exactly the old far negatives missing both endpoints. There are no positive doubles. Its negative doubles are precisely:
* the K-neighbors of the edge outside it (one per end of K-degree two, distinct because K is a forest);
* the cap s, if and only if s is an old far zero.

This follows from w=-v-A1_{x,y} outside x,y. The only site with two contacts to the edge is its cap, while a site with only one contact can become −2 just when it was +1 in v. The norm-35 field has at most two negative doubles by the existing raw-135 theorem.

**Middle edge.** If both endpoints have degree two, s must be old far-negative; otherwise w would have three negative doubles.

**Leaf edge.** If there is a single external K-neighbor t and s is an old zero, w has exactly the two doubles s,t. The field b'=w+d_s+d_t has charge three. Its norm is 37 if s,t are nonadjacent and 23 if adjacent: w·d_s=w·d_t=−12 and the two-site translation has norm 50 or 36. Charge three has absolute-sum floor 33, so the edge case is impossible; b' is a genuine 337 with positives s,t. Both p,q miss the far old cap s; if either missed t as well, its +1 in w would remain a third positive of b'. Thus t∈C. Conversely whenever the external neighbor is in C and s is an old far zero the construction is valid. Its new companion forest K' is exactly the disjoint union of the four-path p–x–y–q and the six old far negatives missing x and y, since those far negatives miss p,q by definition. The middle edge of this path is C–near in the new color partition (both x,y see s and exactly one sees t).

Consequently every edge of an all-near three- or four-vertex component has a far-negative cap. More generally the only cross edges allowed a far-zero cap are isolated cross edges, or cross leaf edges whose one external K-neighbor is in C.

## Stronger raw 040 population bound

In the [companion-lift counting argument](2026-12-21-337-040-fourteen-bridge.md), a positive triangle on an isolated-source output f uses a near cross edge whose cap is an old far zero. Consequently in its orientation-overlap expression one may replace m, the number of all near cross edges, by
```
   m0 = number of near cross edges whose outside K-neighbor colors
        are [] or [C].
```
Keeping the earlier notation n_i,e_i,d, the same proof gives an extra count per b of at least n_1+e_1+e_2+max(0,n_0+e_0−m0)−2d. Its minimum over the 151 original path lists is four, and the only lists achieving four are 101 and 103 in the published zero-based ordering. Both are discarded already by the 24 checked common-neighbor certificates. Thus on the actual graphs the extra count is at least **five**. Together with the ten injective forward lifts this establishes **G040−156U121 ≥ T_-+15B**, using only bounded-coordinate raw 040s; the subtracted 156U121 is the standard count of both ±3 classes (or omit this term to state the weaker bound for all raw040). In particular the bounded-coordinate total is at least 23B unconditionally in the no-026 branch, because T_-≥8B, and **46B** if all eligible 337 negative shores are triangle-free, because then T_-=31B. It does not establish that θ=0.

Replay by using the same typelist and certificates.json as in the fourteen-lift supplement, and replacing its m increment by
```python
        for j, (a,b) in enumerate(zip(path,path[1:])):
            if {a,b} == {1,2}:
                ext = (path[j-1:j] if j else ()) + path[j+2:j+3]
                m += int(ext in ((), (0,)))
```
Then assert E>=4 for each row and `tails == [101,103]` for E<5; both are certificate keys. The four surviving path lists with E=5 are 40,77,93,96. These are necessary path types, not known realized graphs.

The 151-list exact supplement was rerun and confirmed the two excluded indices.
