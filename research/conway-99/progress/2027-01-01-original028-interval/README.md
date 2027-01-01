# The integral native 028 count excludes the 691 endpoint and five other old endpoints

Zhang, Yongxian

At rank 38 assume the same four absences as in the
[native 137 mass theorem](../2027-01-01-native137-mass/README.md):
no ordinary 016 and no genuine 026,121,230. The 020,024,125,127,226,228,337
stocks are unrestricted. Write N for the unoriented true 018 count,
F for the unoriented Fano count, and U for the number of **unoriented
genuine original 028 axes** (not all fields, residues, or octad splits).
With Δ the actual surplus of **original** 137 fields defined below,
the following two new integer-interval bounds hold simultaneously:

    U ≥ 174014/539 + (339/539)(691−N) + (349/1078)(2−2F) + (7/44)Δ
   −U ≥ −1471401221/4556167 + (1035008/4556167)(691−N)
          + (865773/1301762)(2−2F) + (2643/92983)Δ.

In particular **N≥692 on L+226**. At F=1 and N=691, even after
discarding the nonnegative Δ terms, the interval lies strictly between
322 and 323, containing no integer. No other shell population has to
be rounded or assumed absent. The old mass bound excludes smaller N;
F=0 already forces N≥694. More generally for F=0,1,...,8 the respective
necessary lower bounds are

    694, 692, 690, 688, 685, 682, 680, 679, 676.

This strengthens the old integer endpoint for F=1,2,3,4,7,8, six values
in total. In particular F≤8 now forces N≥676. Neither 692 nor larger
N is asserted impossible on L+226.

At these first possible N values the same prices also give the following
simultaneous restrictions. Each pair is (U, upper bound on Δ); an alternative
on the same row is separated by a semicolon.

    F   N     possible (U, Δmax) at this endpoint
    0  694    (322,2)
    1  692    (323,4)
    2  690    (323,1); (324,1)
    3  688    (324,3)
    4  685    (325,2)
    5  682    (326,0)
    6  680    (327,2)
    7  679    (327,3); (328,7)
    8  676    (328,1)

For each U in the integer interval at Δ=0, take the minimum of the
two residual slacks divided by their positive Δ coefficients and the
corresponding bound from the native mass price (Δ coefficient 679/3100).
Round this minimum down. This lists necessary data only, not feasible graphs.

## Exact sources and lifting the slice prices to the whole face

All original shells count actual fields with zero seven-residue. Let
T,E be the genuine native 123 count and its positive edges; J=C222 is
the native Hoffman count, and K is the genuine native 236 count. The
rank-38 original lattice has no Fano. Hence

    U = C028/2 − 6T + E,
    Δ = C137 − 28U − 129T + 27E − 154J − K ≥ 0.

This is the original 137 census, not the graph-wide Fano-corrected one.
Use the [two equivalent expressions for K](../2027-01-01-native236-odd-stock/README.md)
and the definitions of Ψ, the 042 edge budget and the genuine 236 isolate
budget from that note and the original 137 mass price. E≤T because each
genuine 123 has at most one positive edge. Native J and all nonunit
raw fields are counted as specified; no vanishing of the 222 shelf
or a real-valued feasibility decision is used.

The price files were proposed on the slice N≤691, F≤1, Δ=0, but **the
result above does not need those assumptions**. In the two exact 221-coordinate
identities, retain the displayed multiples of 691−N, 2−2F and Δ on the
right rather than dropping any of them. All remaining non-equality rows
have positive rational multipliers on this whole four-absence face.
This also explains why the inequalities can be used when F>1 or N>691.
Combining each interval with N≥3748034/5425+(6266/5425)(2−2F) and
testing ceiling against floor gives the displayed integer thresholds.

Run `python3 -IB verify.py /path/to/rank38-four-families.zip`.
If the note is checked outside the repository layout, supply its second
argument as the path to `rows.py` from the native236-odd-stock note.
The checker pins both inputs, clears all 221 coordinates rationally for
the 96-term lower and 45-term upper price and verifies the integer rounding.
The archived zip is rebuilt as in the preceding native 137 theorem.
