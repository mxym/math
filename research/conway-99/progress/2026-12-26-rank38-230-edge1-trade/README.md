# Exact-eight +230: many real single-edge 024 differences, or a large 121 stock

Zhang, Yongxian

Rank 38, fourth exact-eight support with +230. Write g for the true 121 count and q1 for the number of physical unordered pairs of genuine 016 lines sharing a square at angle four whose 024 difference has exactly one internal edge on each shore. This is a count of actual pairs (and of distinct unoriented difference axes by Sidon), not an unmarked raw-shell quantity. Then

    g + lambda*q1 >= beta,   lambda = 367321581966455159650679591205564303118240917759219317832629788015800000 / 8945900090858458995114780771295139859690065811325634024101145249107838519,
    beta = 187323375778275190846505159684184413606607635356069784847817861793179912423977 / 71567200726867671960918246170361118877520526490605072192809161992862708152.

Here lambda is approximately 0.04106032688 and beta is approximately 2617.44729255. In particular:

| Upper bound on g | Required q1 |
| ---: | ---: |
| 2070 | 13333 |
| 2200 | 10167 |
| 2400 | 5296 |
| 2500 | 2861 |
| 2574 | 1059 |
| 2600 | 425 |
| 2616 | 36 |

If q1 vanishes entirely, g is at least 2618. At most 77 of the 1386 two-field edge-direction slots could then be empty; among the 231 physical triangles at least 154 have all six edge-direction slots filled, because every missing slot lies in a unique triangle. These conditional conclusions do not assert q1 vanishes and do not exclude the +230 face.

## Lift the original rows by one physical column

Use the two physical angle-two/angle-four supplies and the ordinary atom incidence identities from [the previous price](https://github.com/mxym/math/commit/f10faed62283369ace2f059e252dc5b7dc97808e). Every actual shared-square angle-four axis has either one or two internal edges per shore. Its two shores together thus cost 2 or 4 in the complete actual 024 edge stock E024. The axes for distinct source pairs are distinct by the all-016 Sidon theorem. Hence E024 >= 2q1+4(H4-q1), not merely E024>=2H4. The remaining actual square and angle-two counts give the following always-nonnegative row:

    2 E123 + 21 G014 + E024/2 - 160 D + 41580 + q1 >= 0.

In the attached certificate this is the sole positive row carrying the q1 coordinate. All other old inequalities and equalities carry zero there. Cold verification in the original 221 coordinates shows that the linear combination is exactly g-beta upon suppressing this one coordinate; reinstating its known coefficient gives g+lambda*q1-beta. There are 40 positive and 73 signed prices, with zero discarded angle residuals. No optimization software or floating point is needed for verification. Reproduce with the same four inputs and command as the [2070 price](https://github.com/mxym/math/commit/f10faed62283369ace2f059e252dc5b7dc97808e).