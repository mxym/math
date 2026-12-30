# A third unrestricted 337 requirement from the native 22-set count

Zhang, Yongxian

**Theorem.** In any hypothetical Conway graph at station rank 38, suppose genuine **024, 127, 226, 228 and 230** are absent. At least **267 genuine 337s** occur. More precisely, if J counts native Hoffman 22-sets, the lower bounds are

|J|Genuine 337s|
|---|---:|
|0–15|1,358|
|16–21|4,714|
|22 or more|267|

The permitted markers 020, 121 and 125 are not required to occur by the price computation. Ordinary 016 is also left unrestricted in the price source, though the known [016-to-127 injection](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127) already makes it absent here. No hypothesis on 018, 026 or 337 is used. Thus this gives a quantitative conclusion on other entrances as well as the mixed one; absence of 337 is not a price input. In particular the nominal no-337 supports that combine 016 with a missing 127, such as {018,026,125,016,020}, are **not new support eliminations** of this result.

**Proof.** The missing genuine 024 forbids Fano absolute products one and two; the missing genuine 230 forbids four. Distinct Fano axes cannot be orthogonal, so F≤1, as established in the [rank-38 all-support source](../2026-12-29-rank38-all-support-clauses/README.md) and its [angle references](../2026-12-29-second-main-unique-four-family/README.md). Both 020 and 121 are allowed, and the conclusion does not assume either absent.

For J≤15 use the original full 44-dimensional real 018 frame. For 16≤J≤21, the [sixteen-native theorem](https://github.com/mxym/math/commit/e5a80ec267c595d87740d44156bc09d0ebc2e1d5) gives at least 14 native dimensions. The missing 226 forces every genuine 018 perpendicular to that span: native pairing is 0 or ±7, and an absolute-seven pairing produces a genuine 226 by a signed shift. Thus we can use dimension 30. For J≥22, if an empty native octad occurs, [the empty-octad frame theorem](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd) applies since 127 and 226 are absent: it provides at least 18 real dimensions perpendicular to the 018 family, not necessarily all native. If no empty octad occurs, the same theorem gives at least 18 native dimensions from 22 native sets. Use residual dimension 26 in either case. These dimension claims hold also when there are no 018 axes.

In the three respective dimensions the included rational identities lower-bound G337, with the indicated J interval as the only extra numerical restriction. They start from the unrestricted original 221-coordinate source. There is no 337-zero projection, no positive 018 or 026, and no 016-zero shortening or absence equality. In particular the genuine 127 population is set to zero, not all raw 127 fields. The verifier checks each allowed row, sign, integer ceiling and every coordinate.

Run `python3 -IBu verify.py` in a full checkout, or supply the six original source paths as for [the preceding two-band price](https://github.com/mxym/math/commit/432c35d8335d4c58d676205962df57c3a2afa1fc). Three exact prices use 176, 165 and 170 terms, respectively (511 total).


### Mixed entrance: traceable five-marker census (not a realizability test)

Always fix 018 and 026. Additional letters are a=125, c=226, d=ordinary 016, g=121, k=024, l=020, u=127, v=228, w=230. Write B for 337. Enumerating all 512 masks per B toggle starts with the [two disjoint group clauses](https://github.com/mxym/math/commit/2d762946f95deebdd7352c646662e6b1b7d73f65) ak and gluw and the [no-B clause](https://github.com/mxym/math/commit/5260511de94890ec1e345b0533002a66f8b73967) klw. For five families these leave 33 triples without B and 8 pairs with B. Applying the following cited exclusions in the listed order counts each removed support only once:

|337|Removed cases from that baseline|Reason|
|---|---|---|
|absent|adl, adw, dgk, dkl, dkw|[All ranks, both 026 options: every oriented ordinary 016 gives a distinct genuine 127](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127). This is an older implication, not a result of the new prices; dgk also violates the second disjunction below.|
|absent|kuv|[Mixed native frame](https://github.com/mxym/math/commit/c465aea6bce693a4229d4d49a1dd43cb4682ba40).|
|absent|agl, gku, gkv|[Three explicit five-support exclusions](https://github.com/mxym/math/commit/18325fe0fb57390bdbddf0a81864853e5a0d4913).|
|absent|dku|[When 020/125/226/230 are absent 337 must occur](https://github.com/mxym/math/commit/432c35d8335d4c58d676205962df57c3a2afa1fc).|
|present|ag, au|[020/024/230 cannot all be absent](https://github.com/mxym/math/commit/0f51995f247d2de8cd52ac4ddd31f0d05945888b).|
|present|gk|[020/125/127/226/230 cannot all be absent](https://github.com/mxym/math/commit/d309ab58b4c3ad9879979a19516f58100c93a060).|

Thus **at most 28** formal possibilities remain after the cited tests:
- Without 337 (23): acl, acw, agk, agw, akl, aku, akw, alu, alv, alw, auw, avw, cgk, ckl, cku, ckw, gkl, gkw, klu, klv, klw, kuw, kvw.
- With 337 (5): al, aw, kl, ku, kw.

All letters in a listed case are present, and omitted tracked families are absent. The listed sets survive these particular Boolean tests; no graph or feasible integer inventory is asserted. Run `python3 -IB census.py` for the complete independent mask loop, explicit distinct rejections and both checked surviving lists.

