# At most 70 norm-14 lines at global rank 40

Zhang, Yongxian · 2026-12-20

The [three-layer intersection identity and orthogonal-family bound](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) give at most ten mutually orthogonal norm-14 lines, in every rank. At mod-seven rank 40, all the roots projecting to a fixed isotropic projective point are mutually orthogonal and orthogonal to the c radical lines. Thus each color has size at most 10−c, and any two colors on the same projective point together have size at most 10−c.

Insert this into the [mean Gram and finite spectrum](../2026-12-20-rank40-shell-73/) and the [three-color projected-support test](../2026-12-20-rank40-shell-72/). No part of their algebra changes: the Schur and exact trace tests still apply and the three-color test only uses the same-projective-point cap to detect distinct rays.

The included `rank40_shell_check.py` is an exact standard-library replay of the threshold 71. It enumerates c=0,…,10, all partitions of S≤44 into non-single multiplicities minus one, and the least number of singleton colors that would reach 71. Both summation tests only get harder when singleton colors are added. The pair and triple tests are restricted to non-single colors, which is a harmless relaxation. There are no surviving profiles. Hence rank 40 has at most **70 norm-14 lines (140 signed vectors)**. No profile reaching 70, no graph, and no impossibility of rank 40 is asserted.
