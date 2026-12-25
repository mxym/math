# Five switches at seventeen groups must spend actual native 028 axes

Zhang, Yongxian

**Seven-marker rank-38 face only:** 016,020,121,125,127,226,337. A batch consists of 17 disjoint groups of genuine co-positive 337 sources, five of size two and twelve singleton, with all exchanges across groups long (at least 19). None of the five within-group radii is seven. If all five are short, **at least three switch differences are different pairwise orthogonal genuine native 028 axes**, all used at the actual positive pair P. If a switch can itself be long there are still at least two such axes; the only way below three needs a co-positive genuine 226.

For the whole seven face, at every vertex-pair fiber of size m write N_m for its number of actual unordered short exchanges. The component table gives **5N_m≥7m−129** unconditionally and **8N_m+1_exception≥11m−201**. An exception is possible only when the *entire* fiber has exactly 22 vertices and its entire short graph consists of five disjoint edges. Such a fiber must carry a real radius-seven pair or the three actual native 028 axes above. In particular the global genuine pair inventory is at least **27,744**, and **28,600** in the S=1 subcase. These are not counts of abstract residues or a proof against the seven face.

## Physical price at seventeen groups

Use the [full native batch setup](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775) and the [physical center comparison](https://github.com/mxym/math/commit/93d069229816466d4c78f69d180371faecbb9bad). Take independent uniform representatives in the five pairs. For a resulting long transversal T write W(T)=Σ(r−19), and r_j for the five internal switch sizes. Set
~~~
 v = 4 mean W(T) + Σr_j ≤ 203,
 y = 2 mean(7D_P − 4·1 − Σ_(b∈T)b).
~~~
The half-mean becomes integral because each source coefficient in y is −1 or −2. Every transversal is long and its Gram entries between different groups are determined by their finite residues; in particular 4 mean W is an integer (each term uses at most two fair choices). The old center identity gives y²=460−2v. The true 026 absence here implies both opposite hats H are negative in every source; y has charge −2, is zero on both P and −2 on each H. Shift **once, not twice**, at all four original stations:
~~~
             Z=y+D_P+D_H,        Z²=432−2v.
~~~
Indeed D_P²=D_H²=50 and D_P·D_H=−20, while y·(D_P+D_H)=−44 by D_x·y=7y_x+2 charge(y). Thus Z has charge 2, P values +1 and H values −1. At v=202 it has norm 28; the two root positives consume two out of the three units Σ Z_i(Z_i+1)/2. A remaining negative double would give a charge-three field of square 31 by adding its original station, below its sum magnitude 33. So Z is **true unit 228**, which is forbidden here. At v=203 Z is a genuine 226 and P its only two positives. At v=200 it is a genuine 232: a positive double would shift to charge-one square 19 (<21); a negative double would shift to charge-three square 35 whose sole positive must be that shifted site. It would therefore neighbor both P to clear them, hence be one of the two hats, but their values are both −1. A magnitude at least three is excluded by the triangular budget (a negative triple shifted by its station would already give charge-three square <33). No absence of genuine 232 is claimed.

## Complete finite lower-tariff table

Choose T of minimum W over the 32 transversals. All five internal radii are ≥10, so W≤38. The unmodified four-/five-anchor exclusions from the previously cited finite work leave ten six-frame mother charts, with at most one point off those six lines. For each chart enumerate five original switch entries up to the permutations of identical lines and orientations of a symmetric split line. For each alternate norm-five finite label use the least compatible physical switch radius in 10,11,14,...,25, excluding 12,13; native radius seven is absent and in this batch no radius seven is in use. Discard only a replacement with new transversal weight below the chosen minimum or above the physical ceiling 47. For every choice the mixed cost v0 uses each singleton–singleton native weight four times, each singleton–paired-end weight twice, and every weight between two paired groups exactly once, plus the five minimum internal radii. The finite recursion drops candidates only using valid remaining-term minima. Every actual configuration therefore appears among the leaves and its actual v differs from v0 by a nonnegative multiple of seven. The leaves are a **relaxation**, not graphs.

|v0|unchanged oriented labels|same or opposite line|leaf count|
|---:|---:|---:|---:|
|196|3|5|3|
|198|5|5|12|
|200|4|5|10|
|202|0|5|1|
|202|1|5|2|
|203|4|4|50|

There were 428 symmetric slot patterns, 284 retained and 5,658 integer search nodes. The last two 202 rows cannot rise by seven and are physically excluded by true 228. Every unchanged oriented label gives a native difference: if short its radius must be 14 because a native square-14 field cannot occur in rank 38. If any actual radius is lifted by seven, only v0=196 can afford it and only one such lift is possible. Thus all-short batches use at least three true native 028s; even with a long group, at least two survive. For two switches, if one has unchanged label, then changing its endpoint changes neither of its actual radii to either endpoint of the other group: each cross-radius is in 19..25, uniquely determined by its native residue. Taking differences gives orthogonality of the real switch axes. Nonzero perpendicular axes cannot coincide up to sign. In fact every counted native axis is orthogonal to every source outside its own pair, since each outside source has equal physical distance to its two ends. This last assertion requires the long cross-pairs, and is not a ban on three orthogonal 028 axes across the graph.

## From the actual component table to full-graph counts

The [existing connected-component recursion](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775) already contains the seven-face cap of eight (not nine) switches at sixteen groups and the allowance of at most one radius seven across a compatible batch. Re-evaluating its seven-face table (without imposing any new restrictions) gives m=18..32 edge floors

    0,1,3,4,5,7,8,10,11,12,14,15,17,19,20.

At smaller m use zero. These imply 5N_m≥7m−129 and 8N_m≥11m−201, except that the second row may lack one at m=22,N_m=5. Above 32, averaging the 32-source bound gives 20m(m−1)/(32·31), which satisfies both lines. At that one possible deficient case the five edges must be a matching: two meeting edges would yield a cover by four vertices, leaving an independent 18-set. The [physical 18-set bound](https://github.com/mxym/math/commit/93d069229816466d4c78f69d180371faecbb9bad) would then give N_m≥2m−37=7. Thus the entire deficient fiber is exactly the 17-group, five-short-switch configuration above unless a seven is present.

Let K22 be the number of such actual tight size-22 root positions, M14_iso the graph-wide number of **original isolated two-source components of genuine native radius 14**, and E7 the true radius-seven count. Since distinct P use distinct physical source pairs, K22≤E7+floor(M14_iso/3), and E7≤126 by the [single-Fano edge price](https://github.com/mxym/math/commit/47584852ef6c518adc329f4e652ae9247fe269ce). We do not replace M14_iso by the number of native 028 axes: a physical axis may be used at more than one root pair, and there is currently no assumed uniform small all-shape inverse.

Summing over precisely 4158 nonedge roots yields
~~~
          5 N ≥ 7 B − 129·4158,
          8 N + K22 ≥ 11 B − 201·4158.
~~~
With the [published true B floors 96443 and 97054](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29), the unconditional first line gives 27,744 / 28,600. If **K22=0** the second gives 28,140 / 28,980 instead: that is not the unconditional result.

### Reproduce

Run using Python 3 and a C++17 compiler:
~~~
python3 -I -B verify.py PATH_TO_short-circle/verify.py PATH_TO_full-fiber-price/verify.py PATH_TO_broad-component-prices
~~~
The arguments are the predecessor's pinned short-circle and full-fiber-price scripts, and the broad-component-prices directory containing frames.py and components.py. The checker validates their content hashes, replays the old 4/5-anchor searches, builds this package's independent five-switch leaf histogram executable in an isolated temporary directory, checks the six exact populated cells, and reruns the previous component DP and all-size arithmetic.
