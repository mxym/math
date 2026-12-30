# A common-blind deletion theorem for three different edged shells

Zhang, Yongxian

Use the retained, independent four-root Q0 bank on L+226 as in the [physical 034 capacity theorem](https://github.com/mxym/math/commit/543fd3a99ddd25b86534b5d19c38a06780961715). The same numerical bound of five unmarked pairs or six marked sources applies at an arbitrary base halfnorm s in {14,15,16,17} if we also fix a subset of 17-s blind exterior vertices required to be negative in both mothers. This is not a uniform cap of six without fixing the subset.

For a fixed unoriented actual axis f use one orientation A,B and let D be its full blind set (no neighbors in either shore). A particular decomposition i has d_i=|R_i intersect D| common blind negatives, where |R_i|=26-s. Fix C contained in each R_i intersect D with |C|=17-s. Removing C leaves nine exterior sites in each row. In the transverse distance r=30-s-|P_i intersect P_j|-|Q_i intersect Q_j|-|R_i intersect R_j|, the residual constant becomes exactly 13. The transverse half-distance is at least nine on L as in the original Q0 paper, and now is at most 13. Thus the independent-shore reciprocal-hit argument applies: the marked endpoints are height one and none is deleted; two different rows require at least three overlap units in addition to C. Hence r=9 or 10, and the common roots cannot include an entire positive pair. All forest, triangle-free and simultaneous-double restrictions used in the 034 proof hold literally.

At a six-star, C does not meet N(x) or any N(y_j): the chosen pole or its leaf in its own row has only its marked partner as a negative neighbor, while C consists of different common negatives. Hence the seven remaining sites of each row really are far. C sees none of the support roots a,b. Thus all parent-label counts at Y union {a,b}, including the 42-2M versus 37-M contradiction, are unchanged. This verifies the part of the 034 proof that is not simply an intersection inequality. Double-counting C yields, separately for unmarked or marked Q0 occurrences on the fixed axis,
~~~
   sum_i binom(d_i,17-s) <= (5 or 6) binom(|D|,17-s).
~~~
Terms with d_i<17-s cost zero; they are not ruled out. If e edges occur on each shore, j=e(R_i minus the marked edge endpoints), the Q0 identity sum_{R'} k=13-e-j gives
~~~
 d_i-(17-s)=e+j-6+sum_{v in R', k(v)>=1}(k(v)-1).
~~~
Here k is the common number of neighbors in either shore. In particular e+j>=6 always suffices for a positive payment. Distinct flags are counted with their actual multiplicities, not extra per orientation.

## How many blind sites may the row omit?

This part uses only the height transfer Z=b+2*1+D_B+3f, q=s-16, squared norm n=2s²-47s+362-14e from the [30/6 paper](https://github.com/mxym/math/commit/f20f8f129830911d4752598d297f38ac26e38f38). At every omitted blind x in D minus R_i, Z(x)=2. Select any t such vertices, with e_T induced edges. The translate V=Z-D_T has charge q-t and norm n-(7+4q)t+2t²-14e_T. At each selected vertex V=-1+its degree in T. For q<=0 and t>=1 the coordinate sum of V is 11(t-q); furthermore sum_v V(v)(V(v)-1) is at least twice the number of isolated vertices in T, hence >=2(t-2e_T). Thus
~~~
 n >= (20+4q)t-2t²-11q+10e_T.
~~~
If equality holds with the edge-free lower expression, then e_T=0 and all other sites must be 0 or 1. Any further omitted blind has V=2+its neighbors in T, already impossible. This proves upper bounds 3,2,2 on omitted blind sites in the three layers (s,e)=(14,4),(15,5),(16,6), respectively (at 15/5 or 16/6, three omissions contradict the strict bound; at 14/4 any three attain equality).

In particular at **16/6** every source has d_i>=max(1,|D|-2). With D empty there are none. Otherwise the common-blind deletion theorem gives the actual whole-axis caps
~~~
 unmarked <= floor(5|D|/max(1,|D|-2)) <=15,
 marked   <= floor(6|D|/max(1,|D|-2)) <=18.
~~~
This is not a cap on the entire norm-32 shell. At any d_i below the marking threshold in the other layers the stated binomial bound is still correct, but does not count that occurrence. Reproduce the numerical layer checks with python3 -IB verify.py.
