# At one or two ordinary 016 axes, bad 337s are mandatory regardless of the 020 count

Zhang, Yongxian. Assume rank 38 and no genuine signed-unit 026. Write D for the number of unoriented ordinary 016 axes, and B for the number of positive-charge 337 fields in the original chart. Then

* If D=1, B≥2104.
* If D=2, B≥1365.

These are lower bounds on B, **not** exclusions of configurations with positive B. There is no upper bound on L20 in the hypotheses or proof. Together with the [D=0 lower bound 2781](https://github.com/mxym/math/commit/0ef5ccc463ea723366357575aa60a773bde9a905), on B=0 necessarily D≥3. In particular it eliminates the entire former D=2 critical strip rather than just its known range of small L20.

### The sharpened row is a published physical invoice, localized to the correct population

Use the “028 paid split shelf” of the [full-palette thirteen-box theorem](../2026-12-24-rank38-thirteen-physical-boxes/README.md). For a fixed actual unoriented original-native norm-28 axis h, write d_h for its number of incident bad split pairs of absolute half-product three (type 16,28,28). Each uses a distinct physical 016 axis, so d_h≤D. Deleting at most one split per bad pair leaves at most seven ordinary 018 decompositions of h. Of all original unordered pairs on h, the d_h bad ones are not of either type T or U. Thus
[
T(h)+U(h) \leq \binom{7+d_h}{2}-d_h
  =21+(d_h+11)d_h/2.
]
If D≤h_max, summing over all H0=C028/2 actual native axes gives T0+U0≤21H0+(h_max+11)z0/2. Here z0=Σ_(j=0..2) jV[(16,28,28),j]≥0 counts actual native-axis/bad-box incidences; T0=V[(20,24,28),1] and U0=V[(22,22,28),1] count genuine boxes. Every target box has one unique 028 axis, including U0 (which has two *022* axes). The original basic cone used h_max=1732. In these two cells h_max is exactly 1 or 2. All six prices positively use this row. The all-palette source allows genuine 016s and raw nonunit 026s.

All other terms are existing T-domain [three-stock 221-chart rows](../2026-12-26-rank38-three-stock-whole-rank/README.md), the [ordinary-016 edge-union bound](https://github.com/mxym/math/commit/4af2a9c3e2551d3e2bae83aa6dcdb8d619b88e53), and the [Hoffman motif/frame variance rows](https://github.com/mxym/math/commit/9a76f375c3b087d88cc81c818a45c936400e9354). None requires B=0. J=C222 counts original-native Hoffman 22-cocliques. For each D the three cases use J=0..2,3..5,≥6; in fact only lower bounds J≥ja, never J≤jb, are priced. The last case therefore covers all J≥6 even without the independent upper bound on J. The only D equality used is its specified exact count; the checker neither imposes a 020 upper bound nor sets B=0.

Run `python3 -IB verify.py` from the repository, or pass the three files ATLAS.zip BASE.py STOCK.py. All 766 terms of six positive/signed rational combinations are checked on all 221 coordinates. The smallest lower bounds for the two D layers are respectively 2588933825121249420792909704402927838077232407512/1230770595682688580332043340037443860063503921 and 4374480586791855706236445446010239407488212164408/3205068388158823730965575942606070770999926109. Integer ceilings, not rounded LP output, give the assertions.
