# Twelve distance-eighteen pairs are impossible at the 68/25 boundary

**Theorem.** Let an even binary code of length 21 and minimum distance at least ten have size 44 and exactly four unordered distance-twenty pairs. Append a column of ones to the ordinary sign matrix, giving $U$, with $U^\top U=44I+2P$ and $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Suppose $K=68$. Delete the eight paired endpoints, leaving 36 rows $Z$ with exactly $E=25$ unordered distance-twelve pairs. Then $Z$ cannot have exactly twelve distance-eighteen pairs.

This is only the $h=24$ case under these assumptions, not an upper bound on the code size or a reduction in the contact threshold. Run **sh replay.sh** (Python 3.10+, GNU C++20, assertions on, sha256sum and cmp). It checks the short arithmetic and repeats the relevant seven old graph certificates, including the actual rows and the complete signed-triple test. No new graph family, floating-point solver or external files are used.

## 1. Six cubics and six rows of degree two

Assume the contrary. Inside $Z$, call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms and H-pairs. All remaining distances are ten. By the perimeter bound 42 on triangles, H-pairs are disjoint and no arm meets their $h=24$ endpoints. The other twelve rows form $W$. Degrees $\delta_v$ and neighbours refer to arms. The agreement sets with arm-neighbours are disjoint five-sets (two neighbours are at distance at least ten), so the degree is at most four and siblings have distance ten. The arm graph has girth at least six by 9c3c0f39cd16cc11f7d2d81999f430e1ad48347d Section 1: there is no triangle, a square forces 32 external contacts, and a pentagon would have only one edge agreeing at each position, contradicting 25 agreements. That argument only needs $E=25$ here.

Put $b=36-\sum_W\delta_v$, even. By the four-deleted-pair identity of Four108 Section 1 (d4bf565dc8279714fbfb5506d689b38e16950fa1),
$$
 3b+h+2E+e=130-K/2,\qquad e=\left\|\tfrac12\sum_Z v\right\|^2.
$$
Thus $3b+e=22$ and $b\le6$. In the following, all signs are in the original 21 coordinates. Put $S=\sum_W v$. Let $R$ be the number of contacts plus twice the number of marks within $W$, and $r_v$ the corresponding count incident to $v$ within $W$. There are $(36-b)/2$ arms. The baseline sign product one for a distance-ten pair decreases by 4, 8 or 12 at a contact, mark or arm, respectively. Hence
$$
 \|S\|^2=12\cdot32-12(36-b)-8R\le24-8R,\qquad
 v\cdot S=32-12\delta_v-4r_v.
$$
The entries of $S$ are even; hence $|v\cdot S|\le\|S\|_1\le\|S\|^2/2\le12-4R$. A row of degree at most one would give at least $20-4R$, and one of degree four would give at most $-16$. Thus every row has degree two or three. If $b\le4$ then the norm cap forces $S=0$ and $R=0$, whereas neither degree gives $32-12\delta_v=0$. So $b=6$, and the twelve degrees sum to 30. There are six cubics $T$ and six degree-two rows $L$. In particular $e=4$; no result requiring $e\le2$ is invoked.

Write $S_T=\sum_T v$, $S_L=\sum_L v$ and $l$ for the number of arms joining the two sets. The counts of arms inside the two classes are $(18-l)/2$ and $(12-l)/2$, so $l$ is even and at most twelve. We have
$$
 \|S_T\|^2\le156-12(18-l),\quad
 \|S_L\|^2\le156-12(12-l),\quad
 S_T\cdot S_L\le36-12l.
$$
The first bound excludes $l\le4$.

## 2. At $l=6$ the same coordinate would agree on two incident arms

Here $\|S_T\|^2\le12$, so $\|S_T\|_1\le6$. For a row $v$ of $L$ with $s$ neighbours in $T$,
$$
 -6\le v\cdot S_T\le6-12s .
$$
Thus $s\le1$, and $\sum_L s=6$ forces $s=1$ at **every** such row. All these products are $-6$. Therefore $\|S_T\|_1=6$ and $\|S_T\|^2=12$. There are precisely three nonzero coordinates, each of absolute value two, and every row of $L$ is opposite to $S_T$ in all three.

The squared norm reaches its arm-only cap, so there is no contact or mark within $T$. If a cubic $u$ has $d$ neighbours in $T$, then $-6\le u\cdot S_T=26-12d\le6$. This forces $d=2$ and product $+2$. Thus $u$ agrees with $S_T$ in two of the three special positions and is opposite in the third.

Take any $v\in L$. It has exactly one neighbour $u$ in $T$ and one neighbour $v'$ in $L$ since $\delta_v=2$. On the third position just specified for **this** $u$, all of $u,v,v'$ are opposite to $S_T$. In particular $v$ agrees with both of its arm-neighbours there, contradicting the disjointness of the incident agreement sets.

