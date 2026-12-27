# Nineteen marked boards on the entire distinct-remote four-arm sector

Zhang, Yongxian. Consider the selected rank-42 E212/r7 negative-center t=4, m=4 case with **no repeated R**. With notation as in [the single-arm theorem](https://github.com/mxym/math/commit/dfa41d900b809ce218ed1ae0da3fa84dbcfee701), put S(C_i)={p,U_i,R_i} and S(F_i)={z,a_i,b_i}, where s(z)=s(a_i)=+1 and s(b_i)=0. Write ν_i=1 if b_i is matched to z, and 0 if b_i is matched to a_i in S(F_i). All four private pairs are disjoint in both families. We show at least two ν_i are 1, and the *entire induced marked subgraph* on the thirteen sites z,a_1,…,a_4,b_1,…,b_4,F_1,…,F_4 has at most **19** possibilities modulo simultaneous relabeling of the four arms (one at two phases, eight at three, ten at four). These are necessary diagrams, not graph completions; other sites and the one-repeat sector are separate.

### Transfer of actual cross-edge counts
For i≠j, let c_ij be the number of edges between the private C-pairs {U_i,R_i},{U_j,R_j}. Internal to each private C-pair there is no edge; the U's are independent as distinct local points matched to different C's. Let b_ij=[b_i~b_j] and x_ij=[b_i~a_j] for i≠j. Then
```
c_ij = b_ij + x_ij + x_ji − (2−ν_i−ν_j) ≥ 0.
```
Indeed |S(C_i)^t A_X S(C_j)| counts the two p–U edges across the triples besides c_ij. The matched quantity S(F_i)^t A_X S(F_j) is the displayed three possible private edges plus ν_i+ν_j; the positive sites are independent. These equalities use the [paired physical adjacency sandwich](https://github.com/mxym/math/commit/dfd01a4649180c373529e26c86bdbeefd6eb6cf0); they do not postulate an automorphism of the whole graph.

The neutral b_i already sees exactly one of z,a_i. A neutral site sees at most two s-positive sites: if it sees B, it sees B+2 negatives, each incident to ≥2 positives, but its two-step budget to all six positives is only 12−B. Hence each row of x has at most one 1 (the sixth positive outside this board can only further reduce the capacity). Put k=Σν_i. Summing over the six arm pairs gives 12−3k≤e({b_i})+Σx_ij. The first term is at most four: a five-edge graph on four vertices contains a pair of adjacent points with two common neighbors. The second is at most four. Thus **k≥2**, without enumeration.

### Complete thirteen-site board calculation
Normalize the first k indices to have ν=1. For each i choose no x arrow or exactly one target j≠i (four choices). The six b_ij choose a simple graph on four vertices. The other edges of the thirteen-site board are fixed: F_i meets z,a_i,b_i and no other displayed physical sites, the F's are independent, and z,a_i are independent. Place the b_i matched edge according to ν_i. Discard a negative c_ij or a pair of board vertices with more than 2−A_ij common neighbors. Enumerate every block-preserving permutation of the arm labels and use its least ordered arrow tuple and b-edge mask as canonical representative. This proves:

| k | labeled templates retained | orbits | total c=Σc_ij over retained labeled boards |
|---|---:|---:|---|
| 2 | 2 | 1 | 0 only (2) |
| 3 | 48 | 8 | 0 (6), 1 (24), 2 (18) |
| 4 | 108 | 10 | 0 (1), 1 (12), 2 (42), 3 (44), 4 (9) |

In particular at k=2 the **eight distinct U_i,R_i form an actual independent set**. In labels 0,1,2,3 with k=2 the extra b_i→a_j targets are (2,3,3,2), and the b-edges are (0,3),(1,2). At k=3 there is exactly one b-edge; at k=4 none. A pruned thirteen-site graph or a nonnegative c_ij is only a necessary condition. No counting of unmarked graphs or physical realizations is implied.

Run `python3 -I -B verify.py` (standard library only). The output includes every canonical representative and its phase; bit positions are the lexicographic pairs of 0,…,3.