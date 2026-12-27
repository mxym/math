# Every three-center exceptional source has a common root

**Zhang, Yongxian.** In the two no-230 supports of this investigation, neither of the last two nonhub layouts from the [previous exclusion](https://github.com/mxym/math/commit/1fd44de2be7834f0f2d1aa98df13dbd332fbd084) extends to the required graph. This eliminates *all four* nonhub layouts, not the six still possible common-root layouts. In particular all exceptional sources with three outside three-positive centers inject, without a marked root, into actual signed 131 fields by the [whole-image inverse](https://github.com/mxym/math/commit/2ff5e09d3b67c8036af429a586733a77159c0aed). These results do not exclude either whole support.

## The signed reflection

Let W be a genuine charge-one field of squared norm 31. In the absence of true 230, its ten positives induce a matching and the cap of every such edge is negative, as proved in the [hub theorem](https://github.com/mxym/math/commit/57e61d3a62b3417e9cde402571909b0fbdccf493). For a positive edge ij, define R = d_i + d_j − W. It has charge one and squared norm 31 (the edge sum has squared norm 36 and inner product 18 with W). It is **again genuine**: the endpoints remain +1, their common neighbor was −1 and becomes −1, and a different positive site cannot see an endpoint because the positive graph is a matching. At every other vertex the formula then gives a value in {−1,0,1}. This permits iteration along positive edges already present at newly produced fields. No bound depends on finding every possible reflection: any subset of them yields valid necessary conditions.

## Full branching and integer separation

Start from the remaining labeled layouts on T3 #7 (first star mask 13141073) and T3 #11 (final mask 25330017). In each case all remaining two-positive centers are forced through a pair of original positive stations with deficit one. Repeat the neighborhood enumeration and baseline signed-station pricing described in the preceding exclusion. This produces three new named stations. Cases without an original strict separation pass to a second stage (12 and 16 such 31-station diagrams respectively).

At a remaining diagram record the exact values of the 131 field W on every named station. For an exterior vertex with named-neighbor mask m, its initial value is |m ∩ U|−1, where U is the set of the original seven positives and three centers. After any sequence of known-edge reflections its value is still computable from m: each reflection changes the exterior value z to −z−[i∈m]−[j∈m]. Use the resulting fields up to depth three, limiting the deterministic traversal to 24 records and dropping repeats on the named stations. Dropping a field can only weaken a necessary test. For each retained field:

* Check the named signs, the positive matching and all already determined edge caps; record the remaining numbers of positives and negatives.
* Keep exterior masks only when the station equation, remaining sign counts and degree budget permit them. If a new positive sees a named positive, the latter cannot already be matched, and any named common neighbor of the two is required to be negative. An exterior cap of a named positive edge must also be negative.
* In the incidence cone add equalities for the number of exterior positives and negatives of this field. For each named positive, impose the remaining allowance of at most one positive neighbor. The total number of positive edges from named to exterior sites is at most the number of remaining positive sites, since they too induce a matching.

If a further subdivision is needed, choose a pair of named stations with at least one missing common neighbor. Branch over **all** still possible exterior masks meeting that pair. The branches may overlap when the pair has two missing neighbors; exhaustion, not disjointness, is used. It is legitimate when extending a branch to keep only masks whose restriction satisfied its parent diagram. The underlying 25 sites, all original shell constraints and the earlier signed-star tests are retained at every step.

At each numeric leaf the checker reconstructs every allowed mask, evaluates the stored integer multipliers on all columns, checks that every upper-bound multiplier is nonnegative, and checks the right-hand side has strictly negative price. Local leaves check an explicit station, shore, or cap contradiction. No solver decision or floating-point computation enters the replay.

| Nonhub template | Strict integer leaves | Of these using the reflection cone | Mask columns checked |
| --- | ---: | ---: | ---: |
| T3 #7, last layout | 144 | 22 | 261,653 |
| T3 #11, last layout | 188 | 16 | 324,726 |

The most negative checked right-hand sides are −710 and −706; *every* price is strictly negative. With the earlier two nonhub exclusions this leaves only common-root triples: one on T3 #5, two on #8 and three on #10. These six are necessary local forms, not asserted examples.

Replay with Python's standard library: place the checker and its compressed price file in the same directory, then run `python -I -B verify_nonhub_last.py`.