# Eight H-pairs, ten cubics and ten degree-two rows: a lower bound on marks

Let an even binary code of length 21, minimum distance at least ten and size 44 have exactly four unordered distance-twenty pairs. Append a constant column of ones to its sign matrix, giving $U$, and write $U^\top U=44I+2P$, $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Suppose $K=68$. Remove the eight paired endpoints, leaving $Z$ with exactly $E=25$ unordered pairs at distance twelve and $h=16$ endpoints of pairs at distance eighteen.

In $Z$, call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs; all other distances are ten. H-pairs are disjoint and incident with no arms by the perimeter bound 42 on triangles. Let $H$ be their endpoints and $W$ the twenty other rows. Degrees $\delta_v$ and neighbours are in the arm graph. Incident agreement five-sets are disjoint, so $\delta_v\le4$ and siblings have distance ten. The girth is at least six by 9c3c0f39cd16cc11f7d2d81999f430e1ad48347d Section 1, whose girth argument uses $E=25$, not the number of pairs.

Let $i,j,k,t,f$ count degrees zero to four in $W$. Denote the cubics by $T$, the remaining rows of $W$ by $L$, degree-two rows by K-rows. At a cubic $v$ let $l_v$ count neighbours in $L$, with $l=\sum_T l_v$. On ordinary 21-place signs write $a=\frac12\sum_{v\in Z}v$, $e=\|a\|^2$. Let $p_v,q_v$ denote mark and contact degrees; write $A,x,B$ for mark-degree sums on $H,T,L$ respectively. The per-row identity and Four108 Section 1 at d4bf565dc8279714fbfb5506d689b38e16950fa1 give
$$
 d_v=v\cdot a=28-6\delta_v-8[v\in H]-4p_v-2q_v,\quad |d_v|\le\|a\|_1\le e,
$$
$$
 b=3i+2j+k-f,\qquad e=30-3b,\qquad A+x+B=90+3b .
$$
Indeed $a$ is integral; the four-pair identities before substitution are $3b+h+2E+e=130-K/2$ and $A+x+B=25+K/4+3b+3h$.

The following local inputs are used with the same four removed pairs:

* $p_v\le l_v$ on $T$, by Four108 Section 2 when $p_v\ge2$ and the full marked test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec for $p_v=1,l_v=0$ ($E\le30$).
* Every H-pair has at most nine incident marks. The mark norm bound gives at most ten and the exterior test at 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2 for an empty set at ten would require $0\le E-27$. Hence $A\le72$.
* A K-row joining two cubics is TT, and TT4 means such a row with four marks. It is regular if the four further neighbours of its two cubic neighbours all have degree two or three. At a cubic put $r_v=l_v-p_v$, $r=l-x$ and
$$
 \kappa_v=\begin{cases}0&r_v=0,\\1&r_v=1,\ l_v\ge2,\\2&\text{otherwise}.\end{cases}
$$
At a regular TT4 the two cubic neighbours supply weights summing to at least two (eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1). The required distinctness follows from the girth. The total weight over incidences directed to $L$ is $R=\sum_T l_v\kappa_v\le3r$, since $l_v\kappa_v\le3r_v$ individually.

**Conditional theorem.** Suppose further that $(i,j,k,t,f)=(0,0,10,10,0)$. Then
$$
 69\le A\le70,\qquad l\in\{16,18,20\},
$$
and $l=16$ requires $A=70$. These are only necessary conditions. In particular neither remaining mark total is claimed to be realized or excluded. This note does not need any separate profile reduction.

Run **sh replay.sh** for the elementary integer checks (Python 3.10+, sha256sum and cmp, assertions on). It does not rerun the earlier geometric obstructions.

## 1. At least three nine-mark anchors

Here $b=10$, so $e=0$ and $A+x+B=120$. The second application of 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4 applies verbatim: four deleted pairs, zero sign sum in $Z$, $E\le25$, sixteen H-endpoints and the other twenty rows split as ten cubics and ten K-rows. It gives $A\le70$.

On a cubic $q_v=5-2p_v$ and on a K-row $q_v=8-2p_v$. Thus $B\le40$, and all TT4 are regular and have zero contacts. Write $n$ for the number of TT and $n_4$ for the number of TT4. Each of the ten K-rows contributes at most one to $l$ unless it is TT. Among the $n$ TT, those not TT4 have at most three marks. Consequently
$$
 n\ge l-10,\qquad B\le40-n+n_4,\qquad
 n_4\ge B-40+n\ge70-A+r .
