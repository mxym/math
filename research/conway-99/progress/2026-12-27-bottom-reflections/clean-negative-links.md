# All isolated negative 125 stars: a whole-population short-pair requirement

Zhang, Yongxian

A genuine 125 is a signed-unit field $Y$ with $AY=-4Y-2\mathbf1$ and squared norm 25; it has seven positive and eighteen negative sites. Distances below are squared, and “short” means at most 38. We count **every isolated vertex in the negative graph**, whether or not the other gate of a given square is also negative. This is a different ledger from signed-square-only incidences and must not be added to those charges as if disjoint.

## Key population

If the positive shore has $a=0,1,2$ edges and there are $h$ three-vertex path components on its negative shore, then the negative graph has $a+3$ edges and its only components are isolated vertices, single edges and three-vertex paths ([true 125 components](../2026-12-27-125-exact-nonunit-triple/)). Thus its number of isolated points is **exactly $12-2a+h$**. At every such point p the field equation says that the fourteen neighbors are two positive tips and twelve zero tips. A key remembers p and the unordered two positive tips. For each of the 99 roots its link consists of seven matched pairs. There are 8,316 nonmate keys and 693 mate keys in the whole graph. A field supplies any one key at most once.

For a fixed key let n fields use it, L be the sum of all their pair distances, and S their sum. Then $L=25n²-\|S\|²$. In addition to p and its link, the graph has 84 outside sites, naturally indexed by the unordered nonmate link-tip pairs: each such pair has the other common neighbor outside the closed star and every outside site has exactly two neighbors in the link. The known fifteen sites contribute $3n²$ to the norm.

## Full integer star and opposite-gate prices

Suppose first the two positive tips P are nonmates. Let M be their two mates. The exterior site z indexed by P is the other gate. Its value in each field is zero or negative, as a positive would induce a positive three-vertex path. Put $S(z)=-b$, $0\le b\le n$, *without* assuming all the signs at z are the same.

