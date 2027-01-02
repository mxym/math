# Keep the 123 population and its unmatched edges in the native 042 price

**Zhang, Yongxian.** At station rank 38 assume ordinary 016 and genuine 026, 121 and 230 are absent. Let N,F be the unoriented graph-wide genuine 018 and Fano counts, T the number of genuine native 123 fields, E their total number of positive edges, and H the native Hoffman 22 count. Without assuming either T or H zero,
~~~
N ≥ 130482065/175083 − (109459/58361)(F−1)
    + (5036069/525249)T + (8261449/2100996)(T−E) + (7546/3433)H.
~~~
The coefficient of H is 924·49/20598, from the two disjoint families of native Hoffman-derived 042 fields with no positive double. No absence of 024 or 228 is used. This strengthens the [one-sided 042 bound](../2027-01-02-native042-one-sided/) by retaining actual physical populations. H may also be bounded using the separate [all-mate price](../2027-01-02-original137-all-mate-general/); the two signed prices are not added.

If T=1 then E=0: a native genuine 123 with a positive edge reflects across its endpoints into a distinct native genuine 123 with that edge. If T≥2 use 0≤E≤T, since each such field has at most one positive edge. In order F=0,…,8 the two lower bases are
~~~
T≥1     761,759,757,756,754,752,750,748,746
T≥2     767,765,763,761,759,757,756,754,752.
~~~
In particular on L+226, N≤758 forces T=H=0 (F≤1, and H>0 already forces at least 787). This does not give N≥759 when T=0.

The replay removes the F fixing row as well as the objective-search row T−1 and the nonnegative row T−E, retaining their signed coefficients as affine input. It replaces the one-sided 042 row by its already proved disjoint optional reserve 924H+34T+2E/3. This gives a sum of 77 actual original nonnegative or equality rows for N minus the displayed expression. Both the coordinate identity and all integer ceilings are checked by the standard library alone. Run `python3 -IB verify.py /path/to/rank38-four-families.zip`; the next two optional arguments specify the published one-sided-042 and signed-137 directories in lieu of the sibling defaults.

