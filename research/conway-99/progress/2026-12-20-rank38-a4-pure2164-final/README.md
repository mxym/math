# The remaining internal-edge cases of the A4 pure profile 2164

Zhang, Yongxian.

Scope: the single pure invisible line in the rank-38, three-edge-connected A4 (24) + B13, B26, or B27 (12) branch. As in the [zero-edge chart](https://github.com/mxym/math/commit/5fb4d9823c7466fbbb753e1d80b3b7b2e90a496f), y has disjoint plus/minus shores of six far points. Denote by e the number of edges on either shore (these two counts coincide). An opposite-shore degree is one plus that point's own-shore degree; small-site plus/minus contact loads agree pointwise. Previously e>=3 and e=0 were excluded. Here we treat e=1,2. These chart tests do not address mixed invisible directions.

## Common quotient equations
Let S be the Gram on the old 39 for M=3I-A+4J (over F7); write D for its far column block. Eliminate a nonsingular principal submatrix of rank 30. The residual system is [[0,H^t],[H,K]], up to redundant zero rows/columns. Each physical six-word gives its own current row H_i and its old Schur base q_ij, with K_ij=q_ij+3[i=j]-A_ij. The full set of current rows spans 4 and the ambient total rank is exactly 38, so K|ker H^t vanishes identically; this also holds on *every* partial set's current relations. This is the concrete form of saturation: the remaining block has rank 2 rank(H) plus the rank of its restriction to the current kernel.

Enumerate the 37 physical positive four-word sets in the existing atlas. For each, choose e internal edges among pairs not already over common-neighbour capacity, then every compatible physical small pair for each of the six sites. Enforce single/pair capacities, the old and the already known far common-neighbour bound, and K vanishing on the kernel in every prefix. There is no graph-automorphism restriction. The result is a list of positive assignments, not a list of graphs.

### Full-current positive assignments
Choose four positive sites P whose current rows form a basis. For any other specified site i write H_i=c_i H_P and d_i=K_{P,i}. Then for any two candidates i,j the required equality is
```
K_ij = c_i d_j + c_j d_i - c_i K_PP c_j^t.
```
This follows by applying the kernel identity to the two relations e_i-c_i e_P, e_j-c_j e_P. For each proposed negative physical word the possible edges to the six positive sites are among the masks of size 1 through 1+e, and are further limited by the known common-neighbour budget with each positive site. The mask supplies d_j. The diagonal and the two nonbasis positive rows give three independent-format necessary tests (no probabilistic independence is assumed). This generates all permitted negative candidates with their cross masks. For each of the 37 negative four-word sextets, attempt to choose one permitted physical site of every word. The equation just displayed now gives the *unique* putative negative-negative edge modulo 7, which must be 0 or 1. Impose the exact signed row and column degrees, equal small-site contact loads, old small/mixed capacities, and common-neighbour upper bounds. All choices are finite and complete.

### Lower-current positive assignments
Do not discard a shore of current rank 3. Independently generate the complete negative six-site list by the same one-shore program, then pair every rank-deficient positive with every negative of the same 12-entry small-site load. Check small-pair caps. Write the unassigned cross edges as 36 variables x_ij. Both within-shore graphs and the 12 current rows are now fixed. For every pair u,v from a basis of ker H^t, impose
```
sum_ij (u_i v_(6+j)+u_(6+j) v_i) x_ij = u^t K0 v (mod 7),
```
where K0 uses no cross edges, plus all 12 prescribed cross degrees and zero entries forced by old common neighbours. Exact RREF first discards inconsistent systems; enumerate 0/1 values of all free entries and reconstruct pivot entries, rejecting any not 0 or 1. No solution is excluded by a timeout or a heuristic. The verifier checks each input file's 37 completed domain lines, the terminal rank histogram and the actual number of rows before accepting the coverage.

## Replay
Use Python 3 + NumPy, a C++17 compiler; no external SAT/LP solver. All generators and old-word inputs are included. Run from this directory:
```sh
set -eu
g++ -O3 -std=c++17 puretpat.cpp -o types
./types 100000 1 19 21 < global4-2164.in > pat2164.tbl
g++ -O3 -std=c++17 ygramE.cpp -o single
g++ -O3 -std=c++17 yglueE.cpp -o full
g++ -O3 -std=c++17 ydef.cpp -o deficient
for j in 13 26 27; do
  OPENBLAS_NUM_THREADS=1 python3 ygram.py "$j"
  for e in 1 2; do
    for sign in 19 21; do
      ./single "ygram-$j.in" "$sign" "$e" 37 > "s-$j-$sign-$e"
    done
    ./full "ygram-$j.in" "s-$j-19-$e"
    ./deficient "ygram-$j.in" "s-$j-19-$e" "s-$j-21-$e"
  done
done
```

## Reproduction counts
See the completed receipts in the companion results table. In the older e=0 directory, an independent bordered 10x10 Schur-matrix implementation was also run against every positive assignment for each of the three orientations, and reproduced exactly 29680/31866/32428 single-site passes with zero complete negative four-word sets.
