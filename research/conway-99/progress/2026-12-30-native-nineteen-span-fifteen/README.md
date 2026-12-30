# Nineteen original-native Hoffman sets force fifteen real dimensions

Zhang, Yongxian

**Theorem.** In any rank-38 Conway graph, at least 19 distinct original-native Hoffman 22-cocliques imply that the centered real span of the entire native family has dimension at least 15, regardless of palette. This does not assert the rank of every 19-subset or exclude kw.

**Choose and shorten.** The [sixteen-set theorem](https://github.com/mxym/math/commit/e5a80ec267c595d87740d44156bc09d0ebc2e1d5) gives dimension at least 14. Suppose it is exactly 14. Select fourteen independent centered sets and five further actual sets. The primitive lattice of their integer row relations has rank five and gives five independent binary relations: multiply each centered indicator by 9, obtaining 9C−2, congruent to C modulo 2. Deleting a coordinate with nonzero binary column preserves real rank, since some real relation uses it with odd coefficient m. Every word zero there lifts on the shortened set: for an integer lift v with even coefficient there, subtract v_selected times the relation with coefficient m from m v. This kills the coordinate and preserves reduction. Thus every nonzero-column shortening to 18, and every further nonzero-column shortening to 17, must occur on an actual spanning family.

**Code enumeration.** For three generators enumerate weak compositions of 17 into eight column multiplicities, modulo all 168 changes of basis. Use the [short 6/7 theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6), [no 9-word](https://github.com/mxym/math/commit/79e9ef4a600b821f1a6e1c365cac7685c5776ef2), and empty column-size planes (1,5,5), (1,5,7), (3,3,5) from the [6/8 single overlap](https://github.com/mxym/math/commit/f6e28f93e714d2c7fee428f9d1719c607ede3cfa) and [two-word catalog](https://github.com/mxym/math/commit/f37ea2c7d2990b5cb90201640187797fc3862f9e). Of 66 profiles, 59 avoid [weight 11](https://github.com/mxym/math/commit/96bdcaeb649fa5e89bbdea8bfa546f1b599e940c).

Reverse each shortening by splitting each multiplicity p into (p−a,a) in every possible way and adding one last basis column. A shear by a linear functional on the old columns merely swaps the indicated pairs. Retain a least splitting in each shear orbit; require *every* nonzero column shortening (quotient by its line, then delete one zero) to belong to the previous list. In dimension four, use all 20,160 basis changes. In dimension five choose a column of least shortening type, all identifications of its quotient with that representative, and all lifts of its quotient basis. Only these basis changes and reordering repeated column classes are used for the code enumeration. This gives 185 then 539 profiles; [distinct six-words are disjoint](https://github.com/mxym/math/commit/9eab715164f7baff1a729f716df867e69bc89f77), leaving 303.

**Cover.** An impossible shortening suffices. Digits encode multiplicities at dimension three; at four and five, a=0,b=1, etc. The seven shortening types below cover 302 profiles, counted only at the first contradiction.

|Length|Multiplicity profile|Newly covered|Necessary singleton diagrams|
|--:|---|--:|--:|
|17|21222233|258|0|
|17|21113333|21|0|
|18|bbbbbbbbbbbbbbbd|9|0|
|18|dbbbbbbbbbbbbbbb|6|0|
|17|11232323|5|1, with 16 active labels|
|17|11142332|2|0|
|18|aaaaaaaccccccccc|1|2|

The front uses the [published synchronized chart method and table](https://github.com/mxym/math/commit/285eb8494099a003011117e9174dd3420de229c3), with a wider bitset and rank 14. Six-, eight- and ten-word shapes and physical two-word diagrams must agree on every shared pair. Use only permutations preserving column classes during joining, parity against each relation, and exact PSD/null-vector conditions for H=18I+4J−9A, where A is the singleton-intersection graph. If z columns are zero, their incident pairs are not part of the necessary active chart. The formal zero completion satisfies their own homogeneous parity equations and tests against balanced short signed relations; there is no claim that these are actual edges to the missing labels. The active rank must be 14−z through 14. Any budget abort is an error. The table retains both [prior disjoint-six possibilities](https://github.com/mxym/math/commit/91cfd4986fee07a94ac41fc8e6ce144a01de8474), a safe relaxation.

**Last profile.** The remaining profile aaaaabbbabbbabbbbaaaabbbabbbabbb has an 18-label shortening aaacbbbbbbbbcccc with precisely seven complete diagrams, all rank 14. On an independent principal basis I test every x in {−5,4}^14. The nineteenth set lies in the same space: xᵀH_I⁻¹x=22 and all coordinates of H[:,I]H_I⁻¹x are −5 or 4. Equality with a named set would instead give 22. The seven exact counts are 0,2,0,2,0,6,2.

**Physical check.** Rebuild station signatures as in the [physical core screen](https://github.com/mxym/math/commit/7cd5935399c43d9b05a7d1267e6ed572a522f4d0): projection of the station row 9b−2 has energy at most 28, and the residual Gram bounds its multiplicity. The full-span triangle-center test applies only at rank 14, the assumed entire native span. Integral-closure and triple intersection tests are necessary even for a partial active diagram; unfinished propagation always retains its domain. Four of the twelve extensions fail propagation. Each of the other eight and each of the three earlier diagrams is excluded by an integer price on all station columns, using totals 99, 22 per set and 1/8 per pair, true triple bounds, and mark caps. The final coefficient at every column is nonnegative and the right side strictly negative. This exhausts the counterassumption.

**Replay:** `python3 -IBu verify.py` in this directory. Python standard library and a C++17 compiler supporting 128-bit arithmetic and UBSan. Signed-overflow and shift traps are enabled. Rational basis inversion, all final price checks and coverage are independently recomputed. No numerical solver or previous run output is required.
