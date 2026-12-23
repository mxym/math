# The whole t=1 phase is absent: individual-shell prices on the actual seven-spaced angles

Zhang, Yongxian.

This theorem is restricted to rank42 no-Fano M51/Y24. The [individual-shell theorem](https://github.com/mxym/math/commit/f9750675ed5f55461f59f617c7a914502a110496) and the entire t=2 proof [ce3e9404](https://github.com/mxym/math/commit/ce3e9404fdaf2273aa24190347eef3b2c1941ef8) apply unchanged except for one strengthening of the squared-error lower bound in the six separately priced shells.

Let C be any one of the 51 actual native Hoffman cocliques. In the public fixed-Hoffman angular chart [404b4ca3](https://github.com/mxym/math/commit/404b4ca3738aad66b8b1adaf28ca32cb6c88b485), the possible raw angles z=−Σ_{y∈C}f_y for each marked shell, over all labeled grades present in its nonnegative average, are respectively:
* charge 1, norm 25: −3,4,11;
* charge 2, norm 30: 1,8,15; charge 2, norm 32: 1,8;
* charge 3, norms 33 and 35: 5,12 each;
* charge 4, norm 44: 9,16.

In each case z≡4c mod 7, where c is the charge. Since f+c/9 is centered and C has 22 elements, its projection along the centered negative Hoffman indicator is z−22c/9. Summing 51 such indicators gives the ACTUAL projection v=S·(f+c/9) in the progression (238/3)c+7ℤ; the same reasoning applies separately to every oriented field in every equally weighted sector. Consequently (v−τ)²≥dist(τ,(238/3)c+7ℤ)², whereas the previous proof simply bounded it by zero. Add exactly Σ_s w_s n_s dist(τ_s,(238/3)c_s+7ℤ)² /98 to each six-centroid lower bound, leaving the three-dimensional stock account, rational coefficient error, positive transport, and convexity in T unchanged. Averages of the individual squared errors retain this lower bound; there is no assumption that a shell *mean* itself lies in the progression.

Earlier bounds give odd W=579,581,…,611. All 17 layers are contradicted on all 217, 219, 210, 197, 184, 171, 158, 145, 131, 118, 105, 92, 79, 66, 52, 39, 26 groups, 2,209 groups total, via the exact upper-end T1/T1−1 test. This closes t=1,2,3,4, leaving only t=0 in M51/Y24 at this stage; it is not an all-rank result.

**Reproduction:** same-basename .py and .prices; `python VERIFY.py`, no solver. The fixed angle lists above are the input table of the cited fixed-Hoffman certificate, not roots found numerically. Optional `python VERIFY.py NINE_SHELL_FRAME.py rank42-one-fano-rich.tar.gz` reauthenticates the pointed first moments.

Independent exact standard-library replay reproduced all 17 W rows and 2,209 E/R groups; final output `VERIFIED M51/Y24 entire phase t=1`. No solver or floating decisions are used.