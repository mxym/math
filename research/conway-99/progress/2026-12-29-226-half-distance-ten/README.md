# A half-distance-ten shared-positive pair needs a particular edgeless 020: unique marked inverse and endpoint matching

Zhang, Yongxian

On a fixed hypothetical strongly regular (99,14,1,2) graph, at every rank, an unordered pair of genuine 226 fields at **half-distance 10** sharing a positive site has a genuine unoriented 020 difference f, independent on both shores. After fixing an orientation f=1_A−1_B, let p be the common positive and x in A and y in B the other positives; orient the two source fields by b−b′=f. For **each fixed (f,p,x,y) at most one source pair exists**. At a given p the resulting bipartite graph on possible x,y is a matching when p has height zero or one, and for higher p repeated endpoints carry further true transverse receipts:

| height of p | bound per (f,p) | restriction on different edges sharing x (or y) |
|---|---:|---|
| 0 | 10 | none may share an endpoint; a true 228 is required |
| 1 | 9 | none may share an endpoint |
| 2 | 64 | a true edgeless 022 at a same-positive-pair of 226s |
| 3 | 4 | same-positive-pair half-distance 11 or 12; if no genuine 024, again an edgeless 022 |

Nonexistent rank-38 palettes are not used for these bounds. The no-228 condition eliminates the height-zero row, not the entire distance-ten case. The theorem does **not** restrict heights of unrelated 020s.

## Transfer for unit differences; removal of edged 020s

