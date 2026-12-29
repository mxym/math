# At least 746 genuine 226 fields in the 020-side extension (L+228 excluded)

Zhang, Yongxian

In the first rank-38 Conway 99 entrance, assume genuine 018 exists and genuine 026, ordinary 016, genuine 024, genuine 121 and genuine 230 are absent. **Then at least 746 genuine positive-charge fields of type 226 must occur.** No absence of 020, 125, 127, 226, or 228 is used. In particular this excludes the full six-marker support {018,020,125,127,228,337} (L+228), not just a low- or high-018 portion. Positive 226 remains a real possibility; this does not exclude the whole rank or the whole first entrance.

**Why the two extra 028 rows apply even with 226/228 present.** The lack of 121 and genuine 026 eliminates raw 026. By the [physical four-corner census](../2026-12-24-rank38-thirteen-physical-boxes/README.md), every pair of distinct actual 018 splittings at one 028 must be a (22,22,28) box: a (16,28,28) would require 016, and a (20,24,28) would require 024. Its two centered vectors are real-orthogonal. The [unit](https://github.com/mxym/math/commit/aa53cc3db1a22e975a87b84a8bb5f04fd6ade0db) and [full nonunit](https://github.com/mxym/math/commit/d4d808186cbf074d173d11e01aaf30bfe8798658) triple obstructions force each such family to have j≤2. They only require an empty raw 026 shell and absence of genuine 230, not of genuine 123 or 226/228. Therefore at a native 028 there is at most one box and at a nonnative 028 twice the number of boxes is at most the number of splittings. Every box has one 028 center, so the two nonnegative original-coordinate rows used in this proof are
~~~
C028/2 − U0,       a4 − c4 − 2U1.
~~~
Here Ui counts physical (22,22,28) boxes by long-axis sector (0 native, 1 nonnative), c4 counts genuine native norm-28 difference receipts and a4−c4 counts the others. No restriction on native 123s or number of nonunit 028 fields is substituted in their place.

**Two 020 rows.** For any actual 020, the four-corner classification and absence of 016,024,raw026 leave only (20,22,30) and (20,20,32) at that root. That says nothing about the possible positively charged 226 and 228. The [rank-38 finite 020 ledger](../2026-12-29-020-local-polytope/README.md) applies to precisely that two-box domain, independently of any W/L numerical window. Write n for splittings, b for its (20,20,32) pairs. The verifier regenerates every pivot orbit and the two extremal b-values at each n. It checks two linear forms in (n,b,binomial(n,2),1) with coefficients (171,56,−38,0) and (731,84,−130,0), then sums them over the actual roots. The four sums are a8, 2V32, V30+2V32, L20. These are physical counts, not counts of represented finite types.

**Two 018 kernels and exact verification.** We also use the [two signed-residue Gram inequalities](../2026-12-29-018-signed-residue-triples/README.md). Their Gram construction applies to any rank-38 collection of actual 018s; the later numerical parts of that reference are not assumed. The verifier recomputes both kernels on all 16,856 oriented vectors of norm four over the six-dimensional residue space. The remaining inputs are from the [first-entry support census](../2026-12-29-no026-marker-support/README.md) and the original-221 ledger; use the augmented zero equality **only for d,g,k,w**, never for c or v.

The single signed original-221 identity gives the lower bound
~~~
G226 ≥ 62113374693250541219719405 / 83307607856791201965462 > 745.
~~~
Every G226 field is unit by the charge minimum at a double, so integrality gives the result. There are 132 nonzero multipliers, all 221 coordinates agree, and the relaxed D=0..12, J=0..42 domain covers the physical D=0 in these hypotheses. No bound, secant or case split on N018, no 21F/2FN refund, and no single/double-123 exclusion enters the certificate.

Run `python3 -IB verify.py` in a full checkout or pass the five pinned input paths (atlas zip, base, stock, station archive, 337 flags) of the earlier first-entry packages. No optimizer is required.
