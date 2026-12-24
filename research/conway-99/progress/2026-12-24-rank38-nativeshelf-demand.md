# Replace native mixed boxes by the actual native 028 shelf in the global demand

Zhang, Yongxian. Assume rank 38 and \(G_{016}=G_{026}=0\). Let \(C=C_{028}\) count the two signs of the original norm-28 lines. On the same whole-graph quantities as the [quarter-price certificate](https://github.com/mxym/math/commit/bb0ed920fecea2e93d66a0560636d91a80068f46), the following holds with **both box types present**:
\[
 B+\frac{2119250}{2160231}C+\frac{39963}{720077}T_0+
 \frac{289429}{8640924}T_1-
 \frac{11867800}{213862869}E_8
 \ \ge\ \frac{843941271446}{71287623}.
\]
The old price remains valid too (equivalently use the smaller of \(C\) and \(T_0\) in the replaced part). In particular using \(T_0\le21C/2\) gives a second necessary price not involving \(T_0\) at all, with coefficient \(2119250/2160231 + (21/2)(39963/720077)\) on \(C\).

Here is the change at its source. An unoriented native \(h\) with \(n_h\) real splits contributes \(400 n_h/17200\) to the average angle-four edge count in the H sectors: each split has a nonisotropic 018 residue, with exactly 400 incident H; the two opposite summands give one unordered edge, not two. The old baseline budgets six splits on each native \(h\). By the [all-axis physical ceiling](https://github.com/mxym/math/commit/eba42de4cd9d88a7ff16f090424641a4cbaa5ecd), \(n_h\le7\). There are \(C/2\) native lines, so their **entire excess above the old baseline** is at most \((400/17200)C/2=C/86\). Previously deletion covered this excess by \(T_0/86\). Nonnative \(h\) have eight qualifying H per split in the old projected bound, untouched by this substitution. Thus in the [two physical rows](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73) replace \(T_0/86\) with \(C/86\), keeping the same 024 bound and the same true coefficients on all other terms. The two nonnegative row prices sum to \(182255500/2160231\). The published original certificate, including all the other 138 coordinates, is unmodified. Consequently the shift in total price is exactly \((2119250/2160231)(C-T_0)\). No inference of global nonexistence is made here.


## Exact coefficient check

```python
from fractions import Fraction as F
old=F(2239139,2160231); weight=F(182255500,2160231)
a=weight*F(400,17200*2)
assert a==F(2119250,2160231) and old-a==F(39963,720077)
assert F(400,17200*2)==F(1,86) and a>0 and old-a>0
print('PASS two original positive rows, native population coefficient',a,'remaining T0 coefficient',old-a,'native-only supply coefficient',a+F(21,2)*(old-a))

```
