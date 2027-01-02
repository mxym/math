# Every oriented Fano supplies seven uniquely recoverable genuine 236s with independent positive shore

Zhang, Yongxian

In an SRG(99,14,1,2), let f=G014 count **oriented** Fano fields and F=f/2 count their axes. Let K be the number of genuine charge-two cost-36 fields and K₀ the number whose positive shore has no edges. Then, with no rank or missing-field hypothesis,

    K₀ ≥ 7f = 14F.

The owner of each of these 236s is read directly from the field. This is a lower bound on a stock of actual integral fields, not an upper bound on how many 236s a Fano can geometrically touch.

**Construction.** Give the Fano field g a sign. Take any one of its seven negative sites h. Let X consist of the three positive sites not adjacent to h and put D=3I−A. Set

    Y = D(1_X−e_h)−2g.

This has charge two: D e_i has charge one and mass −11; g is neutral. The two shores of g are independent and form a symmetric 2-(7,4,2) incidence structure, so every negative Fano site other than h sees exactly two points of X. On the positive shore Y is +1 on X and −1 on its other four sites. On the negative shore Y is −1 at h and zero elsewhere. The 15 Fano-blind points are zero. For a bright vertex v, write p(v),q(v) for its unique neighbors on the positive and negative Fano shore. Then

    Y(v) = [q(v)=h]−[p(v)∈X].

For each positive Fano site p adjacent to h there is one positive bright site: the unique common neighbor of the adjacent pair (h,p), namely its triangle cap. These four caps are distinct. For each p in X, exactly eight bright sites have positive contact p and negative contact other than h: ten see p, and two see the nonadjacent pair p,h. Thus Y is a signed unit vector with seven positives and 29 negatives, of squared norm 36. Its positives are X and the four caps. Each cap's only positive Fano neighbor is its corresponding p outside X; the neighborhood of h is a matching, where each cap is already paired with that p. Thus the seven positives form an independent set.

**Recover the source.** Among the 29 negative sites of Y, h sees four positive sites (the caps). Each of the four positive Fano sites outside X (which are negative in Y) sees only its own cap and no X. A negative bright site sees only one positive Fano vertex, hence at most one X; it sees at most two caps since these are all neighbors of h and distinct vertices have at most two common neighbors. So h is the **unique negative site of Y seeing four positives**. Its nonneighbors on the positive shore of Y are precisely X. Then g=(D(1_X−e_h)−Y)/2 is forced, with its sign. This proves the injection on all seven negative marks for each oriented Fano.

**Exact recognition.** Among genuine 236s Y with independent positive shore, exactly 7f fields have a negative site h with four positive neighbors for which, on writing X for the three remaining positives,

    (I+A)(1_X+e_h) ≡ 1_{supp(Y)}  (mod 2).

Necessity follows from the defining formula. Conversely put z=1_X−e_h. Its four sites are independent, hence zᵀDz=12 and its mass is two. From D²=7D+2J we get ||Dz||²=92. The charge-two station formula Y·De_i=7Y_i+4 gives Y·Dz=36. Thus (Dz−Y)/2 is an integral, neutral field of squared norm (92+36−72)/4=14. By the norm-14 classification it is an actual Fano, takes +1 throughout X and −1 at h, and its three positive sites missing h must be exactly X. Hence it is the source constructed above, and the uniqueness argument also forces uniqueness of the qualifying h.

**Global 137 price.** Use the notation of the [all-236 census](../2027-01-01-all236-fano-census/). Each isolate u on a genuine positive shore gives Y−D e_u with a unique −2 at u and no other multiple; adding the marked station recovers Y. Each genuine 236 already supplied at least one such mark in that census. Each of our 7f fields instead supplies seven. Therefore the previously unassigned count obeys

    Δg = G137 − 14U − 129T + 27E − 274f − 154H − K ≥ 42f = 84F.

This upgrades K to K+42f in the old isolate reserve; adding another 49f instead would double count its first mark. Also the independent-shore census there immediately implies A−2R−48T−259f−K ≥ 6K₀+4K₁ ≥ 42f. The 137 and 236 formulas are different readings and should not be added as disjoint stocks of the same field.

The standard-library check rebuilds the 14-site Fano incidence and all 70 possible bright sites as labeled contacts, including every cap, in each orientation and for every h. It checks the signs, degrees used in the inversion, and the multiplicities and integer constants; the proof of uniqueness is the graph argument above.
