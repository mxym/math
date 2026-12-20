# Three matched good prisms: 53 excluded marked charts out of 60

Zhang, Yongxian · 2026-12-20

For the induced six-triangle K3,3 with one nominated good prism in each row and each column of the marked 3 by 3 crossing array (mask 84), see the [preceding 27-site-core and contact-margin derivation](../2026-12-20-k33-three-good-matching/). The residual gauge acts through the two shores and propagated relabelings of the nine labeled triangle fibers; it is a coordinate symmetry of the finite search, not an automorphism requirement on the putative graph.

Of 170 oriented charts with a nonempty three-layer margin domain, 60 remain modulo this gauge. In the 53 in the table below the necessary exterior row constraints are inconsistent. These 53 represent 153 of those 170 orientations and 63,275 raw contact triples counted ONCE per marked representative, not across its orientation orbit. The remaining seven marked charts have not been eliminated by this result. There is no global nonexistence conclusion. In fact the one remaining largest chart alone has 270^3 = 19,683,000 raw triples. The separate 22-chart initial run checked 842 triples with no gauge reduction.

For each fixed 72-row incidence table C, an exterior vertex x has exactly 11 exterior neighbors. The sum of their old-incidence rows must have 27-coordinate target 2·1−C_x(I+W). Obtain the row domain by enumerating the required 3,4,4 neighbors in their three layers matched to the corresponding cap quotas. In the rows selected for x, a pair sharing two old sites is impossible, since x would be their third common neighbor. Candidate neighbors of x must not meet it in two old sites and cannot visit an old site of 0 remaining budget. For each pair x,y of selected exterior sites, their rows r,s must satisfy r_y=s_x and |r∩s|=2−|C_x∩C_y|−r_y. Delete any row without support; if any row domain empties then no graph can realize this incidence table. Skipping costly pair comparisons and terminating intermediate passes early weaken the test only. The optional preliminary two-layer filter uses only the upper bound on common exterior neighbors because their unknown third layer contributes nonnegative counts, while the six old sites not touched by the third layer have exact budgets already. Complete surviving row domains would not themselves be evidence of an extension.

The code computes the stabilizer action independently on 27 old labels and retains a least nonnegative mixed-radix encoding for each chart's three-layer table orbit. Each retained tuple pays |G|/|Stab| raw triples. Require the weighted total raw in each result to equal the raw column below. The output tuple is (#first-bank indices, orbit representatives checked, raw tables covered, survivors, ...). Each has zero survivors. The row-domain tests do not assume any graph symmetry and use neither an SMT solver nor floating-point thresholds. Runtime dependency: Python 3.10+ and NumPy; no multithreaded BLAS required.

|Base|Chart|Gauge size|Equivalent oriented charts|Raw tables|
|---:|---:|---:|---:|---:|
|1|106|1|2|27|
|1|166|2|1|2100|
|3|21|6|2|81|
|3|59|4|3|2009|
|5|62|1|2|2|
|5|69|1|2|40|
|5|135|1|2|4|
|6|21|6|1|441|
|6|62|1|6|44|
|6|69|2|3|49|
|6|135|3|2|18|
|6|168|6|1|60|
|7|21|1|2|5512|
|7|106|2|1|32|
|7|135|1|2|3060|
|7|140|2|1|64|
|8|135|4|1|288|
|8|195|2|2|1248|
|9|28|1|2|9|
|9|106|2|1|8|
|9|195|2|1|972|
|9|200|1|2|306|
|10|7|1|4|8|
|10|52|2|2|48|
|10|190|1|4|864|
|11|195|2|2|1156|
|12|166|4|3|32|
|13|7|2|2|36|
|13|21|1|4|2376|
|13|28|2|2|676|
|14|7|1|2|256|
|14|21|1|2|360|
|14|28|1|2|144|
|14|81|1|2|440|
|14|91|2|1|576|
|15|7|2|2|143|
|15|52|1|4|60|
|15|59|2|2|18|
|16|21|1|4|273|
|16|28|2|2|384|
|16|161|2|2|81|
|17|21|2|3|405|
|17|28|1|6|140|
|17|106|6|1|4096|
|17|195|6|1|343|
|18|7|4|9|100|
|18|21|12|3|1728|
|18|62|4|9|324|
|19|21|6|2|17172|
|19|59|4|3|21|
|20|0|6|6|11250|
|20|37|2|18|2662|
|20|126|18|2|729|

Replay all 53, after saving the accompanying Python source as replay.py:

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B replay.py 84 1 106 0 9999 0
python3 -B replay.py 84 1 166 0 9999 0
python3 -B replay.py 84 3 21 0 9999 0
python3 -B replay.py 84 3 59 0 9999 0
python3 -B replay.py 84 5 62 0 9999 0
python3 -B replay.py 84 5 69 0 9999 0
python3 -B replay.py 84 5 135 0 9999 0
python3 -B replay.py 84 6 21 0 9999 0
python3 -B replay.py 84 6 62 0 9999 0
python3 -B replay.py 84 6 69 0 9999 0
python3 -B replay.py 84 6 135 0 9999 0
python3 -B replay.py 84 6 168 0 9999 0
python3 -B replay.py 84 7 21 0 9999 0
python3 -B replay.py 84 7 106 0 9999 0
python3 -B replay.py 84 7 135 0 9999 0
python3 -B replay.py 84 7 140 0 9999 0
python3 -B replay.py 84 8 135 0 9999 0
python3 -B replay.py 84 8 195 0 9999 0
python3 -B replay.py 84 9 28 0 9999 0
python3 -B replay.py 84 9 106 0 9999 0
python3 -B replay.py 84 9 195 0 9999 0
python3 -B replay.py 84 9 200 0 9999 0
python3 -B replay.py 84 10 7 0 9999 0
python3 -B replay.py 84 10 52 0 9999 0
python3 -B replay.py 84 10 190 0 9999 0
python3 -B replay.py 84 11 195 0 9999 0
python3 -B replay.py 84 12 166 0 9999 0
python3 -B replay.py 84 13 7 0 9999 0
python3 -B replay.py 84 13 21 0 9999 0
python3 -B replay.py 84 13 28 0 9999 0
python3 -B replay.py 84 14 7 0 9999 0
python3 -B replay.py 84 14 21 0 9999 0
python3 -B replay.py 84 14 28 0 9999 0
python3 -B replay.py 84 14 81 0 9999 0
python3 -B replay.py 84 14 91 0 9999 0
python3 -B replay.py 84 15 7 0 9999 0
python3 -B replay.py 84 15 52 0 9999 0
python3 -B replay.py 84 15 59 0 9999 0
python3 -B replay.py 84 16 21 0 9999 0
python3 -B replay.py 84 16 28 0 9999 0
python3 -B replay.py 84 16 161 0 9999 0
python3 -B replay.py 84 17 21 0 9999 0
python3 -B replay.py 84 17 28 0 9999 0
python3 -B replay.py 84 17 106 0 9999 0
python3 -B replay.py 84 17 195 0 9999 0
python3 -B replay.py 84 18 7 0 9999 0
python3 -B replay.py 84 18 21 0 9999 0
python3 -B replay.py 84 18 62 0 9999 0
python3 -B replay.py 84 19 21 0 9999 0
python3 -B replay.py 84 19 59 0 9999 0
python3 -B replay.py 84 20 0 0 9999 0
python3 -B replay.py 84 20 37 0 9999 0
python3 -B replay.py 84 20 126 0 9999 0
```

