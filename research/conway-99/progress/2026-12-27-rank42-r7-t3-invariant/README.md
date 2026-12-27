# Rank-42 single-anchor, rank seven, three invariant ordinary negatives

Author: Zhang, Yongxian

## Scope and conclusion

In the determinant-49 selected N333=412, (M,S)=(0,1), E=C=212 physical rank-seven case, let X=H∪{p} with |H|=35, O its complement, U=N(p)∩H and C=N(p)∩O. Let s be the genuine signed-unit charge-one norm-23 field: its independent positive shore P has size six and its negative shore Q has size seventeen and induces one edge. Write T for triangles in X, e for its edges, δ for edges in C, and h_c=|N(c)∩X|. Assume |C|=3 and that C is invariant as a set under the ordinary involution, equivalently F=Q∩O=C. No pointwise fixedness is assumed. Then

- s_p=+1. The s_p=0 exclusion is independent of the selected transfer and residue data: it only uses the graph/field, seven neutral −4 modes supported on X, and Q∩O=C.
- If δ=0 the three X-degrees of C are (3,3,3) or (3,3,4); if δ=1 all are 3.

This is a necessary classification, not a full exclusion of t=3, rank seven, E=C=212, rank 42, or the graph. The disjoint/one-overlap exterior negative shores are not addressed here.

## Initial and moment bounds

Write A for adjacency. The characteristics of the graph used are A1=14·1 and A²=12I−A+2J. The seven-mode support theorem gives T≤15 and e−T≥107 from the exact coarse moment test in the published seven-mode unit-cover theorem (commit 43ef8160c4cace2c16e24c77fea556cb7775b58d) (the same inequalities are obtained by admissible(36,7) in its verifier). Its separate mass argument already excludes s_p=−1 when t=3. The net charge of q=(A−3I)1_X−4·1 is zero, Aq=−4q, ||q||²=14(126−e). For d_p=(3I−A)e_p, one has q·s=q·d_p=28, s·d_p=7s_p+2 and both squared norms equal 23. Therefore ||s+d_p−q||²=14(126−e)+50+14s_p−112≥22, the length-floor from its coordinate sum −22. No single-palette short-shell assumption is used.

The verifier uses the published exact two-sided Perron/moment and joint walk-four envelope for the literal X with ≥7 true neutral −4 modes. For the literal Y=X∪C (39 vertices), containing s and the full closed N[p], use the same inequalities with one stronger complementary +3 lower multiplicity: the charged d_p is perpendicular to the +3 eigenspace and independent of the seven neutral field rows. All arithmetic for spectral reachability bounds is rational/integer. The signed integral edge ceiling for |Y|=39, s_p=1 is 131, calculated by testing q_Y+b s+c d_p+j 1 against the separate integer allowance at p; the reference verifier gives the complete test. The remote-degree inequality is 2 e_Y−90≤168+3(T_Y−7): the 24 vertices in Y outside the closed star have at most seven neighbors in Y−p per vertex plus one for each triangle in that induced subgraph through that vertex.

## Reconstructing every column

The seven roles are p, U paired with U, U paired with C, X minus (p∪U), C paired with C, C paired with U, and O minus C. As N(p) consists of seven independent matched pairs, their sizes are 1, 2ν, 3−2δ, 24, 2δ, 3−2δ, 60 where ν=4+δ and 0≤δ≤1. Write k=d_H(x), h=d_X(x), B=d_P(x), N=d_Q(x), c=d_C(x), u=d_U(x). The true signed-field equality is N=B+4s_x+2. The only edge in Q implies N≤1 at negative sites; if δ=1 precisely the two C-mated C points are its ends. All P lie inside X; all negatives not in X belong to C. The true values thus satisfy B+N−c≤h. For x≠p, u+c=2−1_{x∼p}; at p, (u,c)=(11,3). The mate of a U point lying in C cannot belong to the H-neighbor subset at that U point, so its triangle lower bound in H is l=max(0,k−7+1_{U paired with C}); for other H vertices use max(0,k−7) and outside H use 0. Hence Σl≤3(T−ν), Σ_P l≤T−ν and Σ_Q l≤min(2(T−ν),T−ν+1); at most one triangle in H can contain two negatives. This constructs a relaxation; no requirement that an enumerated formal column actually be realised is made.

For each of X,P,Q,C,U,{p}, let f_j=1_{S_j} and d_j=A f_j. Summing over all sites gives
Σf_j d_k=Σf_k d_j and Σ(d_j d_k+f_j d_k−12 f_j f_k)=2|S_j||S_k|.
The remaining rows are the signed shore counts and exact q identities above. Every Farkas vector is checked against all columns with exact integer arithmetic, a positive right-hand side and the correct inequality signs.

## The extra physical lower bound and the 39-set

Each c∈C has h_c≥3. Every element of W=im K is a neutral −4 field vanishing on O; evaluated at c, it sums to zero over the X neighbors of c. If p alone were that neighbor then the entire p row of K would vanish, contradicting the already established nonzero transfer Kp=7w. With just p and one H neighbor i their rows are negatives, forcing K_pp=K_ii, whereas the physical diagonals are 0 and 6 or 8. If h_c=4, the three nonzero H residues sum to zero and must include the sole norm-one residue (energy eight): three norm-six residues summing to zero would force two to have inner product −3 modulo 7, giving Gram determinant 36−9=27, a nonsquare modulo seven, impossible for two physical vectors in the standard two-square plane. There are at most two such c, since p and that one exceptional vertex have at most two common neighbors. These selected-case inputs are used only in the positive-anchor calculation.

Put d=Σ_{c∈C} h_c and y=T_Y−T. Then e_Y=e+d+δ, y≥3−δ and y+δ≤Σ_C floor((h_c+d_C(c))/2). In fact each C has at least one within-Y triangle because its mate in N(p) is in Y. The only triangle with two C points comes from each C-edge and p, and there are no triples in C. The vertex triangle lower allowance max(1,h_c+d_C(c)−7) follows by counting matched endpoint pairs. The true degree square totals are M_X=Σ_X h² and M_Y=Σ_Y(h+c)². Branch only over these bounded integers. The direct certificates and the surviving Y spectra exclude d>10−δ everywhere, and the three lower bounds on h give the listed profiles.

When δ=1, the paired C endpoints are precisely the two ends of the negative edge, so each has three positive neighbors: p and two remote positives in H. They cannot share a remote positive since they already have p as their unique common neighbor. For a C site with h_c=3 write its other two X neighbors as i,j. Then K_p+K_i+K_j=0 as full rows. Squaring with the symmetric K form gives K_pi=(K_jj−K_ii)/2, so both costs are six and w_i=w_j=0 (K_pi is a multiple of seven and only one eight-cost site exists). In particular the four distinct remote positives occur as two opposite-residue pairs and all have zero transfer.

Run: python3 -I -B verify.py PATH/2026-12-26-all-minus4-six-at-least33. The bound and edgeCap routines are included; only the indicated upstream walk verifier is needed.