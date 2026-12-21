# Twenty of 32 exchange-twelve 127 cores excluded

Zhang, Yongxian

**Update:** five more coupled-mask certificates passed the independent replay. [Second tranche and remaining IDs](second-tranche.md): the exact total is now 20/32. The first fifteen are described below.

Use the identical rank-free setting, zero-based public core IDs, and original 19-cell generator of the [first-stage construction](outer-mask-rows.md). The first projection closed the 11 IDs 0,1,2,3,6,7,9,13,15,19,24. The following stronger proper relaxation closes four more: 4,5,8,14. Thus the total is **15/32**, with **17** cores not excluded here: 10,11,12,16,17,18,20,21,22,23,25,26,27,28,29,30,31. In particular 10,11,12 are feasible in the strengthened *fractional system*, not known to be realizable. This does not rule out all same-positive unit127 difference norm24 and does not quantify the graph-wide 127 population by itself.

## Outer edge rows and congestion

Index each **unpruned** exterior mask by a. It has exterior cell type t_a, old singleton neighbor set S_a, and external neighbor vector d_a. Write x_a for the number of actual sites with that mask, and E_ab=E_ba for aggregate directed neighbor incidences from class a to b (as usual E_aa counts both directions of within-class edges). An edge between two outer sites is impossible if their masks intersect in at least two singleton sites, since adjacent sites have only one common neighbor. Also, if either row demands zero neighbors of the other mask's type then E_ab=0. Use an edge variable only for the remaining pairs a≤b.

For each a and exterior type t, require Σ_(b:type t_b=t) E_ab=d_a(t)x_a. For each old singleton i, set q_a(i)=2−[i∈S_a]−|N_old(i)∩S_a|. This is the required number of common neighbors of the outside site and i *outside the core*. Thus Σ_(b:i∈S_b) E_ab=q_a(i)x_a. These 19 rows per source mask are homogeneous.

For each source a and each two distinct old singletons i,j, require Σ_(b:{i,j}⊆S_b) E_ab≤x_a. Indeed two distinct neighbors of one site v, whose masks both contain i,j, would have the three distinct common neighbors i,j,v. Count these neighbor incidences once per physical center also when a=b, using its ordered E_aa. This congestion row is included only if there is a permitted edge variable in its sum.

The verifier uses the original 270 population and two-walk rows, the 19 additional equality rows per mask, and then the congestion inequalities, generated in the fixed order induced by the edge loops. A certificate uses integer coefficients y on equality rows and nonnegative integer z on inequalities (written as congestion sum minus x_a≤0). Its column score is nonnegative on every unpruned population or allowed edge column, while the required score is at most y·rhs<0. No graph, rank, or integrality assumption beyond the original subcase is used to certify infeasibility of these particular LPs.

## Portable replay

Run both commands with Python 3 (standard library only):

```sh
python3 -B verify_127_outer_mask.py
python3 -B verify_127_coupled_mask.py
```

The supplied core generator is the unchanged [published script](../../unpublished-neighbor-sieve/shared-norm-18/u127_same_positive_matching.py). The compressed payload in `q127_coupled_cert.py` contains only exact sparse integer multipliers. Every certificate is tested on the original, unpruned allowed columns. A fresh complete replay verified all fifteen inequalities, including the deliberately retained moving-shore and empty masks mentioned in the first-stage note.

| Core | Masks | All columns | Congestion rows | Minimum frequency score | Minimum edge score | RHS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 174 | 13,577 | 12,427 | 642 | 0 | −1,490 |
| 5 | 176 | 13,896 | 12,566 | 539 | 0 | −2,309 |
| 8 | 198 | 17,468 | 14,902 | 16 | 0 | −8,948 |
| 14 | 203 | 18,273 | 15,257 | 1,042 | 0 | −4,450 |
