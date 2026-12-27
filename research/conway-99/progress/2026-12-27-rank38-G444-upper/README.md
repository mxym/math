# An unconditional rank-38 upper bound on the genuine 444 inventory

Zhang, Yongxian

In any rank-38 candidate SRG(99,14,1,2), the actual number G444 of charge-four squared-norm-44 fields (one fixed charge sign) is at most **62,405**. No excluded marking or symmetry assumption enters. These are actual fields: their integer coordinates have sum of absolute values at least 44, and norm 44 forces all entries to be 0 or of the same unit sign.

The exact original 221-coordinate identity is obtained from 91 nonnegative inequality multipliers and 35 signed equality multipliers. Its rational upper is
`263278960755799398473209187462279552676314848097861205047/4218870925786114000015656231823443956019312919333017`,
strictly between 62,405 and 62,406. Integer rounding gives the stated bound. This is an inventory cap, not a graph exclusion; in particular the bound alone is insufficient to make the preceding neutral-444 bridge contradictory.

Replay with Python standard library:
```
python3 -IB upper444.py ../2026-12-26-rank38-three-stock-whole-rank/check.py source.zip ../2026-12-24-rank38-global-small-shelf-prices/verify.py certificate.b64
```
Use the original `source.zip` obtained by ordered concatenation and base64 decoding of `../2026-12-23-rank38-four-family-overlap-2986/rank38-four-families.zip.b64.00` through `.12`, SHA-256 `3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c`. All original hashes are checked. Independent cold replay PASS, zero residual across 221 coordinates. No optimizer needed.
