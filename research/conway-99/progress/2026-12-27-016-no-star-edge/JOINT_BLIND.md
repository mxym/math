# Disjoint 228 debits for wing-tip crowding and signed blind crowding

Zhang, Yongxian. On the rank-38 fourth support with true 125, 228 and no 230, this improves the D≤251 bound to **D≤247**. The no-228 support already obeys D≤228. No whole support closure is claimed.

For the notation see the [two-square one-edge inverse and signed blind bins](https://github.com/mxym/math/commit/13ccee04b96641d427f959e216b206ccfec3aaa4) and the [weighted-edge census](https://github.com/mxym/math/commit/fc0ca283587bb587457051e38ea1565fa40bdc09). Use only physical pairs in the same graph.

On a fixed physical edge e, retain r total through-lines, x two-square ones and their complete square-label occupancy profile. The previous 12-label integer bill c0 is a minimum for singleton conflicts at either endpoint. Every paid K2 pair in that bill has **a two-star on its three acute agreements**. It is charged at up to two directed edges at the middle vertex, hence costs at most one unit globally when the cheaper endpoint is used at each edge.

There is a disjoint bill. Orient every through-line positively at the same endpoint. There are 8r signed blind incidences in 144 bins. A pair repeating a signed blind bin agrees on the edge and the blind station. If it is a pure four-pair, it is a B1 pair, hence supplies two repeated signed bins at the edge; by the two-core result, 2B_e≤2 floor(x/2) even when 228 is present. Otherwise the pair must be a physical K2. It has exactly three acute agreements, the common roots and the repeated blind station, so their induced graph consists of **only this one edge**. Such a pair spends one unit at this edge, and cannot pay for a signed blind repeat at another edge. In the opposite orientation of a K2 there are only *two* agreements, too few to earn this payment. In particular none of these K2s is charged by the two-star tip bill above. Let j_e count these actual single-edge K2s. Excesses beyond one in a bin are bounded by pair counts, so
```
j_e≥(8r−144−2 floor(x/2))_+.
```
Also r=18 and x≤1 requires j_e≥1: if j_e=0 then every signed blind bin is filled exactly once, and the real eigenvector supported on the 24 wings gives the identical 4|18 contradiction from the published blind-bin proof, irrespective of other K2s not repeating a signed blind bin. Thus
```
C_e = c0 + max(0, 8r−144−2 floor(x/2), [r=18 and x≤1])
sum_e C_e ≤ K2 ≤ U .
```
This is a single physical K2 inventory; these two disjoint components are **not** separate draws of U. The unclassified types are not needed.

Replaying all 331 (r,x) bins with their exact minimal cost yields two simultaneous supporting inequalities:
```
2r+3x ≤ 37+5 C_e,        9r+14x ≤ 170+20 C_e.
112D ≤ 25641+5 K2,       512D ≤ 117810+20 K2 .
```
The second bound and the retained positive coefficient from the original-221 228 upper price give D≤247.564370899…<248: explicitly U≤C−q(259−D) with C,q as in the preceding weighted-edge paper; the rational bound is (117810+20(C−259q))/(512−20q). On no-228 the first inequality recovers D≤228. The new cutoff removes levels 248–251 on top of the old +228 cutoff. The independent signed blind inventory of subsequent searches is not silently merged with this one.

Run `python3 -IB joint_blind.py`; optionally append the original d0025f38 `price.b64` to authenticate the complete original-coordinate price and its retained multiplier.