The same-full-positive-pair case has [half-distance at least 11](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6). For two 226s sharing just p and having a unit difference f=1_A−1_B of norm 2s, both shores have s sites and equal internal edge count e by the neutral eigen-equation. Their negatives are B outside y for b, A outside x for b′, and the same 25−s exterior vertices R. The other positives x,y of b,b′ are nonadjacent to p. Let D_B=Σ_{v in B}d_v, where d_v=(3I−Adj)e_v. Use K_B=1+D_B+3f and K_A=K_B+f. Then
~~~
D_B²=2s²+21s−14e,  D_B·1=−11s,  D_B·f=−7s,
K_B²=99+2s²−25s−14e,    charge(K_B)=s−9,
b·1=−22, b·D_B=7−3s, b·f=s,  b·K_B=−15.
W=b+K_B=b′+K_A,    ||W||²=95+2s²−25s−14e,    charge(W)=s−7.
~~~
Here 1 has charge −9 and each d_v charge 1. A charge q integer field has squared norm at least 11|q| from its sum −11q. At s=10 a double in the difference would translate to a charge-one field of squared norm at most 20+23−28=15<21; hence the unit hypothesis is automatic. The charge-three W has norm 45−14e, so e=0. Similarly **at s=11 with just one common positive**, f is unit again, e≤1 and if e=1 the transfer is a charge-four norm-48 field (not asserted unit); the entire-positive-pair case already requires e=0 by the cited same-pair theorem. The s=9 special transfer and the old 018 norm-36 lift are discussed [separately](https://github.com/mxym/math/commit/459eba379d8986fe7e0fccf90afba0e0f6a32641).

Henceforth s=10. Each 020 shore has cross-degree exactly four. At exterior v let i(v) be the common number of its A and B neighbors and k=i(p). W is +1 on x,y, zero on the other 18 support vertices and equals 1−i(v)+1_p(v)−1_R(v) outside. A value at most −3 is impossible: W+d_v has charge four and norm at most 45+23+2(−21+6)=38<44. A value +2 is possible only at p with k=0, in which case V=W−d_p has charge two, squared norm 45+23−2(14+6)=28 and is genuine 228 (a positive double gives charge-one norm≤15; a negative double gives charge-three norm≤31). At fixed f the V-receipt has at most one inverse: if V+d_p and V+d_q for different roots p,q yielded two sources then their b-fields would differ by d_p−d_q, whose coordinate at p is 3 or 4, impossible. A raw W, with or without negative doubles, inverts uniquely at f by subtracting K_B,K_A.

## The actual neighbor matching at p

Write A_p,B_p for f-shore neighbors of p. Their cross-edges form a matching, as N(p) is 7 disjoint physical edges. A cross-edge αβ (α in A_p, β in B_p) forbids β from meeting x: otherwise β would be a negative common cap of p,x in b, and its triangle partner on pβ would be α, a b-zero. This violates [the 226 negative triangle-partner rule at either cap](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md). Likewise α cannot meet y. Cross-edges themselves are not forbidden.

The coordinate at p forbids k≥5. If k=4, the four A_p sites' four-neighborhoods in B cover at least 16−6=10: two A_p sites already share p, so can share at most one B. Thus all four B_p are matched, and likewise their four-neighborhoods cover x. One matched β meets x, a contradiction. No other exterior vertex can have height ≥4 by the W value bound. If k=3, the three four-neighborhoods cover at least nine (not necessarily all ten); hence the matching size is two or three. With three matched, x must avoid all three B_p neighborhoods, leaving at most one choice, and symmetrically y at most one. With two matched, write β0 and α0 for the unmatched sites. The three B_p neighborhoods miss α0, so cover exactly nine. Each of the three pairwise intersections is a singleton and the triple intersection empty (otherwise the union exceeds nine). Then x must meet β0 and avoid the two matched B_p; exactly two of β0's four A-neighbors are not in their neighborhoods. Similarly at most two choices for y. Thus at most four labeled (x,y) in all at this p.

## Bounding multiplicity without knowing the common negatives

Let t count height-three exterior vertices and D the blind set. By the two shore incidence moments, the four height populations are
~~~
(n0,n1,n2,n3)=(9−t,40+3t,30−3t,t).
~~~
Indeed Σi=100, Σbinom(i,2)=2binom(10,2)−10binom(4,2)=30. A height-three vertex has eight exterior neighbors of total height 20−5·3=5 (count two-step paths to A); at least three of them are blind. Distinct such vertices share at most two blind neighbors; hence t≤4, since t=5 leaves only four blind vertices with only four distinct triples and t≥6 leaves at most three.

Number R by height, putting r=#(R at height two); height three is excluded by W≥−2. Summing the b equation on A gives Σ_R i=8+k (p contributes k, the nine B-negatives contribute −36 and the required sum is −44). Consequently |R|=15, of which 7−k+r are blind, 8+k−2r height one and r height two. Let h=2+k−t−r count the blind holes D outside R, and C=R outside D. At x, as at y, the set R includes 4+[xy] of its neighbors, all bright, by b's positive equation (respectively b′'s). The ten exterior neighbors of x have total height 16: there are 14+9·2 two-step paths to A and 16 use a B middle. Since all ten have positive height, exactly 4+a_x have height one, where a_x is the number of height-three neighbors of x.

Consider two different edges or candidate inverses at the same f,p,x, with opposing labels y_i,y_j. Their b-fields are different (fixed f recovers the second field) and have the same full positives p,x. Their half-distance s′ is
~~~
s′=15−|R_i intersect R_j|+[y_i≠y_j] ≥ 11.
~~~
Thus their bright intersection has upper and lower bounds
~~~
|C_i intersect C_j| ≤ 4−(9−t)+h_i+h_j+[y_i≠y_j]
                     = 2k−1−t−r_i−r_j+[y_i≠y_j],
|C_i intersect C_j| ≥ 4+[xy_i]+[xy_j]−a_x−r_i−r_j.
~~~
The second counts just the intersection of height-one selections at x: each uses at least 4+[xy_i]−r_i of the 4+a_x slots. Equivalently
~~~
s′ ≤ 6+2k−t+a_x−[xy_i]−[xy_j]+[y_i≠y_j].
~~~
As a_x≤t, k=0,1 admit no repetition at x. At k=2 repetition requires different y, both nonneighbors of x, and s′=11. Exchanging shores gives the same restrictions at y.

For k=3, the root p is height three but not adjacent to x or y, so a_x,a_y≤t−1. With a common x and different y the bound gives s′≤12. The difference of these same-positive-pair fields is always unit (only private negatives), so absence of genuine 024 leaves s′=11. In the remaining possible duplicate at the **same x,y**, equality is necessary in both bounds, at x and at y. In particular xy is a nonedge, a_x=a_y=t−1, and the full bright intersection consists solely of height-one neighbors of both x and y. In achieving the lower bound at x every one of the r_i and r_j height-two sites selected by the two sources must neighbor x (otherwise the necessary number of their height-one selections increases). The analogous conclusion holds at y; the two selected height-two sets are disjoint since the bright intersection is entirely at height one. The actual common neighbors of x,y now include
~~~
(t−1) other height-three sites,
r_i+r_j height-two sites,
5−t−r_i−r_j common height-one sites.
~~~
Their total is four, impossible. This proves marked inverse uniqueness for every height.

At k=2 the two remaining shores each have at most eight sites since x,y miss p; the simplicity bound gives 64. At k=3 use the two-or-three matching analysis above. Thus if a single f occurs as a primary difference, it has in the entire graph at most
~~~
10(9−t) + 9(40+3t) + 64(30−3t) + 4t = 2370−171t
~~~
paying pairs. With no genuine 228 omit its first term, giving 2280−161t. These coarse counts can instead be coupled to the true transverse shortest 022 inventory for the repeated endpoints. For fixed f, each such unordered secondary same-positive-pair of fields pays **at most one** wedge among all roots and both shores: the full positive pair of the secondary fields consists of exactly one f-exterior p and exactly one A- or B-vertex. This determines p, which shore's endpoint is common, and whether to add f or subtract it from both to recover the two primary edges. No same-invoice uniqueness across different f is assumed.

Run `python3 -B verify.py` (standard library). These are groupwise restrictions on actual 226 pairs, not an exclusion of the entire L+226 palette.
