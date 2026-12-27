# Blind-root socket code for the exceptional 125s

Zhang, Yongxian

In the [net source census](https://github.com/mxym/math/commit/34690b6a1da0416b0245a3548df86cc8574b5406), all eight T₁/T₂ orbits and twelve of the fifteen T₃ orbits admit a positive p which sees none of the six vertices on negative edges. It is unique on these 20 boards. The remaining necessary T₃ representatives 0,2,4 have no such p and are *not* covered by the conclusions below. The theorem does not presume that any necessary board occurs.

**Actual geometric encoding.** Write C for the six negative neighbors of p. They are clean, meaning isolated in the negative graph, so they choose one end of six different matched pairs in N(p), leaving one wholly zero pair U. With p and U fixed, C is a six-bit word. Write B for the six mates of C. Every other vertex is uniquely labelled by an unordered pair of nonmate tips, its two common neighbors with p. For the twenty boards just described:

- Each of the six remote positive vertices is labelled by one tip in C and one tip among the eight zeros B∪U. Each C tip occurs exactly once as a positive parent. Hence there are 42 possible positive labels and exactly one selected in each of six disjoint groups of seven labels.
- All twelve remote negative vertices have both parents among B∪U. Thus their support is a set H of twelve edges of the 27-edge graph on those eight tips obtained by deleting the single forbidden pair U. Write P for the set of the six remote positive labels.
- For b∈B, its H-degree is 2 plus its P-degree; for each hole tip u∈U it is 3 plus its P-degree. This follows from the 125 eigenrow, counting the already fixed p and mate of that tip. Put w(Y)=Σᵤ∈U deg_P(u); H therefore has precisely 6+w(Y) hole edges and 6−w(Y) other edges. It is not assumed that w(Y)>0.

The board facts require only the signed 25-site support: at p each of the other six positives has exactly one negative common neighbor with p. Each clean negative adjacent to p has exactly two positive neighbors in total. These statements together give the two entry lists, with no re-labelling of unknown vertices.

**Exact pair comparison.** Fix p and U, not necessarily C. Let h be the Hamming distance of the two words. Write i_P=|P∩P′|, i_H=|H∩H′| and o=|P∩H′|+|P′∩H|. Then

    d = 36 + 2h − 2i_P − 2i_H + 2o,             o ≤ 2h.

The latter holds because each private positive of Y that is negative in Y′ must use a flipped tip in C, and there is only one such positive per tip. The terms come from the adjoining 14-tip signed entries and the two sets of eighteen remote entries; d denotes squared distance.

At h=0 there are no opposite contacts, the difference is signed-unit, and d≤36−2(w(Y)+w(Y′)). Indeed on the twelve possible hole labels alone two H sets overlap at least w(Y)+w(Y′) times. In particular no two sources in the same word lie at squared distance ≥38.

At h≥5 there are at most three common negative vertices: for h=5, one is a common tip and the common exterior zero parents consist of one common ordinary zero and two holes, giving at most two nonmate pair labels. At h=6 both the inner and remote negative intersections vanish. The [common positive/negative inventory](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c) gives m≥13k−k²−36+max(q,r)+5e when k positives and m negatives are common; in particular five common positives require at least four common negatives (seven positives uniquely determine the field). Hence k≤4 at h≥5. It follows d≥36 at h=5, and d≥42 at h=6. For h=6 and k=4 the same common inventory gives m=0≥r, so o=0 and d is **exactly** 42. For h=1, a far pair (d≥40) instead requires o≥1+i_P+i_H, so it shares at most one remote entry of equal sign. These are bounds on genuine fields, not on arbitrary six-bit words alone.

**Whole word, arbitrary population.** For n different fields carrying the same word, let L be the sum of their pair distances and W=Σ_Y w(Y). Write J(t,b)=b·binom(⌊t/b⌋,2)+(t mod b)⌊t/b⌋ for the minimum sum of pair collisions in b bins. Simultaneously counting actual hole-negative, nonhole-negative, and positive slots (disjoint within this word) shows

    L ≤ 36 binom(n,2) − 2[J(6n+W,12)+J(6n−W,15)+6J(n,7)].

For example n=3 gives L≤90, hence some pair has d≤30. If W≥4 the bound drops by at least two. This addresses a larger close-pair demand than the general isolated-root bound but does not limit the total number of roots or establish a global upper on the main clean-square short cover.

Run `python3 verify.py` for the complete 23-input board census and the small integer checks.