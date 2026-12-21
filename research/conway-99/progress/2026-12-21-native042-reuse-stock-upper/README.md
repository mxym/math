# Exact upper prices for the remaining native 042 stock and the station 123 count

Zhang, Yongxian

Assume the rank-38 terminal six-family face \(\{016,020,125,127,226,337\}\). Let \(C042\) denote the oriented original/native-zero raw neutral squared-norm-42 count; \(I\) the oriented unit original \(028\) count; \(T=C123-99\) the true original station-congruence \(123\) count; and \(E\) its total positive-edge flags. The previous [unit-stock identity](2026-12-21-last-six-native28-unit/README.md) gives \(I=C028-12T+2E\), \(790\le I\le1522\). Here the variable \(E\) is added to the archived 21 base coordinates; no per-extension interpretation is used.

The [native 042 transfer and reuse bound](2026-12-21-native042-mass-and-r21-reuse.md) removes at least \(\frac{314}{3}I\) oriented nonunit 042s with doubles but no triples, at least 1,898 unit high-triangle 042s that cannot be 337 differences if all \(337\) negative shores are triangle-free, and the disjoint stock \(8316+152T\) with magnitude-three sites. For genuine same-positive-pair \(r=21\) differences, the allowable native-zero unit stock is therefore at most
\[
 F=C042-152T-\tfrac{314}{3}I-10214 .
\]
This does not remove nonunit differences of fields with different positive pairs.

Using the archived \(\texttt{stable38.json}\) from the [portable station atlas](2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart), a 13-row exact positive combination gives
\[
 F\le\frac{116914372502}{3002769}=38935.52001569\ldots .
\]
The first certificate below uses only the indicated nine W/C/compatibility rows and C14neg from the archived inequality list, \(G014\le4\), \(I\ge790\), and \(E\ge0\), besides the six extinct-type equalities. The allowed direction inventory is sign symmetric. It is therefore at most **38,934 oriented vectors**, or **19,467 actual unoriented lines**. The 57-pair physical reuse cap per line yields at most **1,109,619** unordered same-positive-pair native-zero radius-21 pairs in this branch. This is a supply bound, not a demand or an exclusion.

The same base and \(I\le1522\), \(E\ge0\), \(G123\le805\) give another 13-row bound
\[
 T\le\frac{639046}{7791}=82.02361699\ldots,\qquad T\le 82 .
\]
Here the \(G123\) bound is the [published six-face stock cap](2026-12-21-rank38-final-six-stock-bounds/README.md); the extra finite \(T\) claim does not require the all-negative-triangles-absent premise.

## Exact replay

Run `python3 verify.py /path/to/stable38.json` with the [attached verifier](verify.py) and the extracted station chart. No LP package or floating point is needed. The row-name assertions distinguish ordinary nonnegative forms from the three stated geometric/count bounds. The only signed coefficients multiply the absent unit coordinates.


An independent replay against the archived chart reproduced both exact fractions.
