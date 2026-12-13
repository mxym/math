# The 22-endpoint boundary: nine cubics, four degree-two rows and one leaf

Take 44 even binary words of length 21 and minimum distance at least ten, with exactly four unordered pairs at distance twenty. Append a constant column of ones to the ordinary sign matrix, giving $U$; put $U^\top U=44I+2P$ and $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Assume $K=68$. Delete the eight endpoints, leaving $Z$ with $E=25$ unordered pairs at distance twelve and exactly $h=22$ endpoints of pairs at distance eighteen.

Call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. By perimeter 42, H-pairs are disjoint, no arm meets an H-endpoint, and every vertex has at most four arms (their agreement five-sets are disjoint). Write $H$ for the H-endpoints and $W$ for the fourteen other rows. All degrees and neighbours not qualified otherwise refer to arms. Write $i,j,k,t,f$ for the counts of degrees zero through four in $W$, $T$ for the $t$ cubic vertices and $L=W\setminus T$. Degree-two rows are called K-rows.

Use $a=\tfrac12\sum_Z v$ with ordinary 21-place sign rows, $e=\|a\|^2$, $d_v=v\cdot a$. Write $p_v,q_v$ for mark and contact degrees. Write $A,x,B$ for the sums of mark degrees on $H,T,L$, $u=\sum_Tq_v$, $c$ for the number of unordered contacts within $T$. At a cubic let $l_v$ count neighbours in $L$ and $l=\sum_T l_v$. By Four108 at d4bf565dc8279714fbfb5506d689b38e16950fa1 Sections 1–2, and the local full marked test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2 ($E\le30$),
$$
 b=3i+2j+k-f,\qquad e=24-3b,\qquad A+x+B=108+3b,
$$
$$
 |d_v|\le\|a\|_1\le e,\qquad
 d_v=28-6\deg(v)-8[v\in H]-4p_v-2q_v,\qquad p_v\le l_v\ (v\in T).
$$
Here $a$ is integral. The constants use $h=22$, $2E=50$ and $K=68$. For $S=\sum_T v$ we have
$$
 \|S\|^2\le t(t-16)+12l-8c,\quad
 S\cdot a=10t-4x-2u,\quad u\le25+c .
$$
Indeed a sum over $t$ rows has baseline squared norm $t(20+t)$, with each unordered arm, mark or contact reducing it by 24, 16 or 8. There are $(3t-l)/2$ internal arms. In $u$ only internal contacts are counted twice.

**Proposition.** Under these assumptions $(i,j,k,t,f)=(0,1,4,9,0)$ is impossible. This is only the indicated one-leaf profile; other profiles at $e=6$ are not excluded by this proposition.

Assume this profile. Then $b=e=6$ and $A+x+B=126$. Also $l\le9$ is odd. The arm graph has girth at least six: triangles violate perimeter 42. A square has both diagonals at distance ten (siblings have disjoint agreement blocks), so the four sign rows sum to zero by their squared norm, forcing a contact from each of 32 exterior rows, too many. In a pentagon each coordinate has an odd number of agreements with no two consecutive, hence just one, contradicting 25 agreements in 21 places.

First let $l\le7$. Then $\|S\|^2\le21-8c$, so $0\le c\le2$. But $S\cdot a\ge90-4\cdot7-2(25+c)=12-2c$ and $(12-2c)^2-6(21-8c)=18+4c^2>0$, impossible. Thus $l=9$, using **all** nine available arm incidences of $L$ on cubics. In particular all four K-rows have two cubic neighbours (TT roots), and the leaf neighbours a cubic.

## 1. At most 96 marks counted at H-endpoints

Let $M$ and $C$ count marks and contacts within $H$. We have $M\ge A-63$, by subtracting the mark degree off $H$ from $A$ and dividing by two. With $V=\tfrac12\sum_H v$, the baseline $22(22+20)/4$ is reduced by eight per H-pair, four per mark, two per contact. Consequently
$$
 \|V\|^2=143-4M-2C.
$$
If $A\ge97$, then $M\ge34$ and $C\le3$. We show that the second bound forces $M\le30$.

The support $J_i$ of an H-pair consists of its three positions of agreement. For its half-sum $g_i$ a nonzero entry is the common sign there. An outside row has sum of distances to the pair $18+2m$ where $m$ counts mismatches with those signs. Necessarily $1\le m\le3$. With $m=2$ the distances are ten and twelve; any mark requires $m=3$ and at most one of the two distances is fourteen. For two H-pairs $i,j$, the number of cross contacts plus twice the number of cross marks is $1-g_i\cdot g_j$, by summing the four sign products.

From each contact inside $H$, discard one incident **pair**, taking a union if some choices coincide. This leaves at least eight H-pairs with no cross contacts among them. For each two of these, supports must intersect oddly: with an even intersection $1-g_i\cdot g_j$ is odd. Equal supports are impossible here:
* All three signs equal would give $1-g_i\cdot g_j<0$.
* Two differences would give two mismatches for both endpoints of one pair against the other, forcing contacts.
* An odd number of differences is impossible even **without** assuming absence of cross contacts. For each of the other 32 rows, mismatch counts against the two triples have opposite parities. One count is two, forcing a distinct contact for every row, more than 25.

