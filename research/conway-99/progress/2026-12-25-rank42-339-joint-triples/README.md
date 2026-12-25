# Which actual 339s can pay both mixed angle eight and equitable intersection three?

Zhang, Yongxian

Assume exactly the rank-42 no-Fano, determinant-49, N=G333=412, (M,S)=(0,1), selected {026,228,230} face of the [sector transfer theorem](https://github.com/mxym/math/commit/e7decc2f3b99480a1afae017de665fb3720a699b). All objects below are realized by actual integer fields at all 99 sites. We do not exclude this endpoint.

## A single isotropic projection separates both inventories exactly

For each of the 1,026 positively charged 339 fields g put v=g+1/3·1, of squared length 28. Let m_g count mixed pairs (an unoriented 022 axis, an actual equitable 33-set T) producing g, and let p_g count unordered distinct pairs of actual 33-sets with intersection three producing g. For a 33-set T put r_T=1/3·1−1_T. Then
```
m_g = #{T: r_T·v=14} = #{unoriented 022 q: |q·v|=14},
2p_g = #{T: r_T·v=−14}.
```
In fact the two choices of sign for q give opposite products with r_T, so precisely one produces a sum v=q+r_T at a given mixed angle eight (q·r_T=−8). Conversely q=v−r_T=g+1_T has norm 22, charge zero when the projected product is 14. For an oriented q with q·v=14, the inverse charge-three field g−q has norm 33 and is an actual negative indicator. If r_T·v=−14, then −v−r_T=r_U with charge-three representative −1−g+1_T. This is an integer field of norm 33, and the inverse involution exchanges distinct T,U. Their product is −8, i.e. |T∩U|=3. The only other possible projected products for r_T are −7,0,+7: all are multiples of seven because v has zero residue, Cauchy allows ±21 but these would produce charge-zero square 8 or charge-three square 19, respectively. In particular summing m_g gives the whole C8; summing p_g gives exactly J3, **not** intersections nineteen.

The [339 classification](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc) has unit fields with three positive, 36 negative and 60 zero sites. Their positive triple is independent, has one edge (at most one such field), or is a triangle (231 fields). Every nonunit g has one negative double at x, exactly two unit positive sites adjacent to x and otherwise only zeroes and minus ones. A pure pair gives a unit 339, since g=−1+1_U+1_V. Conversely a mixed parent q=g+1_T has all three positives of any unit g, and they cannot be a triangle: each signed shore of a 022 induces a matching. For nonunit g the two positives and the negative site x have fixed q values +1,+1,−1. Everywhere on the graph the signs of all mixed parents agree weakly coordinate by coordinate: g=0 permits only 0,+1; g=−1 permits only −1,0; the exceptional values are already fixed.

## Exact co-occupancy: two three-color covers and no others

Let n335,n344 count pairs of a **signed** genuine 022 q and an unordered triple of actual equitable 33-sets such that q=−r_T−r_U−r_V, classified by their three pair intersection sizes. These names abbreviate the intersection triples, not native charge/norm labels. The sign of q is determined by the three sets. Equivalently the eleven negative sites Q of q lie in none of the sets, its 77 zero sites in exactly one, and its eleven positive sites P in exactly two. Thus there is no threefold intersection. The sets must be distinct: equality of two would put 33 sites into P. Their pair intersections partition P; each has at least three sites by the true distance spectrum, hence their sorted sizes can only be (3,3,5) or (3,4,4).

An actual mixed representation v=q+r_T and a pure representation v=−r_U−r_V of the same g are exactly such a cover with the unordered pair U,V of intersection three distinguished. Conversely picking any such distinguished pair gives the unique actual 339 and actual mixed parent by those formulas. In particular
```
Σ_g m_g p_g = 2 n335 + n344 .
```
The two outputs of a (3,3,5) cover are different and their centered representatives are orthogonal: if T_i,T_j oppose the two 3-overlaps then q·r_i=q·r_j=−8 and |T_i∩T_j|=5, so (q+r_i)·(q+r_j)=22−8−8−6=0. At a (3,4,4) cover there is just one such output. In particular no 339 with a nonunit coordinate or triangular positive triple can pay either co-occupancy ticket.

The four projective residue lines have two perpendicular pairs; products at equal, perpendicular and other lines are respectively ±1,0,±2 modulo seven in physical normalization. In (3,3,5), all three T and q lie on one projective line. In (3,4,4), q and the mark opposite the 3-overlap are on the same line, and the two marks forming that 3-overlap share its perpendicular. Consequently, for a fixed g with m_g p_g>0, **every** mixed parent line and **every** pure pair line belong to a single perpendicular pair. This follows by applying the preceding statement to every choice of one mixed and one pure decomposition, not by requiring all 339s to use the same pair. In particular the products m_{g,i}p_{g,i}, summed over g and the four lines, count exactly 2 n335; summing m_{g,i}p_{g,j} over perpendicular i,j gives n344.

## Bounds at every object, and over the graph

Put y=q−v/2 for a mixed decomposition and y=−r_U−v/2 for a pure one (exchanging U,V reverses y). These norm-15 vectors are orthogonal to v inside the real −4 eigenspace (dimension 44). Different decompositions yield different lines: reversing a mixed y would exchange an integral q and a nonintegral r_T; a mixed line cannot coincide with a pure one since this would identify q with a vector ±r_W, or identify r_T=−r_W, impossible by their coordinate values.

For distinct mixed decompositions, q_i·q_j≥3 by their common fixed three signed sites and weak sign alignment. Write q_i·q_j=7+e. Using q_i·r_{T_j}=14−q_i·q_j and the maximum mixed angle eight gives q_i·q_j≥6; distinct axes have angle at most nine. Thus e∈{−1,0,1,2} and y_i·y_j=e. For mixed/pure y-pairs, q·(−r_U),q·(−r_V) are 7±y·z, so |y·z|≤1. For distinct pure pairs the four constituent products have the form 7±y·z and are bounded by nine, so |y·z|≤2. No two distinct pairs share a constituent by the unique partner above. These small products are the unique lifts of their signed residual products. Indeed the two constituents of each decomposition have opposite residues, as v has zero residue. Use the signed residue of the chosen first constituent for y; subtracting v/2 leaves the pairing modulo seven unchanged.

In a single perpendicular pair of residue lines the combined Gram, after sign orientation, is 14I+ZZᵀ with Z the two signed membership columns; hence all y are independent. If mixed parents occur in both perpendicular pairs, no pure splitting occurs. Between the two parts every residual product is +2: −2 was forbidden above. Therefore each part uses each projective direction with one sign only, and the two parts cannot each use two directions (the four cross signs have product −1). The Gram of the mixed y has the form 14I+Z D Zᵀ, with at most two perpendicular directions on one side and a single on the other, and interpart entries of D equal +2. D has at most one negative eigenvalue. A null vector of this Gram must be constant on each occurring direction (by subtracting two rows); call its entries A,B,C, where the two peripheral direction sizes are a,b and the opposite common direction has size c. Then
```
(14+a)A=−2c C,   (14+b)B=−2c C,   (14+c)C=−2(aA+bB).
```
One peripheral class may be empty; its equation/entry can simply be discarded. Some actual coordinate of all these mixed y is the same nonzero number. Consequently a null vector satisfies aA+bB+cC=0. If null it has C≠0, so c=14 and 3ab+14a+14b=196. The only nonnegative integer pairs are (0,14),(14,0). Thus whenever m_g>28, the mixed Gram is positive definite also in the two-part case.

For nontriangular g, project the three fixed-site unit coordinate vectors into E_{−4}∩v⊥. They are independent. In 63 times their Gram one has base diagonal 28, mutual −8 on graph edges and +1 otherwise, then subtract w wᵀ/4 with w_i=3v_i. The three-site cases are independent or one-edge with w=(4,4,4); nonunit w=(−5,4,4) with its first site joined to both others, which can be adjacent or not. The four determinants are 13122,9720,47385/4,8748. The formula follows from the standard eigenspace projector (3I−A+J/9)/7 and v²=28. All mixed y have the same triple of site values; pure y have zero values there in the unit case (U,V both contain the positive sites). Their entire span therefore has dimension at most 43−3+1=41. This gives m_g+p_g≤41 in every nontriangular case: in a single perpendicular pair use the positive Gram, for mixed only in two parts use the preceding test when m_g>28, and for pure only use the [sharper p_g≤13](https://github.com/mxym/math/commit/f3d2e6620de62cde6ff6ed63f27bf8b3c60008ea).

As the 231 triangular 339s have m_g=0 and p_g≤13, summing proves **C8+J3≤795·41+231·13=35,598**. A more structured form, letting I count independent-positive 339s and σ the one-edge count, is **2 n335+n344≤364(I+σ)**, since only those objects can co-occur, p_g≤13 and m_g+p_g≤41. These bounds by themselves do not contradict the required endpoint stock.

## The physical seven-cell ledger of every cover

Let B_i be P sites omitted by T_i and R_i the zero sites in T_i. Write k_i=|B_i|, so |R_i|=22+k_i. The seven cells B_1,B_2,B_3,R_1,R_2,R_3,Q partition all 99 sites. Their entire directed edge-count matrix A is determined by the matching edges of P with their B-endpoint labels. A_ii counts an internal edge twice. In the first 3×3 block insert this actual labelled matching, d_i its row sums and e the total number of edges. Then
```
A(B_i,R_j) = (6 if i=j else 2) k_i − d_i + A(B_i,B_j),
A(Q,B_i) =4 k_i+d_i,                  A(Q,Q)=2e,
A(Q,R_i) = sum_j A(R_i,B_j),
A(R_i,R_j)=(2 if i=j else 6)(22+k_i)−sum_h A(R_i,B_h)+A(R_i,B_j).
```
Indeed neighborhood counts in a mark are two for an inside vertex and six outside, and the 022 field gives the respective positive/negative neighbor differences on every site. This includes all matching sizes e=0,1,2; the checker verifies symmetry, integrality, and every row total for each of the 28 formal edge-colour lists per intersection pattern. This is a necessary ledger; none of the 56 lists is asserted to realize an actual graph.

Replay: `python3 -I -B verify.py` (Python standard library, no archive).
