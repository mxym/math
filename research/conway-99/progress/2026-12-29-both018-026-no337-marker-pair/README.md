# Without 337, the mixed 018/026 entrance must contain 125 or 024

Zhang, Yongxian

Suppose the Conway 99 graph has rank 38 with genuine neutral families 018 and 026 present and genuine 337 absent. Write A125 for the number of true charge-one fields of square 25, and L24 for the number of unoriented neutral lines of square 24. Then

`A125 + L24 ≥ 4,442.`

The two summands are actual populations: A125 is the selected **unit** chart form 344 U125 rather than the whole charge-one shell, and every nonzero neutral field of square 24 is unit (a doubled coordinate would give a charge-one translate of square at most 19, below the minimum 21). Thus the equation excludes every support missing both named families. In the universe with 018 and 026 present and 337 absent, there are nine further independent *formal* binary choices; this clause alone removes 128 of the resulting 512 formal supports. It does not establish that any remaining support or the graph exists. It does not assume that 026 is absent or use first-entrance-only prices.

**Certificate.** Reuse the [unrestricted mixed-subface cone](../2026-12-29-both018-026-no337-upper-envelope/README.md). Besides its cited exact rows only the nonnegativity of the genuine 127 count 344 U127 is used. The accompanying 75 multipliers give, in all 221 original coordinates, the exact identity
`344 U125 + L24 = 10064855/2266 + a nonnegative combination of proved rows + a combination of equalities`.
Taking an integer ceiling gives the claim. No optimization or sampled instances are required to check the result.

Run `python3 -IB verify.py` with the cited repository directories as siblings, or give the original atlas archive, base script, stock script, and upper-envelope verifier as four arguments.
