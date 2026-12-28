# Singly crossing and anticomplete triangle pairs: one joint two-edge-125 price

Zhang, Yongxian

Use the [physical triangle-pair and twelve-station bound](https://github.com/mxym/math/commit/e6db858fc511318e559128ffb130553d22176e0b). Define, on each eligible four-set X of two positive matching edges, w_X to count the row- or column-matched edges in its physical 2×2 block, as below. Write Rep_j=Σ_(X:w_X=j) max(0,t_X−1) for the number of repeated fields at those exact slots. At every rank,
~~~
 A₂ ≤ floor(173448/5 + (174/35)Π + (9/14)H₂ + Rep₀ + (5/14)Rep₁).
~~~
Here A₂ counts genuine 125 fields with two positive edges, H₂ sums their actual negative edges with positive triangle caps (one per distinct edge per field), and Π counts induced triangular prisms once each. In particular slots with w≥2 require **no** repeat bank. This does not suppose a small prism or duplicate population. This is a whole-graph necessary condition and is not by itself a contradiction.

**A second eligible pair class.** Two disjoint triangles T,U crossing just once have one eligible matching X: omit the two ends of the unique crossing. Its remaining two anchors in T and two in U have all cross pairs nonadjacent. The four pairs of active row and column anchors have two distinct exterior commoners each; in particular neither omitted crossing endpoint can be one of them (it sees no active endpoint of the other triangle). The eight tips are distinct by the unique-shore-parent property. The four selected anchors and eight tips again have just the eighteen fixed edges plus the edges inside the eight. The exact mass proof at the link above applies verbatim irrespective of the crossing of the two omitted endpoints. Thus w_X≤5 here too. All w_X actual edges have a positive cap and two negative ends in **every** genuine 125 at X. This also holds for each of the nine choices at an anticomplete pair.

**Exact accounting of singly crossed slots.** Fix U and a point r outside U blind to it. At r there are two visible tips of each of the three U-colors, plus eight blind tips. In its seven mate pairs let v_b count double-visible pairs using the two colors other than b; their colors must differ. Thus s=Σv and the three-vector v is one of the eleven vectors in the preceding proof. The number of color-b tips paired to a blind tip is
~~~
 t_b=2−(s−v_b).
~~~
Each such pair gives a triangle through r crossing U exactly once. At its eligible X the root r is active and exactly v_b row-edges are in that physical 2×2 block. Conversely every active root of a singly crossed triangle pair is counted exactly once in this procedure, taking the opposite triangle as U. Each row or column edge in a block has only one such active cap. Put g(v)=Σ_b t_b v_b. Consequently the sum of w_X over all singly crossed pairs is **exactly** Σ_(U,r) g(v). This ranges over unordered triangle pairs via all four root incidences; it neither doubles edges nor identifies the same edge in different slots.

The anticomplete triangles through this r and opposite U are precisely the 1+s blind mate pairs. Thus distributing g(v)/(1+s) over these occurrences counts the preceding total exactly. The parallel distribution of s/(1+s) sums to 2Q₂, with Q₂=4158−3Π: ordered choice of opposite triangle in an unordered two-crossing pair. This is the same normalization as in the preceding proof, applied to *two different* statistics.

**Joint score.** Write λ=9/14 and d(w)=min(1,λw). For every singly crossed slot, d(w)≥w/5 by 0≤w≤5. On each anticomplete pair let w_ab be the nine actual row/column scores. The following finite inequality holds for the six local vectors v (three rows and three columns, s=Σv):
~~~
 Σ_(a,b) d(w_ab) + (1/5) Σ_v g(v)/(1+s)
        ≥ (64/35) Σ_v s/(1+s).
~~~
To reproduce, enumerate all eleven row types independently six times, fill the nine block scores, and reject only those arrays whose score exceeds the physical 5 in a block. All quantities are evaluated by integers in the provided standard-library code. For clarity its inequality is 30 L + 7 G ≥ 64 P, where L=Σ min(14,9w_ab), G=Σ 12g(v)/(1+s), P=Σ 12s/(1+s). The two nonzero equality score profiles appear in the output. All retained formal labels are necessary candidates, not realizations.

Adding this over anticomplete pairs and using the singly crossed price gives Σ_X d(w_X) ≥ (128/35) Q₂ across all 9Q₀+Q₁ eligible slots. For a slot with t=t_X>0, its fields pay at least tw_X units of H₂. Algebraically
~~~
 t ≤ (1−d(w)) + λ t w + (t−1)(1−d(w)).
~~~
For an unoccupied slot its contribution is at most 1−d(w). Summing, the last term for repeats is exactly Rep₀+(5/14)Rep₁. Finally 9Q₀+Q₁−(128/35)Q₂=173448/5+(174/35)Π. Running `python3 -IB verify.py` checks the integer prices, contact multiplicities and global arithmetic.