Among the remaining 83 sites of type PM, PR, MM, MR, RR (R the ten remaining link tips), the respective counts are $2,20,1,20,40$. Among the twelve exterior neighbors of z those counts are $c,2-c,y,2-c-2y,8+c+y$, with $(c,y)=(0,0),(0,1),(1,0),(2,0)$ covering all possibilities. Indeed exactly one neighbor-label of z involves each tip of P or M and two involve each remaining tip (apply the common-neighbor equation to that tip and z, accounting for the mates already in the root link). For the row vector $X=(1,\#P,\#M,[\sim z])$ of one site, summing $X S(v)$ over the 83 gives exactly
$$
        (-12n+b, -10n+2b, -4n, 4b-4n).
$$
The first entry is the total field sum minus the named stations; the next two use the field equation at the positive tips and their mates, respectively. For the last entry subtract both positive parents from $AS(z)=4b-2n$.

The checker stores only integer prices w. For each site and every integer s,
$$
 s²\ge (w\cdot X)s-\lfloor(w\cdot X)^2/4\rfloor .
$$
Summing these prices over the five actual bucket counts gives a rigorous lower bound for the outside squared norm. Subtract it and $b²$ from $22n²$ and round down to an even integer. All 180 prices are replayed directly for all $(n,b,c,y)$ at $4\le n\le9$; no numerical solve is used or required at verification. A pairwise-far family needs $L\ge20n(n-1)$. The only b **not excluded** by these prices are:

| n | admissible b by this test |
|---|---|
| 5 | 1–5 |
| 6 | 2–6 |
| 7 | 3–7 |
| 8 | 5,6,7 |
| 9 | none |

Thus a single nonmate key contains at most eight mutually far sources regardless of its other-gate signs. A family with all other gates zero has at most four, and one with all gates negative has at most seven. In rank 38, $n=7,b=3$ is also impossible: its table gives $L\le840$, so all distances would be 40, contrary to the [seven-vector residue Gram](https://github.com/mxym/math/commit/f46c5d4d994c89fb427fb75778073b048e65a0a6).

For a mate key, its two positive tips already see each other and the negative root. Their 24 exterior tip-labels have total $-12n$. At $n=5$ integer balancing gives squared norm at least $12(2²+3²)=156$ on these 24 alone, hence $L\le394<400$. Every mate key has far capacity at most four. These far caps, not upper bounds on entire families, hold at every rank.

## How often can one actual pair be charged?

Let the number of common keys for distinct fields Y,V be r. A root charged to this pair is negative and isolated in both, and the same two positive neighbors must be present in both. With k common positives, m common negatives, o opposite-sign overlaps and e common positive edges, necessarily
$$
 r\le\min(m,2\tbinom{k}{2}-e),\qquad d=50-2(k+m-o).
$$
The entire difference vanishes on the **closed** star of each charged root. These roots are an independent set. If r≥7, three noncommon positive sites in one source would each need at least six neighbors among the at most eleven uncharged negative sites; each two have at most two in common, giving a union of size at least twelve. Thus k≥5. If r≥9, even two noncommon positives require at least ten neighbors among at most nine, so k≥6. Seven common positives already identify the field by [positive-shore reconstruction](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c).

We prove **r≤9 at every rank, and r≤8 whenever genuine neutral 018 is absent**. For r≥9 we have k=6, $o\le2$, $m\ge r$, hence $d\le24$. A neutral difference with a double at v would translate by the appropriately signed physical station $d_v$ (square 23, product 14 in the chosen orientation) to a charge-one or minus-one field of square d−5<21, impossible. Thus the difference is a signed unit with $o=0, m=19-d/2$. The neutral minimum is 14. A Fano difference 014 cannot occur at six shared positives: [the two-source Fano geometry](https://github.com/mxym/math/commit/5f7b2739de2be6fb02cd50c6b195b894c07077da) requires two or three private positive sites in each source, without any common-key assumption. The only cases for r≥9 are therefore 016, 018, 020.

For a signed neutral unit with shores of size j and common internal edge number $e_0$, the two-height count gives
$$
  0\le j²-19j+99-5e_0-
   \sum_{v\text{ on both shores}}\binom{d_{\rm same}(v)}2 .
$$
Indeed the left nonnegative quantity is the sum of $(t-1)(t-2)/2$ over the exterior sites of equal height t into each shore, using $sum t=10j-4e_0$ and $sum\binom t2=j(j-7)-9e_0-\sum\binom{d_{\rm same}}2$ as in the reconstruction paper. For j=9,10 this gives at most one edge on **each** shore, unconditionally. When d=20 and r≥9, or d=18 and r≥10, every common negative is a shared isolated root, because $m=9,10$, respectively. Every negative edge of either field must then lie on one shore of the difference after removing the opposite field's private positive vertex. This is impossible with at least three negative edges per field.

For a true 016 the two shores are independent, with four cross neighbors per site. Its eight high exterior stations H have height two into each shore; 64 stations have height one, and eleven stations W are blind. These are the actual [016 core degrees](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701). Write $d_R(v)=|N(v)\cap R|$. Applying $A²=12I-A+2J$ to the indicator of one shore gives
$$
    d_H(w)=2+d_W(w)\quad(w\in W),\qquad
    d_W(t)=4+d_H(t)\quad(t\in H).
$$
For example a high station has two neighbors in each shore; the two on the opposite shore already contribute eight to its neighbor height sum fourteen, leaving six on its ten exterior neighbors. Therefore $e(W)=5+e(H)$. For adjacent w,w′ in W their H-neighbor sets share at most one point, giving $d_W(w)+d_W(w′)\le5$. In particular every W degree is at most four. An independent set in W cannot have ten points, since one vertex cannot cover five edges.

If nine shared roots are possible, they lie in W, as the difference vanishes on their stars. The other two W sites must each touch these nine: otherwise the other vertex could meet at most four edges (this also covers a possible edge between the two sites). Neither can be a common negative, because the nine shared roots are isolated in both negative graphs. No member of H can be a common negative either, since each sees at least four W points and hence at least two of those nine. There are eleven common negatives for d=16, leaving two exceptional common negatives outside the nine, both necessarily height one. All other negatives of either source are on a single independent 016 shore. To supply its at least three negative edges, the two exceptional points must be adjacent and each must see a negative on that shore (each sees at most one site there). The two adjacent exceptional negatives would both have negative degree at least two, impossible in an induced union of isolates, single edges and three-site paths. This excludes r≥9 at d=16. Together the cases prove the asserted two bounds.

The multiplicity can be sharpened by distance in the target supports: at d≥34 we have k≤4 by [the common-positive inequality](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c), d≤122−28k+2k²−10e (k=5 gives at most 32, k=6 at most 26), so $r\le6$ by the three-private argument. For a signed-unit difference, use in addition $m=(50-d)/2-k$. In particular at d=34,36,38 a physical pair costs at most **5,4,3** roots, respectively. Keeping $r\le 2\binom{k}{2}-e$ and the observed m can be stronger than any single unmarked constant.

## Whole-graph consequence

Let M be the total number of isolated-root incidences, A the true 125 population, E the sum of their positive-edge counts and H the sum of their negative-path counts. These are **genuine** quantities; H is not the raw path coordinate. Then
$$
 M=12A-2E+H=8A+4M_0+2M_1+H,
$$
where $M_j$ counts the sources with j positive edges. At each key form the graph joining short pairs. The union of these graphs uses a separate vertex copy per incidence; it has M vertices and independence number at most $K=8316\cdot8+693\cdot4=69300$. Its minimum vertex cover is at least M−K. More strongly, putting $s=\lfloor M/K\rfloor,t=M-Ks$, Turán's theorem for the complement gives at least
$$
 J(M,K)=K\binom{s}{2}+st
$$
different (root key, unordered short source pair) receipts. Equivalently this lower bound applies to the sum of the actual multiplicities r over all distinct pairs at d≤38. It is valid even without a rank or marking restriction.

On the two rank-38 fourth supports with 125 present and 230 absent, the [retained 221-coordinate population prices](https://github.com/mxym/math/commit/a878da3ff25bede940ef29f2cbb6b3ee9160a534) can be inserted without dropping their additional nonnegative terms. Already A≥15029 alone forces 50,932 marked close pairs across all keys. Using D≤141 without 228 and D≤158 with 228, and $A\ge14894+5U+26(259-D)$ for U the actual positive-charge 228 count, gives:

| support | A at least | M−69,300 at least | different (key,short pair) at least | different physical short pairs at least |
|---|---:|---:|---:|---:|
| no 228 | 17,962 | 74,396 | 79,492 | **9,937** |
| 228 present | 17,525 | 70,900 | 72,500 | **9,063** |

The last column uses the proved eight-use bound, not an injection. The values are conservative in populations with many independent positive shores, and are lower bounds on genuine short pairs, not on distinct neutral differences. Actual short pair stocks, particularly those on large common-positive or nonunit-difference classes, still need certified opposing upper bounds. No support is excluded by this result alone.

Run `python3 -IB clean-negative-links.py` (standard library).