Thus these at least eight triples meet pairwise in exactly one place. Without a common place each position belongs to at most three of the triples: choose one avoiding it and each triple containing it must meet the chosen one in a distinct position. Then a fixed triple meets at most six others, impossible. The at least eight triples therefore share a centre, with disjoint remaining places. Any other support avoiding the centre meets at most three of them. Disjointness forces a contact, giving at least five contacts, impossible. All eleven supports have the same centre.

A cross mark between H-pairs needs opposite centre signs. There is at most one mark per pair of pairs: if both endpoints of one pair were marked to the other pair, they would both disagree on its entire triple, forcing identical supports with three sign differences, already excluded. So a split of the eleven pairs by centre sign gives $M\le\lfloor 11^2/4\rfloor=30$. This contradicts $M\ge34$ and proves $A\le96$.

## 2. Four TT roots and a cubic deficit

TT roots have at most five marks by Four108 Section 3.2. Five would give $-6\le d_v=-4-2q_v$, hence $q_v\le1$, contrary to $25+q_v\ge29$ by 17dc727c78f5dce3092c7f088fc5aa443bf1f39e. A leaf has at most seven marks from $d_v\ge-6$. Put $r_v=l_v-p_v$ on $T$, $r=\sum_T r_v=9-x$ and let $n_4$ count four-mark TT roots. Then
$$
 B\le7+3\cdot4+n_4,\qquad n_4\ge98+r-A\ge2+r .
$$
Thus $0\le r\le2$.

Call a TT root regular if neither of its cubic neighbours is adjacent to the leaf. The local TT4 rule at eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1 (with leaf handling as in d830af2f6d528224493b83fed287ea21974a2b5c Section 1) says that at each regular four-mark TT root its two neighbours supply at least two weight units together. Their other four neighbours all have degree two or three, as required. The weight of one incidence from a cubic $v$ is zero for $r_v=0$, one for $r_v=1$ and $l_v\ge2$, and two otherwise. A cubic supplies to at most $l_v$ such roots, for total at most $3r_v$. There are at most two exceptions, via the leaf's neighbour. Thus $n_4\le\min(4,2+\lfloor3r/2\rfloor)$. The three values $r=0,1,2$ respectively force $n_4=2,3,4$ and **$A=96$**.

Each H-pair has at most nine marks, so there are at least eight nine-mark pairs, by 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4 and its inputs. If $r=2$, $x=7$ and some nine-mark pair has no marks to $T$. Thus $T$ lies outside its anchor (pair plus all marked rows). The exterior inequality there gives
$$
 F(T)=u-18-c\le E-23=2 .
$$
Hence $S\cdot a\ge90-4\cdot7-2(20+c)=22-2c$ while $\|S\|^2\le45-8c$ forces $0\le c\le5$. This violates Cauchy:
$$
 (22-2c)^2-6(45-8c)=114+4(c-5)^2>0 .
$$

## 3. The necessary isolate and its complement

For $r=0,1$ the upper bound $2+\lfloor3r/2\rfloor$ is attained. Thus **two** distinct four-mark TT roots must be exceptional, both adjacent to the cubic neighbour of the leaf. Together with the leaf these use all three of that cubic's incidences; it is isolated within $T$.

The graph on $T$ has $(27-9)/2=9$ edges. Removing the isolate leaves a graph on eight vertices with nine edges, not assumed connected. It contains at least two distinct simple cycles: a spanning forest on eight vertices has at most seven edges, and each additional edge gives a distinct fundamental cycle. Girth six prevents disjoint cycles or cycles with only one common vertex on eight vertices. Two distinct cycles sharing at least two vertices contain a theta: choose along the second cycle a segment between consecutive vertices on the first with some edge not on the first. Its distinct endpoints split the first cycle into two paths; these and the chosen segment are internally disjoint.

For the three positive lengths $a_1,a_2,a_3$ of those paths, each pair sums to at least six. Therefore the theta needs at least nine edges. All nine available edges are used, each pair sum equals six, and the three lengths are $3,3,3$. This uses $2+3\cdot2=8$ vertices, leaving no other component or additional isolate. Its diameter is three: on two different length-three paths, the distances via the common ends sum to six.

All four K-rows have two distinct cubic neighbours. The one isolated cubic is already incident to the leaf and two such K-rows, so the other two K-rows each join two vertices of the theta. These vertices are connected within the theta by a path of length at most three; adding the two arms through the K-row gives a cycle of length at most five, impossible.

This proves the proposition. The optional **sh replay.sh** checks the small integer ranges with Python 3.10+ and assertions enabled. The cited prior theorems are not rerun.

Reproduction archive: `binary-a21-k68-22-ends-nine-cubics-20261213.zip`, SHA-256 `4b750cf8f35906f88a18b6b558471e2455e5ea51c63f472cab4066c6b93c73ca`.
