# Complete attachments to the eight partial native-Hoffman cores

Zhang, Yongxian

At station 7-rank 38, suppose there are at least fifteen original-native Hoffman 22-sets but their entire centered real span has dimension at most twelve. The [previous core census](https://github.com/mxym/math/commit/1226ebd533369f3316113b88625d28a92ee9cf35) and [J14 theorem](https://github.com/mxym/math/commit/15281181607e668a6744daea8d9070bd4a337573) allow us to select fifteen sets spanning dimension exactly twelve. All 1,887 full cores have been excluded. This package completes the attachments to each of the seven 14-label cores and the single 12-label core. After the tests here there are just **nine and eight labeled-by-branch canonical 15-set diagrams**, respectively. They are necessary candidates, not graphs; this package alone does not rule out dimension twelve.

**All possible attachments.** In the normalization of the core census, the centered native indicator Gram matrix H has diagonal 22 and off-diagonal −5 for a singleton intersection, 4 for an intersection of size eight. Choose a principal basis I for its column span, and Q=H[I,I]⁻¹. The new set must have each basis pairing in {−5,4}. For each of the 2^r possibilities y, the only possible full pairing row is H[:,I]Qy. All entries must be −5 or 4, and yᵀQy≤22. Rank increases by exactly one for strict inequality and otherwise stays the same. Even with every remaining unassigned label the final rank must be able to reach twelve. We test only necessary conditions and do not assume a new set with such a row exists. In the 14-label case this gives 0,440,556,0,6,494,533 possibilities in the seven cores, **2,029** in all.

In the lone 12-label case there are 152 possible new angle rows. Before using one we refine the station possibilities by the [rooted physical station constraints](https://github.com/mxym/math/commit/105f4646e4b2f9e15f5e52b761db3660bc453499): if station x has one specified 12-bit membership mark, classify the other 98 stations by their membership and by adjacency to x; the respective station Gram entries are 1 or −8. Sets containing x have no neighbors of x; each of the other named sets has four. The total neighborhood of x has size fourteen. Ordinary pair/triple incidences, the Schur bounds of the whole Gram and the per-class upper bounds apply. A strictly negative integer combined right side with nonnegative coefficients on every genuine column excludes that mark. Removing 100 marks in the verified order leaves 52. For a thirteenth set, both possible memberships are allowed at each of the 52 marks before applying the actual Gram, subset marginals and class sizes. Exact prices rule out 142 angle rows, leaving ten.

The three still-needed sets may use repeated angle rows; we take every unordered triple **with replacement** of the ten and all eight choices of their three mutual intersection types. The order of the three *new* labels is arbitrary, not a symmetry assumption on any graph; retaining all eight types even for repeated rows is safe. This gives 1,760 diagrams. Both branches then use the published exact PSD/rank-12 and unrestricted label-reordering routine from the [J15 binary front](https://github.com/mxym/math/commit/21b3218a5b219478dc3a7fa8c3bd5f31b922a738). Relabeling the 15 named sets is allowed because the physical test no longer depends on the subcode or the order of attachment.

**Two complete traces.**

- 12-core: 1,760→1,425 positive rank-12 diagrams→90 up to relabeling→78 after the verified station screen. Exactly 70 have certified contradictory aggregate prices (4,341 terms, minimum gap 2,343). Eight remain. The earlier 100 rooted and 142 single-attachment contradictions use another 2,596 terms in total.
- 14-cores: 2,029→2,029→401→333. Exactly 324 have certified contradictory aggregate prices (6,540 terms, minimum gap 931). Nine remain.

**Cold replay (Python standard library plus C++17).** Let FRONT, PHYS and NINE be the three published source folders linked above (J15 binary front, J15 physical cores, nine-word rooted prices); let W be a writable work folder. Run the front's `python3 -IBu verify.py W` and then the physical core's `python3 -IBu verify.py FRONT W` to regenerate its three certified survivor lists. With those unchanged outputs, run:

```
python3 -IBu verify.py FRONT PHYS NINE W
```

The replay writes all remaining diagrams and their individual physical mark bounds to `deep-left-{12,14}.json`. Numerical optimization is not used by the verifier.
