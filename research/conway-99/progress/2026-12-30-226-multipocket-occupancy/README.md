# An integer occupancy bound and an invertible field for shared-positive 226 collisions at 018, 020 and 022

Zhang, Yongxian

Let f be an oriented, genuinely signed-unit neutral field, with independent positive and negative shores A,B of size s. Count actual unordered pairs of genuine 226s differing by the unoriented axis of f and sharing **exactly one** positive p. Order the two fields by b−c=f. Each source has private positives x in A, y in B and a common exterior negative set R of size 25−s:
~~~
b=e_p+e_x+e_y−1_B−1_R,     c=b−f .
~~~
Fix f and p, and draw one bipartite edge xy for each source, allowing parallel edges until excluded. These are overlapping populations of real fields, not theta coefficients sampled as independent graphs. The graph is SRG(99,14,1,2) everywhere.

* For **all ranks and palettes**, at s=9, the height-one p endpoint graph is a matching, and the degree at height two is at most **two counted with multiplicity**. Consequently the total per unoriented 018 is at most **684** if it has no height-three station and **99** if it has one, with no one-cap restriction. This strengthens the [earlier endpoint result](https://github.com/mxym/math/commit/23542007706af229de7b33a22f3c76e86ba1e11d).
* At s=10 there are at most **930−27t** sources per unoriented 020, or **840−17t** if genuine 228 is absent, where t is the number of exterior height-three stations of the used axis. At k=2 every endpoint has degree at most two. A double occupancy at that height requires **genuine 446**, with p as its unique positive.
* At s=11 for an independent-shore 022, each endpoint has degree one at most for k=0,1,2, and two at most for k=3, at every rank. On the first-entrance L+226 palette the total count per such axis is at most **825** for the exactly-one-common-positive case. Adding at most one pair with two common positives gives **826** for the two cases together. A shore edge would itself give genuine 230 (details below). These are not nonexistence claims for L+226.

## The integer square statistic

Let h(v) count the neighbors of exterior v on either shore; every signed site has four opposite neighbors. Put k=h(p). Fix any m different sources at the same f,p,x, and allow their y_i to agree. Let E consist of the exterior sites except p. For v in E put r(v)=number of the R_i containing v, w(v)=[v adjacent to x], z(v)=[v adjacent to p]. Let c_ext be the number of common exterior neighbors of p,x (at most two, since p and x are nonadjacent). With the polynomial convention C(a,2)=a(a−1)/2, define
~~~
S = sum over E of C(r+h−1−w−z,2).
~~~
Every summand is nonnegative, even at a negative integer. The exact identity is
~~~
S = s²−23s+151+k−C(k−1,2)+c_ext
    + m(s+2k−29) − sum_i [x adjacent to y_i]
    + sum_{i<j} |R_i intersect R_j|.                         (1)
~~~

Indeed the shore's degree and common-neighbor counts give sum_ext h=10s, sum_ext C(h,2)=s(s−1)−6s. Thus the constant sum of C(h−1,2) over E equals s²−19s+99−C(k−1,2). Among the ten exterior neighbors of x, the sum of heights is 14+2(s−1)−16=2s−4, by counting two-step paths into A; p is not among these neighbors. At p the 14−2k exterior neighbors have height sum 2s−5k: the total two-step count into A is 2s−k, and the k neighbors in B each contribute four. Expanding C(h−1−w−z,2) adds 24−2s, 28−2s+k, and the overlap c_ext. The actual field equation (Adj+4I)b=−4·1 summed on A gives sum_R h=8+k (the −(s−1) on B, the exterior p, and b's one A positive are the only contributions). At x and p one has |R∩N(x)|=4+[xy] and |R∩N(p)|=8−k. These identities give the linear term of (1). The last term counts the pairs at each v in r.

The b_i all have the same positive pair p,x and are distinct (b_i fixes c_i). Their half-distance is
~~~
d_ij=25−s−|R_i intersect R_j|+[y_i≠y_j] ≥ 11
~~~
by the [same-positive minimum](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6). In particular each intersection is at most 15−s, at most 14−s for equal y. Reversal gives the same conclusions at y. Using just c_ext≤2 in (1), the following is the largest possible S on the indicated putative m-subset:
~~~
s     k         m         upper for S
9     1,2       2,3       −2,−1
10    0,1,2     2,2,3     −11,−5,−5
11    0,1,2,3   2,2,2,3   −12,−6,−1,−1
~~~
These are exclusions of whole physical endpoint populations, not trials of selected 018 cores. In particular no three s9 sources at a common f,p,x exist at any rank. For s10,k2,m2 the same upper bound is exactly zero. Equality in all steps thus forces c_ext=2, both xy_i nonedges, the y_i distinct, and d=11.

## An actual invoice and its inverse

For any two incident sources define
~~~
K_B=1+D_B+3f,     H=b_1+b_2+K_B−d_x,    d_x=(3I−Adj)e_x .
~~~
The all-ones vector has charge −9; d_v has charge one and inner product 7U(v)+2q with a charge-q U. On A,B,exterior the K_B values are respectively 0,1,1−h. Its charge is s−9 and squared norm 99+2s²−25s, by D_B²=2s²+21s. Moreover K_B·b_i=−22+(7−3s)+3s=−15. As b_i·d_x=11, K_B·d_x=2(s−9), d_x²=23, direct expansion yields
~~~
charge(H)=s−6,     H²=158+2s²−29s−2d .
~~~
For s≥6 integer mass gives d≤(s−10)²+12. In particular at s=9,10,11 one has d≤13,12,13 respectively. On L+226 a same-positive difference is already signed unit; the missing genuine 024 and 026 therefore force d=11 throughout. The moment and transfer hold more generally whenever their independent-shore hypotheses hold.

