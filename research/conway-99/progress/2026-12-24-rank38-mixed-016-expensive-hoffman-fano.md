# What pays for every expensive 016–337 mixed key: a Hoffman matching and two unique neutral differences

Zhang, Yongxian

This concerns genuine fields and incidences in a hypothetical SRG(99,14,1,2), independently of rank until the final paragraph. Let H=G222 count the actual 22-cocliques, F=G014 the two orientations of actual Fano lines, and L=G016/2 the unoriented actual 016 lines. Write U_t[0,1] for the **oriented signed-unit neutral** fields of squared norm t having at most one internal edge on either shore (the edge numbers on the two shores are equal). All products, differences and closures below are in the actual graph, not abstract angular populations.

## Exact expensive-source correspondence

At a positive 016 slot (p,Q), f(p)=1 and the four negatives Q are the only nonzero neighbors of p. A true 337 at that good slot has +1 at p, 0 on Q and −1 at the other ten neighbors. With d_p=(3I−A)e_p, D=7+b·f, the standard two fields are h=b+f−d_p of cost 22+2D, and the rooted mixed key K=f−b+d_p+Σ_(i∈Q)d_i of cost 50−2D. By [the charge-two floor and missing cost 24](https://github.com/mxym/math/commit/36d2017e), D≥0 and D≠1. Hence a 016 source of a K above cost 46 has exactly D=0, and K has cost 50. Write A0 for the number of actual oriented (p,Q,f,b) of this grade.

Precisely, A0 counts the pairs (C,f) with C a true Hoffman coclique and f an oriented 016 whose positive and negative shores meet C in **one and three**, respectively. Forward: h at cost 22 and signed sum −22 is the negative indicator of a 22-coclique C, by its charge eigenrow. We have p∈C and C has no other point adjacent to p. At every other f-positive point x, which is nonadjacent to p, b(x)=−f(x)−1_C(x) and is unit, so x∉C. The other positive of b can occur only at a nonneighbor of p that is f-negative and not in C. Exactly four f-negatives are in Q, all outside C, and there is just one more f-negative outside C. Thus there are three in C.

Conversely, take any such (C,f). Its unique f-positive in C fixes p. Put b=d_p−f−1_C. At p it is +1, on Q it is zero, and at the ten other neighbors it is −1. Off the closed star no −2 can occur since C has no further f-positive. The four far f-negative points contain three C members and a unique nonmember; the latter is the other +1 of b. The field has signed sum −33, hence 35 negatives, cost 37, and is an admissible charge-three field because d_p, −f and −1_C have the required affine adjacency equations. This gives the inverse, without counting an independent root multiplier. For one fixed physical C and one unoriented 016 line only one orientation can have intersection split (1,3).

The [global Hoffman matching](https://github.com/mxym/math/commit/0db6414d) pairs two mutually distinct cocliques for each Fano line, never reusing a coclique. Thus precisely F of the H cocliques are in these matched pairs. The unmatched part of A0, denoted A_un, is at most L(H−F).

## Which matched ends actually pay?

Choose a Fano v=1_X−1_Y, and W its 15 blind vertices. The ends are C_X=W∪X and C_Y=W∪Y. By [the unrestricted signed-mass identity](https://github.com/mxym/math/commit/1678e956), s=Σ_(X∪Y)f belongs to {−1,0,1}, is congruent to a=v·f modulo 2, and Σ_W f=3s. The unsigned C_X and C_Y dot products with f are (7s+a)/2 and (7s−a)/2. A contributing end must have product −2 with the chosen f, so a physical Fano–016 pair must have |a| equal to 3 or 4 (use |a|≤6, as in the [rooted Fano–016 theorem](2026-12-21-mixed-fano016-injects-018/README.md)). Orient the Fano and 016 together or independently as necessary below. For |a|=3 or 4 orient for positive product: v−f is neutral of cost 24 or 22, respectively. It is unit, since a double at any station subtracts at least 28 from cost after the charge-one station translation of cost 23, putting it below the charge-one floor 21. Thus the fields have no opposite-sign overlaps.

At angle 3 choose both signs so that s=−1. There is one common positive (in X) and two common negatives (in Y). We have Σ_W f=−3. Were a positive present in W, at least four negatives would be in W, leaving at most two negatives outside Fano support and W. The blind positive needs four such neighbors, since W is independent. Thus W has zero positives and three negatives. C_X pays, exactly once; C_Y cannot give intersection (1,3) for either sign (its overlap masses differ by 5). At angle 4 the overlaps are two positive and two negative, W contains equally many x of each sign, and x≤1: if x≥2, two blind positives need four neighbors each among at most 8−2−x≤4 available negatives, an impossible shared four-neighbor set. If x=0 neither end pays. If x=1, C_Y pays on f and C_X pays on −f. In particular, writing A_j for the physical unoriented Fano–016 pairs at absolute angle j and A_4^1 for those at angle 4 with x=1, we have the exact identity

    A0 = A_un + A_3 + 2 A_4^1 .

Their two difference shells are even more specific. Write c for the number of edges between the common positive and common negative vertices. The positive side of v−f consists of X without its common sites together with the private f-negative sites. Each such private site outside W sees one X vertex; a blind site sees none. The contacts to removed common positives number four per common positive, less the c contacts already counted inside the common sites. At angle 3 this gives e_+= (8−2−3)−(4−c)=c−1≤1. At angle 4 with x=1 it gives e_+=(8−2−1)−(8−c)=c−3≤1. On any neutral unit field the eigenrow, summed over each shore, gives the same internal edge count. Thus these are actual U_24[0,1] and U_22[0,1] lines, respectively.

## Two uniqueness statements, including the unrestricted cost-22 case

Fix an oriented output V=v−f, cost 24 or 22. For any alternative V=v′−f′ its Fano orientations v,v′ are distinct and not antipodal (both have V·v=(||V||²−2)/2>0). Put j=v·v′∈{−4,−2,−1,0,1,2,4} by the [physical Fano catalogue](2026-12-20-norm14-all-intersect-orthogonal-ten.md). The field w=V−v−v′ is nonzero, as f has cost 16 not 14.

* Cost 24: w has cost 8+2j, so the neutral floor 14 leaves only j=4, with w of cost 16. But w and V−v are distinct 016s differing by the Fano v′, a forbidden squared distance 14 ([norm-16 distance](2026-12-21-norm16-long-sum-and-unit028-marks.md)).
* Cost 22: w costs 10+2j. Only j=2,4 survive. At j=2, w would be a Fano with w·v=10−14−2=−6, impossible. At j=4, w is an actual cost-18 unit field. There are two decompositions of −w: **v−(−f′)=v′−(−f)**. Both are products +6 between a Fano and its indicated 016. Such a pair necessarily has a rooted three-neighbor flag: its cost-18 difference has no doubles, and the signed-mass identity gives exactly three common vertices of each sign. The three common positives need twelve 016 contacts. The five private 016 negatives see at most one Fano positive each, so the common 3-by-3 block has at least seven edges. Some common positive thus sees all three common negatives. The [previous rooted-flag injection](2026-12-21-mixed-fano016-injects-018/README.md) now applies to BOTH sources of the same oriented −w, a contradiction. This step does not assume absence of 018 or orthogonality of Fanos.

For an unoriented output, negating V just negates both source fields; uniqueness of the oriented decomposition thus gives one physical pair. In particular, across the full graph,

    A0 ≤ L(H−F) + U_24[0,1]/2 + U_22[0,1] .                 (1)

The last U term is not halved because an eligible angle-four line pays twice.

## A small independent angular check

In fact A_6≤min(8L,G018/2). The second bound was just proved from the automatic rooted flag and the existing injection. For the first, three signed vertices on one shore of a Fano determine that entire oriented Fano. Every two of its same-shore vertices already have **both** their full-graph common neighbors on the opposite Fano shore. Iteratively adjoining the common neighbors of all known same-shore pairs therefore uses actual vertices without a choice. In the complement of the Fano plane the closure of each of the 35 triples is the full 7+7 (checker below). This also implies that distinct nonantipodal oriented Fano lines can share at most two same positives and two same negatives; a product +4 forces exactly two of each, no opposite-sign overlap, and these four are a square.

Fix one orientation of an actual 016 line. Its positive-product-6 Fano must meet its two shores in triples I,J. The other five sites of each 016 shore see at most one of the opposite shared triple, since they are outside Fano. The unconditional unique C8 support of a 016 is stated with source in the cited rooted-flag paper. Of 56² ordered masks in this C8 table, exactly eight pass the two contact bounds, and each triple of positive sites determines at most one Fano. Changing the arbitrary sign of the 016 just changes the matching Fano sign; no additional factor two.

## Where this enters the unrestricted rank-38 ledger

Let P_16 denote the right side of (1), and j_T the *same* actual rooted charge-two mixed-key stock, both slot polarities included, as in [the four-ticket ledger](https://github.com/mxym/math/commit/49f09a31). Distinct expensive 016-derived keys number at most min(j_50,P_16). The [original untrimmed baseline](https://github.com/mxym/math/commit/d0c98063) on the entire 016+337 face requires E_(≤27)+M≥47,606. Since every M on this face is a 016 key, one now has the actual necessary inequality

    E_(≤27) + Σ_(30≤T≤46, even) j_T ≥ 47,606 − min(j_50,P_16).

On the general no-018 face the original 24,308 bounds R−B, NOT E_(≤27)+M. There the actual incidence inequality is

    877270 [E_(≤27) + Σ_(30≤T≤46, even) j_T + min(j_50,P_16) + M_26,high]
      + 8416336 N026 ≥ 41761714828 ,

where M_26,high counts distinct selected 026-derived mixed keys above 46 not already assigned to a 016 source. Neither the arbitrary rooted charge-two stock nor the actual short-pair E term is estimated away. More generally, under 018 presence the same expensive-016 cap holds, but other expensive key types have their own cost rows; this is not an upper bound for the total with those rows omitted. No rank or face is excluded by this invoice alone.

### Exact standard-library check

```python
from itertools import combinations
M16=[53,77,83,106,154,166,169,212]
M14=[127 ^ sum(1<<((i+j)%7) for j in (0,1,3)) for i in range(7)]
def bits(n): return range(n)
def count(a): return a.bit_count()
def set3(n):
    return [sum(1<<i for i in v) for v in combinations(range(n),3)]
def closure(a):
    b=0
    while True:
        old=a,b
        for j,m in enumerate(M14):
            if count(m&a)>=2: b|=1<<j
        for i in range(7):
            if sum((b>>j)&(m>>i)&1 for j,m in enumerate(M14))>=2:
                a|=1<<i
        if (a,b)==old:return a,b
assert [closure(a) for a in set3(7)]==[(127,127)]*35
pairs=[]
for x in set3(8):
    for y in set3(8):
        if any(not (y>>j)&1 and count(m&x)>1 for j,m in enumerate(M16)):continue
        if any(not (x>>i)&1 and sum((y>>j)&(m>>i)&1 for j,m in enumerate(M16))>1 for i in range(8)):continue
        pairs.append((x,y))
assert sorted(pairs)==[(19,21),(38,41),(49,69),(76,138),(98,44),(137,82),(152,208),(196,162)]
print("PASS: all 35 Fano triple closures; exactly 8 of 3136 016 overlap pairs")
```
