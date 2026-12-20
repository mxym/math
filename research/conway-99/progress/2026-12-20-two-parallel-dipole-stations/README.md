# What one genuine third-wing prism forces on the two high wings

Zhang, Yongxian · 2026-12-20

Assume two parallel six-grid triangles in the same nine-point rook grid H. Their exterior wings X and Y each consist of five complete triangular prisms. The remaining wing Z is partitioned into components of its cubic graph. Suppose one such component D is a triangular prism on six stations. This assumption is weaker than requiring that the contracted third wing has four components. There is **no claim here that all wings with a prism are impossible.**

## A common six-station system

Each of the 60 high-wing sites has precisely one neighbour in D, by the constant-component contact lemma (a component on two contracted triangles contributes one). Every station has exactly one neighbour per exterior high prism. Thus every X or Y prism can be labelled by D itself; the two labellings are bijections, not graph isomorphisms. Write C for the intrinsic D adjacency, L_i and L'_j for the intrinsic X_i and Y_j prism graphs transported to these labels. Let P_ij(s,t)=1 exactly when the points of X_i and Y_j labelled s,t are adjacent. It is a permutation matrix.

Compare X_i(s) with station t. Their required number of common neighbours is 2−[s=t]. None is in H: their unique grid neighbours are in different parallel rows. The X and Z contributions are exactly L_i(s,t) and C(s,t). Distinct X prisms and distinct Z components provide no internal edges between them. The Y contributions count precisely P_ij(s,t) over j. Exchanging X and Y gives the second identity:
```
sum_j P_ij   = 2J−I−C−L_i ,
sum_i P_ij^T = 2J−I−C−L'_j .
```
Write O_i=J−I−L_i and O'_j analogously. Each O is a Hamilton six-cycle whose three opposite pairs are the three physical colours. Hence each right side is J−C+O, and summing the symmetric identities implies sum_i O_i=sum_j O'_j. For each directed C-edge s→t, the P entries using it form a perfect matching between the X and Y prism indices on which the corresponding O contains the {s,t} edge.

A station s of true colour h has 1/2/2 contacts to the three colours across each of the two high wings (h occurs once). Each individual high prism has a map q: six stations → three colours with every fibre of size two. There are 90 such maps; precisely 3,324 multisets of five maps meet the station 1/2/2 constraints on one wing (fixed station and colour labels). Given q there are four ways to form the two triangular faces, up to swapping them, and therefore four candidate O cycles. Equivalently, for D labelled by three unordered pairs of its true colours, the four choices of D faces exhaust C.

A further sign-free form: let Q_i be the 3×6 incidence of q_i and define Q'_j similarly. The two antipodes of a given colour in O_i have disjoint neighbourhoods covering the other four stations, i.e. Q_i O_i = J−Q_i. Multiplying the row identity gives
```
sum_j Q_i P_ij = J + Q_i O_D,       O_D=J−I−C .
```
For a single target prism the three-colour partition Q_i P_ij has block counts N_ij with Q'_j; hence at most eight possibilities independent of intrinsic orientations. There is the same equation with X and Y exchanged. This is a relaxation of the six-station test, not an equivalence to the full graph condition.

## An integer cap cover that does not lift to a single prism in Z

The adjacent pure-Python replay fixes the exact two directed encodings of **one** unsigned 15×15 colour-pair table N; the SHA-256 digests of its 225 row-major ASCII digits are `3eda27956d7a4daf9d4895d2f7b9ae930d0bb76f57487a33a363bcaa70d260bd` and `eeebceff67cc7930cef3fc86403d83ab339f3b625e57bb28d147e724b50da4be`. The second is the first transposed and then reordered in its row prisms as (0,2,4,3,1), in its column prisms as (1,3,0,4,2), with physical colours unchanged (all labels start at 0). The table has binary rank four and 20 of the 25 matchings split a vertical pair. These two encodings are **not** two inequivalent physical cases.

In either orientation there are 150 admissible joint colour words (u,v) and 170 choices including their cap permutation. The script includes a positive integral control: 30 explicit columns of the 170 realize all 543 ordinary cap equations, exactly. For the six points of D take two (not necessarily distinct) words of each true colour. In each of the 10 high prisms, each of the three assigned colours must occur precisely twice. A 30-digit base-eight histogram/complement join enumerates all 1,455 resulting multisets in each orientation. There is no binary-rank subcase, supplementary star filter or sign guess in this count.

For each multiset try all four D face choices. A high prism's chart is one of the four cycles given by its three colour pairs. For a trial chart in X_i enumerate the six-point permutations to each Y_j with the prescribed N_ij colour contingency. On each C-edge used by a permutation, that edge must belong to the source chart and to at least one still allowed target chart. Test the exact 36-entry row sum J−C+O_i by subtracting one of the five permutation matrices at a time. Apply the same procedure to Y_j (using transposed N), discarding only chart choices with no possible row. If necessary intersect the possible sums of one cycle per prism on the two sides. Actual configurations would survive each of these necessary tests. All 1,455 templates fail. Therefore this physical table cannot occur when Z has even one complete prism component, despite its integer solution to the ordinary cap marginals.

The program checks both table orientations. It also feeds the row/column test a synthetic ten-prism chart with a genuine simultaneous 25-permutation witness: keep every transported intrinsic graph equal to C, and use the identity once and each of the two oriented six-cycle shifts twice in each row and column. This checks the six-station test has a positive case; the synthetic fixture is **not** presented as a solution to all Conway colour quotas or to the graph.

Reproduce with Python 3 by running the adjacent `.py`, no external modules or inputs. The two printed summaries are `0 170 150 1455 no dipole` and `1 170 150 1455 no dipole`.
