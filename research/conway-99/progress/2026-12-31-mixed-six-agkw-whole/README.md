# The six-family mixed allowance 018/024/026/121/125/230 is impossible

Zhang, Yongxian

At rank 38 in the mixed entrance with 337 absent, the four extra allowed families cannot all lie in **024,121,125,230**. We impose no positivity on these four. This strengthens the [akw result](../2026-12-31-mixed-akw-five-excluded/) by allowing genuine 121 as well as 125. The six-family allowance is new; it does not remove a second five-family support from a census that already excluded akw and gkw.

**Applicable inputs.** Absence of 226 makes every genuine 018 perpendicular to every native Hoffman 22-set. If J such sets have centered real span at least d, the real 018 frame is supported in dimension at most 44−d. We use the [akw rows](../2026-12-31-mixed-akw-five-excluded/) that require absence of ordinary 016 and genuine 020/226, not absence of 121 or 125. In particular the true-026 bank has the actual unoriented inventory T=L26−4G121, not L26. The theorem identifying every norm-26 short difference of genuine 018s as signed-unit is [valid with 121 present](https://github.com/mxym/math/commit/57fc6cf06ec17515ad3cf1c3b2c071cc56e03244). With neither 016 nor 020, the sole transverse option on a true 026 is the 024/022 box and the six-split cap applies. The 024 and 028 rows, private 022 tariff, and Fano cutoff are justified as in [gkw](../2026-12-31-mixed-gkw-five-excluded/) and akw. In the stored prices the Fano upper bounds are 8,6,5 at J≥6,9,11 (by the no020 endpoint projection), 2 at J≥16 and 1 at J≥17 (a product-four pair would require a true 020). No 337-positive price, no 121-zero equation and no numerically estimated cap is used.

**Integer J cover.** The first two exact lower bounds raise J from 0 to 7, then from 7 to 10. The ten remaining certificates each contradict a nonnegative comparison row of the original 221-coordinate system on the following disjoint intervals:
~~~
J interval       10–11  12–13  14  15  16  17  18  19–20  21–22  23 and above
minimum d          9      11   12  13  14  15  16    17     18      19
strict terms     178     180  160 165 165 151 168   167    167     167
~~~
The rank bounds use the selected-rank ladder and, in particular, [19→17 and 21→18](../2026-12-31-native-span-19-seventeen/) and [23→19](../2026-12-31-native-disjoint-exhaust-16/). The last price does not use an upper bound on J. Although a strengthened transverse 032 cap helped discover these prices, no such new row occurs among their multipliers.

**Replay.** Run `python3 -IB verify.py` in a full checkout. For a detached copy, the seven optional arguments are exactly those of the akw paper: the cgkuv support source, atlas ZIP, base verifier, whole-stock verifier, both-018/026 upper-envelope verifier, station archive and complete-337 flags program. The script checks 163+162 initial terms and 1,668 interval terms, all 1,993 in rational arithmetic across every coordinate. It reconstructs the finite Gram kernels over all 16,856 norm-four vectors, uses only the prescribed real dimension on each interval, and checks every inequality multiplier and pivot. This proof does not address a support allowing any one of 016,020,127,226,228 or 337.