## 3. At $l=8$ a weighted sum forces the wrong incidence count

There are five arms inside $T$, two inside $L$, and eight between. For $B=2S_T+S_L$ the preceding bounds give
$$
 \|B\|^2=4\|S_T\|^2+\|S_L\|^2+4S_T\cdot S_L
 \le 4\cdot36+108+4(-60)=12 .
$$
A contact within $T$ reduces the right hand side by 32, one between the two classes by 16; a mark costs twice as much. There is therefore no contact or mark **within $W$ incident to $T$**. The argument does not need to rule out a contact inside $L$.

At a cubic $v$ with $l_v$ neighbours in $L$, the two products are exactly $v\cdot S_T=26-12(3-l_v)$ and $v\cdot S_L=6-12l_v$. As $B$ has even entries, $|v\cdot B|\le6$, but
$$
 v\cdot B=2(26-12(3-l_v))+6-12l_v=-14+12l_v.
$$
For $l_v=0,1,2,3$ the values are $-14,-2,10,22$. Only $l_v=1$ can occur, giving $\sum_T l_v=6$, not eight.

## 4. The actual rows at $l=10,12$

Use Four84 Sections 4.1–4.2 (3101c24304c60ec369cbfba553f5e816e3ec5ddc), **not its energy or its terminal contact budget**. The inputs are $(t,k,g)=(6,6,1),(6,6,0)$ with $g=(12-l)/2$ the number of arms internal to $L$.

**Graph coverage.** No component consists of degree-two rows alone, since $g\le1$. Suppress every path through degree-two vertices. Each resulting edge has expanded length at most three, with at most one length three. Girth six excludes loops and parallel edges. The compressed graph is simple cubic and connected: each component would need at least four of the six cubic vertices. The original cubic.py, cases(6,6,g), labels vertices by discovery, choosing each needed set of neighbours from already discovered later vertices with room and a consecutive block of new vertices. Identifications use actual relabellings. Assign $g$ edges length three, $6-2g$ other edges length two and the rest length one. Test every simple cycle of at most five edges for expanded length at least six. The four graphs at $l=12$ and three at $l=10$ are indices 0–6 of the original list.

**Actual columns.** Translate the first row to zero. A column is a cut whose agreeing edges form a matching, by the incident agreement condition. Try all $2^{11}$ normalized columns directly. Their multiplicities total 21 and give five agreements per arm. Every nonedge has eleven agreements minus a slack in $\{0,2,4\}$ since its distance is ten, twelve or fourteen. The original verify.py checks one integral price for each graph. All generator prices are nonnegative. A negative target price excludes four graphs. At zero target all variables with positive price vanish; rational elimination with the original integer domains and a direct distance check recover exactly three actual lists of twelve rows up to the column order. Any column isometry is applied to the remaining rows as well. These three lists are compared word-for-word to rows.txt, SHA-256 b275cc795418bc6faf9319183f16e3e5df8e7bb9a3ba65e9158114e0b55e803f, as fixed in Four84 STRUCTURE. Each has fifteen arms and **no internal contacts**.

**Signed triples.** Use 939862e5c53201c2af02dfa12acd396255e9106e Section 1, “Old arm lists”. For each H-pair its signed half-sum $g_i$ has support the three agreement slots. On them a row of $W$ with $m$ mismatches has distances to the pair summing to $18+2m$. Hence zero mismatches are impossible and two cost one contact. Between two H-pairs, the sum of the four cross defects $(d-10)/2$ equals $1-g_i\cdot g_j$. Identical signed triples cannot recur. Even intersection of supports costs a contact by parity, since cross distances are ten, twelve or fourteen. Equal supports with two differing signs cost at least two contacts, one per endpoint of the second pair by the mismatch rule. These charges are disjoint, assessed once per triple against $W$ and once per pair of triples.

The old triples.cpp chooses twelve distinct triples, branching on the first selected candidate in current increasing cost order. After adding its pair charges against all later candidates it re-sorts. If the number still needed times the least available cost exceeds the remaining budget, there is no solution. Since there are no internal contacts, the actual allowable charges are at most 25, contained in the looser old test of 28.

| $l$ | graph | triples | tested ceiling | nodes | hits |
|---:|---:|---:|---:|---:|---:|
| 12 | 0 | 1431 | 28 | 26598 | 0 |
| 12 | 3 | 1431 | 28 | 45502 | 0 |
| 10 | 6 | 1434 | 28 | 40602 | 0 |

This proves the theorem. The seven prices in dual7.txt are the first seven lines of Four84's decompressed dual.txt (full SHA-256 7a96c369f78c5dbbeb56af51f87b68985522a5df5e13b5e101f0354ccdd51ab8). The file TRIPLES is the original receipt from 939862e5…; only its first three lines pertain to this proof and are replayed here.
