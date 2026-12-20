# The final mandatory edge excludes a six-prism root at rank 38

Zhang, Yongxian · 20 December 2026

**Theorem (conditional on rank, not on automorphisms).** No triangle of a hypothetical SRG(99,14,1,2) of Seidel rank 38 modulo seven has a 36-site wing comprising six triangular prisms. This excludes a particular kind of triangle root, not all rank-38 graphs.

At least one of the 36 wing centres of any such root must have score sum at most 18; choose its minimum incident one-contact edge, breaking ties only by normalized type. The [low-score coverage proof](2026-12-20-rank38-six-prism-low-star-coverage.md) and [12-type list](2026-12-20-rank38-six-prism-necessary-edge-types.md) cover that choice, without forcing a particular third word in a tie. Ten choices were excluded up through [DHLPR/DJLNR](2026-12-20-rank38-six-prism-low-star-two-more.md). BJLPR (64 ports, 53,631 rank-seven and 419 rank-six stars) contributes another 54,050 exclusions, all by an outstanding old contact pair. Its [ledger](2026-12-20-rank38-six-prism-low-star-BJLPR.json) contains no lower-rank tail.

For the remaining minimum-edge class **CLLNP**, the [complete ledger](2026-12-20-rank38-six-prism-low-star-CLLNP.json) covers the 31 possible third-port representatives, identically and in the same order as the mandatory list. There are 149,576 rank-seven, 919 rank-six and one rank-five completed local stars (ranks after removing the old rank-31 regular block). Each of the first 150,495 fails an outstanding pair-contact demand. The exceptional case is port 25, ordered six-word indices `[0,177,202,623,342,493,704,475,924,847]` and mates `[3,6,9,0,5,4,1,8,7,2]`.

The [direct checker](2026-12-20-rank38-six-prism-low-rank-star-fallback.py) constructs that actual 49-site Gram. It has rank 36 and discriminant 3 modulo 7. The residual two-space is split: the relation image can be zero or lie on one isotropic line. The zero branch retains just seven distinct continuation sixwords (50 are required); for the nonzero branch only one zero-pairing word meets the norm and line-orthogonality conditions. All 400 possible occupied nonzero pairing-profile rays, combined with admissible zero-pairing words, fail either the 50-word count or a specified old-pair demand. No low-rank case remains.

From the progress directory:
```sh
python3 2026-12-20-rank38-six-prism-low-star-driver.py 0 1 BJLPR
python3 2026-12-20-rank38-six-prism-low-star-driver.py 0 1 CLLNP
python3 2026-12-20-rank38-six-prism-low-star-CLLNP-check.py
```
The drivers regenerate the full star enumerations; the last command checks the final ledger against the independent port list and rebuilds the exceptional Gram rather than trusting a summary. The exhaustive conclusion is restricted to the stated six-prism root and global rank 38.

### All twelve keys

The mandatory JSON has no other keys. Here are the exact earlier receipts, with each key linked separately:
[**BKLPP**](2026-12-20-rank38-six-prism-low-star-two-classes.md),
[**DLLNO**](2026-12-20-rank38-six-prism-low-star-two-classes.md),
[**DLLNP**](2026-12-20-rank38-six-prism-low-star-next-two.md),
[**DHJRR**](2026-12-20-rank38-six-prism-low-star-next-two.md),
[**DKLNP**](2026-12-20-rank38-six-prism-low-star-next-two.md),
[**BLLPP**](2026-12-20-rank38-six-prism-low-star-BLLPP.md),
[**CHLPR**](2026-12-20-rank38-six-prism-low-star-CHLPR.md),
[**DHKPR**](2026-12-20-rank38-six-prism-low-star-DHKPR.md),
[**DHLPR**](2026-12-20-rank38-six-prism-low-star-two-more.md),
[**DJLNR**](2026-12-20-rank38-six-prism-low-star-two-more.md),
[**BJLPR**](2026-12-20-rank38-six-prism-low-star-BJLPR.json), and
[**CLLNP**](2026-12-20-rank38-six-prism-low-star-CLLNP.json).
At a valid low-score centre there is a least score and a least normalized key among its tied edges. Pick any physical edge realizing that key; further ties are allowed. Its representative is carried to the first-two-word normal form by symmetries of the old shell. The permitted third words are then taken modulo only the stabilizer of that anchored edge, not chosen by an extra tie rule. All their port representatives and all allowed subsequent ports/mate matchings are included by the published driver.
