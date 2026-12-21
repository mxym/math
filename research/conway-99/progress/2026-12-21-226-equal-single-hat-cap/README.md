# Equal single hats on a 226 positive diagonal

Zhang, Yongxian

Fix a physical square in a hypothetical SRG(99,14,1,2), a positive diagonal P={p,q}, and one vertex h of its opposite diagonal {h,z}. Consider genuine charge-two norm-26 fields positive precisely on P, negative at h and zero at z. This flagged family contains **at most three fields without any absences**, and **at most two if unit026 is absent**. A pair forces one of three exact margin vectors and another genuine field as follows. No claim of realizability or unflagged-square capacity is made.

Use the four square-edge triangle caps M=M_h∪M_z, the twenty sites A adjacent to P only, the ten B_h and ten B_z adjacent only to the indicated opposite corner, and the 51 dark sites D meeting no corner. These partition the graph together with the square. Write D_W=Σ_{x∈W}(3I−A_graph)e_x. For a charge-c field f, A_graph f=−4f−2c·1 and sum f=−11c. A negative of a 226 consequently has as many negative neighbors as positive neighbors.

**Each single-hat profile.** Every cap is negative: see the [original positive-pair theorem](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md), including its proof for the two caps incident with the zero hat z. The two M_h caps exhaust the negative neighbors of h; each has negative degree one, already supplied by h. In particular all four caps are independent: caps sharing a corner have distinct compulsory partners in its neighborhood (which is a matching), and an opposite-cap edge would use a second negative neighbor at its M_h end. For each cap m its two square neighbors give exactly one other common-neighbor witness with each of the other two corners; these are single sites in A and B, on the respectively opposite wings. Every other neighbor of m (ten of them) lies in D. A cap in M_h must see a zero on A and B; a cap of M_z sees a negative on A, since its unique negative neighbor cannot be on D or B (any negative B or D vertex has no positive neighbor, so is isolated in the negative subgraph). These four cap-adjacent A sites are distinct: across different opposite P-wings this is automatic, and the two on the same wing have opposite prescribed values. Delete them to form A* of size 16. The remaining ordinary selected negatives on A* form an eight-set T, four per wing, since a positive root sees eight negatives (one negative hat, two cap neighbors, five on its A side). All B_h are zero. The four negatives on B_z form U, as z sees six negatives including its two caps. The remaining negatives are L, five in D. Every L avoids M. All possible L lie in the fixed set D0 of size at most nineteen: the four M have forty dark neighbors with pair overlaps at most eight in total (four adjacent-square-cap pairs share a corner already and each have at most one common dark neighbor; two opposite pairs have at most two). Their union thus has size ≥32.

Given two distinct fields, a,b,d denote the respective one-sided exchanges on T,U,L. Their negative exchange is r=a+b+d. The [same-positive 226 midpoint](../2026-12-21-226-two-negative-hats-unique/README.md) gives r≥11 for any profile; its derivation uses only two fields with identical positive pair, not two negative hats. The fixed-hat switch g=D_{p,z,q}−u is a genuine 127. Its positives are precisely p,z,q and L: at h the input is negative and the station sum is −2; on M the sum is −1 or −2 and u is negative; on A,B_z the sum is −1, while on B_h the input and station sum are zero. The L sites are independent and miss the three corners. Thus this entire positive graph is P3 and five isolated vertices. If L coincided for two inputs, their outputs would share a nonindependent positive eight-set, impossible by [positive-eight-set uniqueness for nonindependent sets](../2026-12-21-u127-positive-fiber-two.md). Hence 0≤a≤8, 0≤b≤4, **1≤d≤5**.

**Three possible margins.** Number eighteen groups in this order:
```
P,h,z,Mh,Mz,Bh, A00,A01,A10,A11, Bz00,Bz01,Bz10,Bz11, D00,D01,D10,D11.
```
The suffix masks record negativity in each of the two fields. Sizes in the last three blocks are (10−a,a,a,10−a), (6−b,b,b,4−b), and (46−d,d,d,5−d). In A these include the two forced common negatives.

For each center v enumerate its neighbor counts p_i in the groups. Each P row sees one h,z,Mh,Mz and ten A, five negative for each input. The h,z rows each see P twice, their two caps, and all ten associated B sites. The Mh row sees one P,h,A00,Bz00 and ten D00. The Mz row sees one P,z,A11,Bh and ten D00. For any other center let k_h,k_z be its M_h,M_z counts and k their sum. Here are the physical group subtotals:
```
source        Σ_A     Σ_Bh       Σ_Bz       Σ_D
A             3−k     1−k_h      1−k_z      8+k
Bh            2−k     1          2−k_z      8+k   (k_h=0)
Bz            2−k     2−k_h      1          8+k   (k_z=0)
D             4−k     2−k_h      2−k_z      6+k .
```
These follow from the two common neighbors with any nonadjacent square corner and the unique mate at a neighboring corner. For an A center meeting M_h its mask is 00, and for one meeting M_z it is 11; neither cap count can exceed one. A negative B_z or D misses M. Enumerate the A and B_z splits in their classwise capacities, excluding the center itself. For input i let α_i,β_i be its negative neighbor counts contributed by A,B_z and η_i the indicator that the center itself is negative. Its dark negative neighbor count is then
```
ℓ_i = base−4η_i−k−α_i−β_i,  base=5 on A, 3 on Bh, 4 on Bz,D.
```
This is just the 226 row with the known square entries. Enumerate the possible common dark count and split all D neighbors; skip invalid group capacities.

The attached Python checker regenerates every allowed integer column p and tests 73 explicit integer separators for the 76 margin triples in the box with r≥11. With s_i the group sizes, row populations, undirected degree symmetry and A_graph²=12I−A_graph+2J give the following exact equations on the nonnegative multiplicities n(v,p), where g is the group of the center and sums run over columns:
```
Σ [g=i] n = s_i;
Σ ([g=i]p_j−[g=j]p_i) n=0,                  i<j;
Σ (p_i p_j+[g=i]p_j) n=2s_i s_j+12s_i[i=j], i≤j.
```
Each supplied integer combination has coefficient ≤0 on every regenerated original column and a strictly positive right side. No LP library, numerical tolerances, or model-specific graph generators are needed for replay. There are 71,748 checked columns across the rejected triples. Exactly the following three triples are not rejected:
```
(a,b,d)      r     additional genuine field
(5,3,5)     13              127
(6,3,5)     14              125
(6,4,5)     15              123 .
```

**Consequences.** The five-site L sets are always pairwise disjoint, so there can be at most three inside D0 of size ≤19. With no026, r=13 is excluded by the signed-unit difference. Three remaining T sets would be eight-subsets of A* of size 16 with every one-sided exchange six. Their three exchanges sum to eighteen, while any point of A* contributes at most one to the sum (multiplicity one or two contributes exactly one), an impossibility. Even without excluding 026, three fields force at least two exchange-13 pairs by the same ≤16 budget. Finally the field w=u+u′−D_{p,z,q} has charge one and norm 53−2r by d_x·u=7u(x)+4 and ||D_{p,z,q}||²=53. It is signed-unit: at P,h,M_z it is zero, at z and M_h it is −1, on A and B_z its value is 1+u+u′, on B_h it vanishes, and on D the two negative fives are disjoint. This proves the last column and makes the flagged family simple if no026, true125 and true123 are all absent.

### Replay

Run `python3 verify.py` in this directory. An independent replay gave 73 eliminated margins, 71,748 checked integer columns and minimum positive right-hand side 7,994,098.
