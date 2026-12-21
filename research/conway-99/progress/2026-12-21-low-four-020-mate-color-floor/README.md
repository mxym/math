# Every member of a low four uses a T–mate positive

Zhang, Yongxian

Suppose four distinct independent-shore signed-unit 020 fields on an SRG(99,14,1,2) have the same positive seed (x,T) and all pairwise products at most six. Use the [four-low mate saturation theorem](../2026-12-21-low-four-020-star-saturation.md): M consists of the four mates of T, R consists of the remaining six sites, every T–M far label is singly positive, every R–R far label is singly negative, every M–M label is zero, and T–R/M–R each have 12 occupied labels of the indicated sign. Each T sees three occupied T–R labels, each M three occupied M–R labels, and each R sees equal numbers of the two occupied kinds.

**Claim.** Each of the four fields uses at least one of the twelve T–M positives. Equivalently, each uses at least one of the twelve M–R negatives. This excludes the seven of 18 sorted distributions of T–M colors containing zero; the eleven other distributions and the quartet itself are not excluded by this claim. No rank or additional shell assumption is used.

For the equivalence, sum one field's eigen equation over M: x and each mate in T cancel, the only remaining positive neighbors of M are on T–M, and the only negative ones are on M–R. Assume the chosen field f uses neither. Its six one-parent positives then all lie on T–R and its six zero-parent negatives all lie on R–R. Let H be the 44-set of the quartet, so A1_H=8·1−4·1_H. The fifteen site classes are:

| Index | Class | Size | f | H |
|---|---|---:|---:|---:|
| 0 | x | 1 | + | 0 |
| 1 | T | 4 | − | 1 |
| 2 | M | 4 | 0 | 1 |
| 3 | R | 6 | 0 | 0 |
| 4,5 | T–T centers used, not used by f | 3,3 | +,0 | 0 |
| 6 | T–M positives (other colors) | 12 | 0 | 0 |
| 7,8 | T–R positives used, not used by f | 6,6 | +,0 | 0 |
| 9 | M–R negatives (other colors) | 12 | 0 | 1 |
| 10,11 | R–R negatives used, not used by f | 6,6 | −,0 | 1 |
| 12 | T–R blank | 12 | 0 | 1 |
| 13 | M–M blank | 6 | 0 | 0 |
| 14 | M–R blank | 12 | 0 | 0 |

For each class c enumerate its possible complete neighbor vectors v∈Z^{15}_{≥0}, summing to 14, with the obvious population caps. The neighbors in the three named link subsets T,M,R are known by a far label's two parents or by x and the link matching. A parent-count vector p_S is A1_S for S=T or M. Therefore at a center station of class c one has v·p_S=2|S|+12·1_S(c)−p_S(c), using A²=12I−A+2J. Likewise v·1_H=8−4·1_H(c). If f(c)=±1, independence and the field equation force 0 same and 4 opposite neighbors; if f(c)=0 its two shore counts coincide, with common value h≤4. For this last bound in the link of the site, only a matching can join its h positive neighbors to its h negative neighbors. Counting the 4h negative-neighbor incidences from those positives gives 4h≤h+2(10−h): every negative outside the link has at most two common neighbors with the site. The explicitly prescribed link-role counts in the code are those of the mate saturation theorem. In particular a T sees three T–M positives and three blank T–R labels, and M sees three T–M positives, three M–M blanks, three negative M–R and three blank M–R. We may ignore every constraint not listed; the resulting enumeration is a necessary relaxation.

There are 2,272 such signatures. If a graph with this f existed, the multiset of its 99 signatures must have: (p,i) populations equal to class sizes c_i; (e,i,j) total 1_{c=i}v_j−1_{c=j}v_i equal to zero; (w,i,j) total v_i(v_j−1_{i=j})+1_{c=i}v_j equal to 2c_i(c_j−1_{i=j}) by the same SRG identity. The integer row weights in integer-ray.json give nonnegative value on every allowed signature but required total −99,999,060. This contradiction proves the claim.

Run python3 verify.py (Python standard library and a C++17 compiler only). The verifier enumerates all classes and all integer neighbor-count branches, includes every signature in the separation check, and performs its arithmetic using integers.

Independent replay reproduced all 2,272 integer profiles, least column score 0, and required total −99,999,060. The 18/7 sorted signature counts also enumerate directly from four values in 0..6 with total 12.
