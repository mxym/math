# Two more necessary minimum-edge classes at a six-prism root: DHLPR, DJLNR

Zhang, Yongxian.

Assume mod-seven rank 38 and a triangle with six triangular-prism components. The [mandatory low-score star bound](2026-12-20-rank38-six-prism-low-star-coverage.md) guarantees a choice among 36 centres with total score at most 18, and 12 possible normalized minimum edges (ties are not assigned a fixed third word). Here two more **entire** classes at such a centre have no extension, giving ten of the twelve. This does not exclude all such centres, all six-prism roots, or rank 38 in general.

|minimum edge class|third-port orbits|complement principal rank 7|rank 6|rank 5|total ten-word stars reaching this stage|
|---|---:|---:|---:|---:|---:|
|DHLPR|54|502,046|3,194|2|505,242|
|DJLNR|54|220,395|1,506|4|221,905|

Ranks in the table are after a rank-31 regular block of the **39-site** shell is removed; they are not the global Gram rank. All the entries of ranks 6 and 7 fail the known distinct-six-word and old-pair-capacity continuation. For each rank-5 entry, we independently form the actual **49-by-49** Gram from its ten port-ordered sixwords and its physical mate matching in the JSON. For DHLPR third rows 19,47, the rank is 36, unit discriminant 5 (nonsquare). The two-dimensional complement permits the zero-radical and single-isotropic-line options; both runs produce 400 possible nonzero marked rays, plus the separate zero branch. In the zero branch only six distinct words remain versus the required 50. In the nonzero-line branches no zero-pairing word is compatible with orthogonality to a real nonzero isotropic line, and no ray has a viable continuation under the 50-word and pair-capacity requirements. For DJLNR rows 2,18,20,27 the determinant is 4 (square): the nonsingular two-space is anisotropic. Only the zero marked branch is possible; it retains **three** distinct sixwords each time when 50 are required.

The two JSONs retain every third-port group, counts, complete unresolved rank-five physical data, and the per-branch SHA-256 discovery transcript digest. Entry times are nonessential. No fractional solver is used. From the progress directory:
```sh
python3 2026-12-20-rank38-six-prism-low-star-driver.py 0 1 DHLPR
python3 2026-12-20-rank38-six-prism-low-star-driver.py 0 1 DJLNR
python3 2026-12-20-rank38-six-prism-low-star-two-more-check.py
```
The first two (Python + Node) regenerate the branch arrays and digests with the same unchanged kernel as the earlier eight classes. The last command checks the saved 108 branch ledgers and reruns all six exceptional 49-site continuations using the [previously published direct checker](2026-12-20-rank38-six-prism-low-rank-star-fallback.py), which also needs NumPy. The two other minimum-edge classes are not included here.