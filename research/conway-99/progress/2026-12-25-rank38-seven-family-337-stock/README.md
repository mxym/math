# Rank 38's residual seven-family palette: a 2,751-wide 337 interval and no native Hoffman field

Zhang, Yongxian

Consider precisely the last of the 120 rank-38 **exactly seven** supports on the entry branch with neither genuine 018 nor genuine 026. Its palette is 016,020,121,125,127,226,337: the additional absent genuine types are 024,228,230. Here is a necessary condition on the whole of this palette, without a Fano, symmetry, local-layout, or small-angle hypothesis:

| Actual stock | Necessary number |
|---|---:|
| positive-charge 337 fields, B | **96,152 to 98,903** |
| original/native Hoffman fields, J=C222 | **0** |
| unoriented genuine 020 axes, H=G020/2 | 6,167 to 6,359 |
| unoriented genuine native 028 axes, U | at most 474 |
| positive-charge 121 fields, g | at most 717 (at most 716 by the published pairing of genuine 121s) |

The 337 bounds differ by 2,751, not zero. Each 337 field has its two positive sites on a nonedge. There are 4,158 such nonedges, so some **one and the same positive pair** occurs in at least 24 genuine 337 fields. This is not an exclusion of this palette, and the figures do not apply to the full fourth branch, which also allows eight or more selected types. J=0 concerns only **native** Hoffman fields, not all ordinary Hoffman fields G222.

## Rebuilding the restricted physical cone

Use the [513-profile, no genuine 018 or 026 colored-neighborhood construction](../2026-12-21-rank38-six-type-convex/README.md). The scalar chart and W-versus-C conventions are unchanged. Add the three extra absences just to the genuine field profile filter. In particular leave raw 026 nonunit fields in the construction; T=G026/2−4g is the count set to zero. By the same unary station replacements and neighbor-arc propagation the 513 full-branch profiles reduce to 466 admissible whole-field histograms across the station shells. There are 311 shell/site-color/sector blocks and 35,174 indexed center signatures, counting the sector copies as in the checker. These are graph-forced necessary domains, not claims of realizability.

At a physical colored vertex collect the vector u of neighbor counts in the value bins, followed by the corresponding counts at the other nonadjacent sites. Its elementary moment features are the constant 1, u[k], and u[j](u[k]−1[j=k]), counting ordered distinct site choices. Their sums over center occurrences are exact linear forms in the pair/triple station atoms: use the same 14/84 and common-neighbor/other-site multiplicities of the input geometry. Dependent features may be dropped via exact rational row reduction. For an isotropic shell take the actual C sector and its physical complement W−C separately, never two independent copies of the full W stock. If integer coefficients q yield a quadratic nonnegative on *every* signature of a block, its population sum is nonnegative, independent of how signatures are mixed within the putative graph. Saturated equalities reconstructed in the restricted fan are valid for the same reason. An optimizer can suggest q; the verifier needs neither its solutions nor any floating arithmetic.

The seven proofs together use 28 new such integer quadratics. For every one, the verifier reconstructs its order of features, checks every integer signature and translates the pattern counts back to the original station atom indices; no precomputed moment vectors are trusted. It also reconstructs the older geometric rows and rechecks all source cone occurrences on their original broader domain, and uses the correct restricted fan for each tagged new equality. The final rational combinations are in the **original 221 coordinates**, not projected numerical coordinates. Positive multipliers are required on all inequalities, while equalities are unrestricted. The trace lists the exact fraction for each objective before rounding to the next integer. In particular −J>−1 together with J≥0 determines J exactly.

The only counted inputs outside the base chart used by the seven duals are the [whole-graph native 042/028 price](https://github.com/mxym/math/commit/75ed8b68f709dc646eb08c70d1d2dd6f2522b74c), the [known last-seven 468 genuine 121 bound and buddy involution](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md), and the cited exact physical geometry. The optional 716 sharpening counts the two distinct reflections on each occupied positive edge, not the two signs of a charge-one field. The aggregate weighted atlas already includes the usual local orbit nonnegativity and shadow constraints. No bounds for missing raw 026, no selected-rank42 conditions and no assumed global absence of ordinary Hoffman fields are used.

## Replay

Use the hash-pinned original atlas directory and base.py from the [preceding independent-triple package](https://github.com/mxym/math/commit/75ed8b68f709dc646eb08c70d1d2dd6f2522b74c). Pass the public scalar archive [replay.tar.gz](../2026-12-21-rank38-six-type-convex/replay.tar.gz) unchanged (SHA-256 `2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be`). Python 3 and python-flint are needed for exact geometry; an optional fourth argument supplies an offline python-flint import directory. No solver or network is needed at replay time.

```
python -I verify.py ATLAS_DIR BASE_PY SCALAR_REPLAY_TAR_GZ
```
