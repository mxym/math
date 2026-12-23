# Reading native neutral 056 and 070 without any marked-shell absence

Zhang, Yongxian

For a graph of Seidel rank 38 over F7, G_at counts the entire physical integer shell of charge a and squared norm t (both signs for a=0; fixed charge otherwise). C_at counts the native-zero subpopulation at that same charge and norm. C056 and C070 are neutral raw shells, not numbers of 337 decompositions or unit directions.

## Source and scope

Use the construction and two-cusp basis in `research/conway-99/progress/2026-12-21-rank52-a8-whole-charge-fricke/README.md` and its `verify.py`, for example at commit `1644c669e0ee2bd95a681f954d90fd3dfcee4805` (original verifier blob `7b89e148c0b9ea780a0f0c10591d0f6b750f7a20`). Its two *displayed resulting equations* suppress several shells on the six-family face. Its construction does not: K0=E∩Z^99 and K′=K0+3Zv use only the graph and the station v=d_p+1/9. The local projection formula 7P_E=(27I−9A+J)/9 gives the 7-primary elementary exponent and determinant valuation rank_F7(Seidel)=38 by saturation; the charge glue of order nine removes the remaining 3-primary part. Hence gluing K0 to A8 with (v,ω4) yields an even level-seven rank-52 lattice of determinant 7^38 before any presence/absence hypotheses. Its original charge-a coset uses the A8 class 4a mod 9. The unscaled dual 7L* uses class 7a mod 9 and in the physical coordinates has exactly the **native-zero** charge-a shell (not all residues). Charge-zero and charge-3 are not combined. This is the C notation of the rank-38 station atlas.

At dual n=2,3,4 only native neutral 028,042,056 enter as leading terms. Dual n=5 adds native neutral 070 and charge-4 cost46: the A8 minima for nonzero dual charges a=1,2,3,4 put their leading unscaled total costs at t+75, t+104, t+87, t+24, respectively. Thus no other nonneutral shell enters by n=5. The known native C014=0 at rank 38 is used. No restriction is placed on G014; neither true nor raw G018/G024/G026/G121 is set to zero. The script retains even G224 formally, although the graph-wide raw 224 impossibility allows setting it to zero.

Let the scalar or quadratic cusp relation be R(i,h) at weight 26+2h. The bundled stdlib verifier keeps the source's exact series/Python Fraction construction, removes only its six-face gate, and makes the following coefficient comparisons. Suppress G000=1 in constants.

    49 C056 = 1622584470
        +352504 G014 +71028 G016 +11592 G018 +1376 G020 +80 G022 +G024
        +3528 G121 +252 G123 +53496 G222 +7488 G224
        +648 G226 +18 G228 +168 G333 −42140 C028 −1960 C042.

    C070 + 18 C446 = 4436008920
        +139965 G014 +18256 G016 +1710 G018 +84 G020 +G022
        +252 G121 +10332 G222 +720 G224 +18 G226
        −9768 C028 −702 C042 −36 C056.

To separate the genuine C070 from the A8 contribution, 11 R(13,1) − 980 R(11,0) cancels *both* C070 and C056, leaving

    71344 C446 = 2907530496
        +7327528 G014 +2292576 G016 +634140 G018 +144352 G020
        +26104 G022 +2496 G024 +52 G026
        +341536 G121 +58240 G123 +5824 G125
        +2290808 G222 +570752 G224 +115440 G226
        +15808 G228 +728 G230 +48048 G333 +4368 G335 +2288 G444
        −2425696 C028 −53508 C042.

The three rows together solve for C056, C446 and C070. These are derived rows, not necessarily independent station-atlas inequalities. Every coefficient is checked by the accompanying script. The program also prints the unrestricted lower scalar rows R(13,0) and R(14,0) for C042 and C028, and verifies all relevant Fricke transformations on a separate genuine rank-52 control lattice through degree 18, including the degree-two harmonic with both cusps checked by direct lattice enumeration.

A diagnostic, not an exact optimization certificate: on the unrestricted 138-coordinate continuous control at B=100000, the minimum-S point gave approximately C028=984.7, C042=86595.2, G024=0, C056=29,497,888 and C070=3,305,679,991. Independent extrema of C056 were roughly 25.54M..33.19M; for C070 roughly 3.192B..3.316B. The lower two scalar identities check at absolute residual below 3e−7 on that point; this numerical check is not the proof of the equations. In particular counting the whole 056/070 shells cannot by itself pay the actual native pair demand: imposing that a vector truly decomposes into two 337 fields is essential.

The full standard-library checker, including the independent lattice enumeration control through degree eight, was rerun in a separate process and completed with all assertions passing.