$$
In particular $3r\ge R\ge2n_4\ge2(70-A+r)$, whereas $x\ge80-A$ and $l\le20$ give $r\le A-60$. Thus $2(70-A)\le A-60$, proving $A\ge67$.

There are eight H-pairs. Since each has at most nine marks, at least $A-64\ge3$ are H9 (pairs with nine marks). For each such pair the anchor consists of its two endpoints and nine marked rows. Every subset $D$ exterior to that anchor satisfies
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23=2
$$
by 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2, with the same four deleted pairs; $c(D)$ counts unordered internal contacts. A set in $W$ with total mark degree below the number of H9 misses some anchor, since each mark can account for at most one such pair.

No cubic has zero marks: otherwise it is exterior with $q_v=5$, contradicting the bound for a singleton. Hence each cubic has one or two marks. Since $p_v\le l_v$, the graph induced on $T$ has maximum degree two.

## 2. Weight spent at isolated cubics

Let $z$ count isolated vertices of the graph induced on $T$ and $u$ count the one-mark vertices among these isolates. Directly:
$$
 R=2r+z+u .
$$
In fact the only possibilities are
~~~
l_v   p_v   r_v   kappa_v   l_v kappa_v - 2 r_v
  1     1     0       0              0
  2     1     1       1              0
  2     2     0       0              0
  3     1     2       2              2
  3     2     1       1              1
~~~

We claim the sharper bound $R-2n_4\ge2u$. The left side counts all incidence weights not directed to TT4, plus the excess beyond two at each TT4. All contributions are nonnegative.

* Each one-mark isolate has three K-neighbours. If any is not TT4, its unused incidence from this isolate alone has weight two. Such charges at distinct isolates are on distinct incidences even if the K-row agrees.
* Otherwise the three K-neighbours are TT4. Apply the **local theorem** of 70aeaf7117e63ab5d1e2200ab5affd506da4e9fc, not its application to a different profile. It requires exactly the four deleted pairs; a one-mark cubic with at most three contacts; three TT4 neighbours with at most one contact each; and, for the forbidden configuration, a saturated cubic on the far side of one of them whose other neighbours are cubics or K-rows. Here the cubic has exactly three contacts, the TT4 have none, all far neighbours are cubic, and every neighbour of any such cubic is a cubic or a K-row. There is no energy assumption in this local theorem. Relabelling the three TT4 in turn shows that **each** far cubic is unsaturated. Its weight is therefore at least one. At any such TT4 the isolate supplies two, so at least one unit of excess can be charged to this isolate. If two such isolates share the TT4 it has weight four and excess two, enough for both. Thus this case yields three units per isolate, of which we need only two.

The two cases charge different resources. Hence
$$
 2(70-A+r)\le2n_4\le2r+z-u,\qquad z-u\ge2(70-A). \tag{1}
$$

## 3. The path-size bounds

There are $(30-l)/2\ge5$ edges on $T$. With maximum degree two, at least five nonisolates are needed, and equality would force a five-cycle, forbidden by girth. Thus $z\le4$. This excludes $A=67$ by (1).

Now $A\ge68$, so there are at least four H9. Three consecutive one-mark cubics are impossible. Their total mark degree three misses some H9 anchor. Each has $q_v=3$ and there is no contact among them, since the outer vertices are siblings. This gives $F=3>2$. A vertex of degree two in the induced graph has $l_v=1$, hence one mark. So the induced graph has no cycle and no path component of five or more vertices: the latter has at least three consecutive internal vertices.

Let $m$ count path components including isolates. The edge count gives $m=10-(30-l)/2=(l-10)/2$. Each component has at most four vertices, so $3\le m\le5$. With $z$ isolates,
$$
 10\le z+4(m-z)=4m-3z .
$$
For $l=16,18,20$ respectively we obtain $m=3,4,5$ and $z\le0,2,3$. In all cases $z\le3$, excluding $A=68$ by (1). For $l=16$ even $A=69$ is impossible. This proves the conditional bounds.

Reproduction archive: `binary-a21-k68-25-contacts-eight-h-pair-marks-20261213.zip`, SHA-256 `32ee47d73d63dedb30276a84892a967817144b21afe76a8ac45941c81699ccd9`.
