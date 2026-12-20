# Short signed fields on mixed A4+12 triangle charts (Seidel rank 38)

Zhang, Yongxian.

The label B13/f971, for example, refers to the small 12-component orientation B13 and the four base-7 digits of f=971 in the harmonic coordinates of the 24-component A4. These are the **single mixed lost** charts of the [earlier atlas](https://github.com/mxym/math/commit/ade5851ee74f3e34525d3fb0c3f4d095e4396dc5). This test is specific to the stated hypothetical triangle shells. An excluded orbit is not a general nonexistence proof.

## Why the signed points are forced

Number the three triangle roots first, the A4 sites 3..26 and the small-component sites 27..38. On the other 60 sites every contact word uses four big and two small sites, two of each root colour overall. For a fixed mixed f, every physical word satisfies the indicated big charge plus small charge equal to zero in F7. The pair caps Q follow from the strong-regularity matrix equation A²=12I−A+2J, after subtracting shared neighbours in the old 39. The generator lists all such six-words, rejecting only violated existing common-neighbour caps; no action on the 60 sites or graph symmetry is required.

The small integer inputs z are indexed by chart and supported on the 36 old sites (zero elsewhere). The generator checks sum z=0. Put h=(3I−A)z/7. Its old 39 coordinates are known; its value on a far word w is -sum(z_i, i in w)/7. The program checks integrality at **every** possible word, not just at the eventual 60. On the zero-sum subspace the matrix equation gives Ah=−4h and ||h||²=zᵀ(3I−A)z/7. The supplied 26-norm cases have exactly eight +1 and eight −1 coordinates on the old 39, no non-unit values, and only 0,1,−1 on possible far words. Hence exactly five positive and five negative physical far vertices remain. The 24-norm cases have six of each on the old 39 and six of each remaining.

If h has m unit vertices on each shore, then e, the number of same-sign edges, is equal on both shores: the number of edges to the opposite sign at a support vertex is 4 plus its same-sign degree. For a zero vertex z let a_z be its (equal) numbers of positive and negative neighbours, and put W equal to the sum of binom(d_i,2) over all signed vertices' same-sign degrees. Then
```
W + sum_zero binom(a_z - 1,2) = m² - 19m + 99 - 5e.
```
Here binom(-1,2)=1. Indeed for the positive support indicator s, sum As=14m and sum (As)²=12m+2m²−2e. On the negative shore As=4+d_i, on the positive shore As=d_i, and sum_zero a_z=10m−4e. Subtracting these contributions gives the stated identity. A zero vertex already seeing three of either sign costs at least one in the left hand side. The exact old witnesses are printed by fields.py. There are no same-sign edges solely among old signed vertices for the charts here.

## Exhaustive computation

At each old site i the number of incident positive far words minus the number of incident negative far words is fixed, d_i=−((4I+A_old)h_old)_i. Independently enumerate the five actual vertices on each sign: each load must be at least max(0,±d_i). Reuse between the two 36-coordinate load vectors is possible only for a common surplus vector u≥0, with loads max(0,d)+u and max(0,−d)+u. Counts in the results table refer to labelled word subsets, not distinct graphs. Within a shore the recursion branches on the first present word from the least-slack unsatisfied old site; earlier alternatives are removed for that branch, so that no physical subset is lost or counted repeatedly. Forced all-remaining incidences and pair upper bounds are exact counting restrictions. The common surplus has fixed total at most ten in the five listed charts, so its sorted base-37 encoding fits unsigned 64 bits and is injective.

Use M=3I−A+4J in F7. The old 39×39 block has rank 30. For a physical site x let H_x be its current on the old radical and q_xy its Schur base after eliminating a nonsingular old principal block. In the one-lost mixed chart, the current space has dimension 4. Therefore at total rank 38 the symmetric residual K_xy=q_xy+3[x=y]−A_xy vanishes bilinearly on ker(Hᵀ), including its restriction to every partial list of actual sites. This follows by choosing a basis for the old radical and current image: the completion rank is 30+2 rank(H)+rank(K restricted to ker(Hᵀ)). The four-dimensional ambient current space and order-30 old rank are checked from the word bank. The prior double-loss theorem, not an assumption that every candidate word is present, supplies actual current rank four.

For each one-sided five-set enumerate every internal graph. Apply the bound on e, known old two-hop budgets, and the radical restriction on the five rows. In the full-current positive case choose four independent positive sites P. For any site i define H_i=c_i H_P and d_i=K_{P,i}. On every actual pair,
```
K_ij = c_i d_j + c_j d_i − c_i K_PP c_jᵀ .
```
For each negative site try every 0/1 link to these four. The diagonal equation is necessary and the fifth positive link is uniquely resolved from the identity. Discard nonbinary edges, violated common-neighbour bounds and impossible degrees. For a negative five-set with the same u, try every allowed mask on each word. Their mutual negative edges are uniquely determined by the same identity; all must be binary and satisfy the signed degree equations. The true induced graph is never discarded on a heuristic budget.

If the positive currents have lower rank, test every compatible pair of five-sets by a distinct construction. The at most 45 undetermined undirected links are binary variables. Rooted capacities and signed degrees force some of them; fix only the forced values. Every pair of vectors in a basis of the ten-site current kernel gives a linear equation over F7, as do the ten signed degree equations. Reduce these equations and enumerate every binary assignment to all free columns, retaining a branch only when every determined column is also binary. A positive current-rank deficiency is not grounds for exclusion. All exclusions reported by the present five-site table already occur before any quota for the fifty neutral far sites is used.

## Reproduction

Use Python 3 + NumPy and C++17. Run in a working copy of this directory (the generated word bank and the two lists can occupy tens of megabytes; no SAT or LP solver or network access is used). For the B13/f971 entry:
```sh
set -eu
g++ -O3 -std=c++17 five_shores.cpp -o shores
g++ -O3 -std=c++17 five_join.cpp -o join
j=13; f=971; p=$j-$f
OPENBLAS_NUM_THREADS=1 python3 mixedGram.py "$j" "$f" "mixed$p.in"
OPENBLAS_NUM_THREADS=1 python3 fields.py "$j" "$f"
./shores "supp$p.in" 1 5 13 > "plus$p"
./shores "supp$p.in" -1 5 13 > "minus$p"
./join "mixed$p.in" "supp$p.in" "plus$p" "minus$p" 0
```
The zero after the lists disables the internal join budget. Optional following integers give a half-open range in the sorted surplus groups, useful for independent partitioned replay. The marker stop=0 and complete group range are required. Do not infer an exclusion from a budget or an unfinished run. See results.md for the actually completed charts; merely having an input z in short-z.json makes no assertion about that chart.

For the complete batch, substitute each of (13,49), (13,824), (13,971), (27,147), (27,440) in those same commands. The input shifts in this package are only those five. The exact unfiltered histogram dot product can also be reproduced directly from the generated lists by summing n_plus(u)*n_minus(u) across u; it is informational, not a premise in the join.

