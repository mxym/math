# Three more mixed five-family supports are impossible

Zhang, Yongxian

In rank 38, fix genuine 018 and 026. None of the following is the entire set of remaining genuine marker families:

|Other three allowed and present|Native Hoffman sets J (at least)|Effective lost 018 dimensions (at least)|Two original-price lengths|
|---|---:|---:|---:|
|125,121,020 (agl)|29|18|165 + 167|
|121,024,228 (gkv)|24|18|187 + 165|
|121,024,127 (gku)|20|15|146 + 167|

In particular each is a **whole five-family exclusion**. These are distinct from the [024,127,228 support](https://github.com/mxym/math/commit/c465aea6bce693a4229d4d49a1dd43cb4682ba40). No conclusion here excludes larger supports with extra marker families.

Each first identity uses all genuine 018 lines in up to the full ambient real dimension 44. It certifies the stated integer lower bound on J with the prescribed family absences. A positive marker contributes only where that marker really occurs (121 in agl/gku and 228 in gkv). The no-337 table is used only because none of the three complete supports includes 337. All absence rows are reconstructed for the indicated face individually. No 121, 125, 127 or 228 is erroneously removed from a support that contains it. The native 028 empty owners from intersections of eight are valid on all three: 226 is absent; a pair of distinct native 22-sets meeting in eight gives a distinct actual 028 with no 018 splittings. The native-unit decomposition cap of three and native/nonnative caps six/three apply in the absence of 016 and at least one of 020/024. See [the ku proof](../2026-12-30-mixed-hoffman-kernel-ku/README.md) and [the cross-palette native 028 refund, including the 121 case](../2026-12-30-mixed-hoffman-kernel-al-gk/README.md).

On agl and gkv both 127 and 226 are absent. If the native 22-set family contains an empty binary octad, the [all-palette real-frame theorem](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd) gives at least 18 dimensions perpendicular to the genuine 018s. Otherwise 22 actual native sets span at least 18 dimensions by the same paper's nonempty-octad alternative, and every genuine 018 is perpendicular to these native indicators. Both J bounds exceed 22. Thus the 018 frame is supported in dimension at most 26; its orthogonal complement need not be the native span. On gkv, J>22 also forces at most one Fano by the [two-Fano all-palette bound](https://github.com/mxym/math/commit/8be40e767dc79ce0cee1bde060c5d12846276032).

On gku we do **not** use the empty-octad argument, since true 127 is allowed. Here at least 20 native sets exist, and [18 already force real span at least 15](https://github.com/mxym/math/commit/4ac82c54e9e8db3ca4e82f2ed6b2f9878a8f6d2f). The missing genuine 226 still makes all genuine 018s perpendicular to that span. Moreover [three distinct Fanos require J≤18](https://github.com/mxym/math/commit/52b57535c0f57c65657dede07cbcde856fa1ab6a), so only F≤2, not F≤1, is used. The residual real dimension is at most 29.

Use the indicated 26- or 29-dimensional harmonics only after proving the corresponding native bound. The second certificate in each row expresses the negative of a nonnegative original atom or complement row as a strictly positive constant plus a combination of valid original rows. All three constants are strictly positive. The verifier rebuilds all signed residue-kernel squares, Gegenbauer rows and coincident-residue corrections by exact arithmetic. No numerical solver is part of the proof.

Run `python3 -IBu verify.py` in the full checkout, or supply the same six original source paths as in the [previous mixed five-family verifier](https://github.com/mxym/math/commit/c465aea6bce693a4229d4d49a1dd43cb4682ba40). Expected total 997 nonzero rational multipliers; all 221 coordinates, signs, conditions and dimensions checked for each of the six identities.

