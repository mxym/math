# Opposite two-cap 226s: common far negatives, a two-sided inverse, and a genuine 125 at overlap six

Zhang, Yongxian

Let a physical square in a hypothetical strongly regular (99,14,1,2) graph have opposite pairs P={p,q}, H={h,z}. Take genuine 226 fields b,d on the two different positive diagonals, **both** of type c=2 (both caps negative). Write X,Y for their respective ten far negatives lying in the shared set T of the [square-reservoir theorem](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a). Then **1≤r=|X∩Y|=b·d≤6**. The same field-pair gives two distinct, genuinely unit, independent-positive charge-two fields at norm 46−2r, with a marked pair in each positive shore. For each marked receipt the inverse is unique globally. At the largest overlap r=6 there is also an explicit cost-25 charge-one field: it is a **genuine 125 if ordinary 016 is absent**, with a four-zone and far-site population described below. The theorem does not assume the graph has two sources on each diagonal; it does not yet forbid that configuration.

## Exact shared-negative capacity

Write L for the four triangle partners of the square sides, V_v for the ten sites meeting the square only in v and not in L, and W for the 51 sites adjacent to no corner. The preceding cited theorem shows L is independent, T⊂W avoids all four leaves, |T|≤19, and the full negative set of b consists of H,L, four tips in each of V_p,V_q and X⊂T. The d negative set has the reverse description with P,L,four tips in each of V_h,V_z and Y⊂T. Tips on the hats' side are all zero, and each t in T has two neighbors in each V_v, none on the square or L, hence six in W. In a 226 every negative far from both positives is isolated in the negative shore, since its negative degree equals its number of positive neighbors. Thus all 14 neighbors of a **common** far negative belong to the common zero set of both fields. The dot product has four opposed square sites contributing −4 and four common leaves contributing +4, so is r. Ten plus ten sites in at most 19 give r≥1.

Within each V_v there are exactly six common zero tips; in W exactly 51−|X∪Y|=31+r sites are common zero. Each of the r vertices of R=X∩Y sends two incidences per zone (four zones) and six to W. Let F(n,m) be the minimum of Σbinom(j_i,2) over n nonnegative integers summing to m; it is attained by balanced counts. Common-neighbor witnesses for two sites in R in different zones are disjoint, and each pair of sites in R has exactly two common neighbors since R is independent. Hence
~~~
4 F(6,2r)+F(31+r,6r) ≤ 2 binom(r,2).
~~~
For r=7,8,9,10 the two sides are respectively (44,42),(65,56),(86,72),(115,90). This excludes all four without any palette, rank, or field-count assumption.

## Two marked independent-positive receipts and inverse

Put D_P=d_p+d_q, where d_v=(3I−Adj)e_v; its norm is 50. Set V=D_P−b+d. The products D_P·b=22 and D_P·d=−6 give V charge two and norm 46−2r. Its complete values are:
~~~
P:+1; H:0; L:−1;
in V_p,V_q: 0 on b's four negative tips per zone, −1 on the other six;
in V_h,V_z: −1 on d's four negative tips per zone, zero on the other six;
in W: +1 on X outside Y, −1 on Y outside X, 0 elsewhere.
~~~
Thus the positive shore (size 12−r) is independent: P is a nonedge, T avoids it, and X is an independent set of far b-negatives. With the two diagonals exchanged one obtains V′=D_H−d+b; the sum is D_P+D_H and the positive shores are disjoint. From V and a marked unordered positive pair P one recovers its two physical common neighbors H and the entire square frame. The signed tip positions and private X,Y are determined. The only possibly unknown negatives are the r common points R in both fields. If there were two choices they would give b fields with the same complete positive pair P at half-distance ≤r≤6, impossible for distinct mothers by the [minimum eleven theorem](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6). This proves inverse uniqueness. If C_r is the total number of unordered opposite-diagonal c2 pairs at overlap r and U_ind(2,n) denotes the genuine charge-two fields at norm n with independent positive shore, then
~~~
2 C_r ≤ binom(12−r,2) U_ind(2,46−2r),     1≤r≤6.
~~~
The factor two counts the two distinct marked receipts of the same unordered pair. At r=6 it is 2C6≤15·U_ind(2,34). Fields of different norms are not interchangeable, and unmarked receipts are not claimed unique.

## The overlap-six 125

For r=6 put Q=P∪H and J=1+D_R+2(b+d)−D_Q. Its charge is one. To check its norm, in the ordered basis (1,D_R,b+d,D_Q) the Gram matrix is
~~~
 99   −66   −44  −44
−66   198   −36   48
−44   −36    64   32
−44    48    32   60.
~~~
Here R is an independent six-set and sees no square corner. A six-point sum has norm 2·6²+21·6=198; each station field in R has product −6 with b+d. The result is squared norm 25. A negative double would give charge-two norm at most 24 by adding its station field; at −2 this is exactly the empty (2,24) shell and below −2 the norm is below the absolute mass 22. A positive double gives a neutral norm 16 on subtracting its station field and is forbidden if ordinary 016 is absent; a value ≥3 would give a neutral norm at most 2, not a nonzero field or a station field of norm 25. Thus J is truly unit under the stated hypothesis.

In that case J is zero on R,Q and the sixteen singly negative tips, −1 on L and the eight private far sites X△Y. Indeed neither a singly negative tip nor a private far negative can meet R, all its sites being far isolated in the relevant field. On the 24 common zero tips J=2−deg_R; on the 37 remaining W sites J=1−deg_R. At fixed V_v the six eligible tips take a total of 12 incidences, and have degrees 1,2,3, with equal numbers of degrees one and three. Let a count degree-three tips across the four zones. The 37 far common zeros take 36 incidences with degrees 0,1,2; if b_2 have degree two, exactly 1+b_2 have degree zero. Since the r=6 independent sites of R supply exactly 30 common-neighbor witnesses, (24+a)+b_2=30. Thus a+b_2=6, and the displayed populations account for exactly seven positive and eighteen negative sites. No injectivity of the **unmarked 125** receipt is presumed.

Run `python3 -B verify.py` for the exact finite arithmetic. These statements concern opposite two-cap fields; they do not apply to all pairs sharing a positive.
