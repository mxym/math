# Exclusion of the whole t=2 inventory phase, rank42 no-Fano M51/Y24

Zhang, Yongxian.

Apply the individual charged-shell centroid and marked-support transportation theorem [f9750675](https://github.com/mxym/math/commit/f9750675ed5f55461f59f617c7a914502a110496) without modifying any inequality, physical normalization, rounding envelope or input chart row. In the earlier source, t=3 was only the range scanned in its final three lines; every price is a weak bound for any W,t with the specified populations, including t=2. The included file gives two old transport prices and two fully separate six-shell centroid tangent prices, one newly frozen near W=598. T is covered by convexity and by checking T1 and T1−1, exactly as in that theorem.

The earlier [42-layer theorem](https://github.com/mxym/math/commit/76a23819ed71230968324f5a13877a27cc287805) and upper-cut chain leave W=582,584,…,610. All 15 layers vanish. Counts of (W,E,R) groups passing the initial necessary reserve, in this W order, are 207, 194, 180, 167, 154, 141, 128, 115, 101, 88, 75, 62, 49, 36, 22 = 1,719 groups. All are directly contradicted by exact positive margin at T1 and nonpositive final slope. No graph/LP-model solution is claimed. This closes phases 2,3,4, but does not settle M51/Y24 or rank 42.

**Replay:** use the two same-basename siblings, `python VERIFY.py` (standard library, no solver). Optional `python VERIFY.py NINE_SHELL_FRAME.py rank42-one-fano-rich.tar.gz` verifies the pinned 143-coordinate pointed chart identity as well.

Independent standard-library replay reproduced all 15 W rows and 1,719 E/R groups and `VERIFIED M51/Y24 entire phase t=2`. The 143×17 encoded pointed table is identical to the prior independently authenticated source.