These physical invoices are invertible without a root label. One has H·f=s−7>0 for s=9,10,11 (K_B·f=−s). Thus an *unoriented* axis plus H recovers which orientation has the colliding endpoint on A. On A, H is identically −e_x. Then H−K_B+d_x gives b_1+b_2 including the two common positives. If another decomposition into two genuine 226s existed, their positive pair would be the same: the two +2 positions force it. Their 24-negative sets split the same d-element private sides, so the two half-distances from a new mother to the two original ones sum to d≤13<22. The same-positive minimum eleven rules this out unless the decomposition is the original one. Finally c_i=b_i−f. Each actual pair (unoriented f,H) is used at most once for the entire graph, across p and both wings.

At s=9 on L the invoice is genuine 337 and H(p)=1: k=2, d=11 and norm 37. A charge-three norm-37 field cannot have a positive double (station subtraction gives charge two of norm at most 20<22), or a negative double (addition gives charge four of norm 44 at most, impossible for a double since the translate has a positive coordinate; a value below −2 lowers the norm still further). In fact the same conclusion holds at d=11 even outside L. At s=10,k=2 repeated occupancy has d=11 as above and pays a charge-four field of norm 46 with H(p)=3−k=1. The unique positive uses its entire excess over mass 44, so this is genuine 446. At s=10,k=3 on L the norm-46 receipt need not be genuine 446; at s=11 the charge-five receipt of norm 59 is also not assumed unit.

There is an additional fixed-invoice inverse at s=9 on L. Write X=b_1−b_2 as an unoriented independent 022 axis. By the [no016/no230 unique short pair theorem](https://github.com/mxym/math/commit/1e79cdf1e13a1f1e1ab169d50398f2e365fbb601) it determines its unique same-positive 226 pair and its positives. Given H, choosing x recovers K_B=H−b_1−b_2+d_x. Switching x to the other positive p would change the value at x from zero to −3, impossible for the height field of an 018 (its exterior height is at most three). The [global height-field injectivity theorem](https://github.com/mxym/math/commit/6c86bba68b6743e59d319ca933a56cdb36c8dc16) then recovers the oriented f from K_B. Thus a fixed (H,X) is also used at most once, **not** a claim that H or X alone is globally unrepeated in this application. On any fixed f the known X and its original mother pair determine which common positive is on A or B (the other is exterior) and the two source edges. Do not add invoices with the same label as disjoint inventories.

## Counting the axes

* At s=9 use the [height and 335 transfer facts](https://github.com/mxym/math/commit/459eba379d8986fe7e0fccf90afba0e0f6a32641). Without height three there are 54 eligible height-one and 18 eligible height-two stations p, allowing at most 8 and 2·7 endpoint incidences respectively. With height three at u, x,y must neighbor u, hence at most three candidate x. At k=1, p must itself be among the three height-one neighbors of u. At k=2 there are at most fifteen p. Thus 3·3+15·6=99.
* At s=10 use the [edgelessness, heights and marked inverse](https://github.com/mxym/math/commit/b442ae4421731ce22e8054bc00423ae53fa1811c): a used axis has (9−t,40+3t,30−3t,t) outside stations of heights 0..3 with t≤4, k=3 permits at most four actual sources at p, and k=0 would give a genuine 228. The other three populations have endpoint caps 10,9,16. This gives 930−27t, or 840−17t without genuine 228.
* At s=11 on L+226 any genuine 022 is independent on each shore: a positive edge ij produces the charge-two norm-30 field d_i+d_j−f, which is genuine (a positive double corrects to charge one below 21; a negative double corrects to charge three of norm at most 33 but a positive coordinate). Genuine 230 is absent. At repeated endpoints on L all b_i form a same-positive shortest clique. As in the [endpoint classification](https://github.com/mxym/math/commit/23542007706af229de7b33a22f3c76e86ba1e11d), such a clique has at most three fields: a zero-cap mother is alone, at most one two-cap mother exists, and at most one one-cap mother at each of the two zero caps belongs. Combine this with (1), giving per p limits 11,10,9,16,21,18 for heights 0..5. If the axis has any single-common-positive source then W=b+K_B has charge four of norm 62 (use b·K_B=−15). Off A,B its values are 1−h+[p]−[R]. A value ≤−4 would station-translate to charge five of norm at most 45<55. Thus all exterior heights are at most four except possibly p of height five. Enumerating nonnegative integer n_0,...,n_5 with n_5≤1, sum n_i=77, sum i n_i=110, sum C(i,2)n_i=44 gives maximum 825 for the above weighted sum (if the axis has no such source, zero suffices). The same-positive 022 theorem cited above allows at most one further two-common-positive pair. No actual graph attaining a cap or the census optimizer is claimed.

Run `python3 -IB verify.py` for all local moment expansions, endpoint inequalities, transfer energies, and the complete exterior census optimization.
