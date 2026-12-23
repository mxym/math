# A high-direction star must spend actual single-common-positive 337 pairs of cost ≤20 or ≤22

Zhang, Yongxian

Use the fixed physical positive-pair forest of c6850508. Fix an actual 2r=34 or 36 unit direction δ, sign once, and a fixed positive root z. Its n selected receipts share z and have distinct secondary positive sites q_i, near or far from z. Put j=|N(z)∩supp δ|/2 (each side has j neighbors; j≤4 unless the star is empty, since a 337 positive root has at least ten negative neighbors). On zero-δ sites each pair of 337s equals 1_{z,q_i}−1_{K_i}, where |K_i|=35−r. Write a_i=[z~q_i], A=Σa_i. In the zero-δ near pool of size 14−2j let Z_i be the complement of K_i; its size is 4−j−a_i. In the zero-δ far pool of size 84−2r+2j let F_i be the common negatives, of size 25−r+j−a_i. The distinct q_i are outside supp δ; a near q_i belongs to Z_i and a far q_i does not belong to F_i.

For any two indices the cost of either transverse 337 difference is 2t_ij. If k_ij=[q_i∈K_j]+[q_j∈K_i], then (the sign in front of k matters)
```
30−r−t_ij = a_i+a_j+|Z_i∩Z_j|+|F_i∩F_j|−k_ij.
```
Let the unsigned site occupancies in the Z,F pools be m_v. The near contribution to the sum of k_ij is nA−Σ_{near q}m_q, and the far contribution Σ_{far q}m_q. After summation and using C(x+1,2)−C(x,2)=x, obtain exactly
```
Σ_(i<j)(30−r−t_ij)
 = Σ_near C(m_v+[v is a q],2) + Σ_far C(m_v−[v is a q],2) − n.
```
Here C(x,2)=x(x−1)/2 also at −1. The adjusted masses equal n(4−j), n(24−r+j) regardless of A. With J(s,k)=k C(floor(s/k),2)+(s mod k)floor(s/k), integer convexity gives the lower bound
```
D(n,r,j)=J(n(4−j),14−2j)+J(n(24−r+j),84−2r+2j)−n.
```

If no transverse pair has r+t≤28, then e_ij=t_ij−(29−r)≥0 and Σe≤C(n,2)−D. In particular this right side must be nonnegative, already bounding the independence number. At rank 38 it must also be at least 2(n−6). To see this set θ=29−r and h_i=b_i−3d_z−δ/2 in the integral neutral module localized away from 7. Every h_i is orthogonal to δ since b_i·δ=r and d_z·δ=0. The original mod-7 Gram rank is at most six and δ nonsingular, so the Gram of these h_i has rank at most five. Their squared norms are all the same, since b_i²=37 and b_i·d_z=13. Adding a constant all-ones matrix gives the matrix with diagonal θ and offdiagonal −e_ij, rank at most six. Delete a point of weighted degree ≥2 until none remains, deleting at most floor(Σe/2) in all. The remaining Gram consists of singleton θ and isolated unit edges of determinant θ²−1, each nonzero modulo 7 for θ=11,12. Its order is therefore at most six. This proves the requisite lower bound for Σe.

With columns j=0,1,2,3,4, the resulting independent-set caps are
```
             r=17                r=18
all ranks   9 11 12 12 10      11 14 16 16 12
rank 38     8  9 10 10  8       9 10 13 13 11
```
For reproducibility the small, complete integer check is:
```python
from math import comb
def J(s,k):
    a,b=divmod(s,k)
    return k*a*(a-1)//2+b*a
for rank38 in (False,True):
    for r in (17,18):
        row=[]
        for j in range(5):
            for n in range(7,30):
                D=J(n*(4-j),14-2*j)+J(n*(24-r+j),84-2*r+2*j)-n
                if comb(n,2)-D < (2*(n-6) if rank38 else 0):
                    row.append(n-1); break
        print(rank38,r,row)
```
Every larger putative independent set would contain the forbidden subfamily. With cap c_j a star of n sources spends at least beta(n,c_j)=J(n,c_j) unordered short transverse payments, by the usual Turán bound on a graph with independence number ≤c_j. The physical differences here have cost ≤22 for r=17 or ≤20 for r=18; unit entries are automatic by the charge-one minimum (no absent shells). As their only common positive is z these are genuine zero arcs, not the one/double fallbacks. Summing the separate J terms over actual (δ,z) and applying the transverse-forest injection c6850508, all lower payments together are at most the total number of distinct actual unit single-common-positive 337 pairs of cost ≤22 (cost ≤20 when using r=18 only), less at least the number of occupied transverse bins. This counts real pairs rather than high-axis × low-axis products. If the high receipts are all on different δ, the star total can still vanish; a graph-wide bound on the physical high directions or further inventory information is required for a full contradiction. This forest inequality must not be added to that of an independently chosen forest.

An independent direct integer enumeration in JavaScript reproduced all twenty capacities without optimization.
