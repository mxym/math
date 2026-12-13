# Four distance-20 pairs at energy 68: a two-sided chain rank bound

**Theorem.** Let 44 even binary words of length 21 have minimum distance at least ten. Adjoin a column of ones to their sign rows to obtain $U$; put $U^\top U=44I+2P$ and $K=\sum_{i<j}P_{ij}^2$. Suppose exactly four pairs have distance twenty and **$K=68$**. Delete the eight endpoints, leaving 36 words $Z$. Then $Z$ has at least **eight unordered pairs at distance twelve**.

The previous theorem (9eb806708f9daf38c888d2df1c9df04d687a7703) bounds $K$ by 68 under the four-pair assumption. The new bound on contacts is for **equality**, not every energy. It is not an exclusion of four pairs, or of a 44-word code.

We use an upper bound on binary nullity after suppressing chains, rather than enumerating all possible arm graphs. Section 4 gives a separate forbidden-subgraph result, not needed for the theorem.

## 1. Setup and exact scope of the inputs

Assume $0\le E\le7$ unordered contacts in $Z$; put $q=2E$. Distances twelve, fourteen, sixteen and eighteen in $Z$ are contacts, marks, arms and H-pairs. Their degrees are $q_v,p_v,\delta_v,\eta_v$ respectively. Let $H$ comprise the $h$ H-endpoints and $W$ the other $w=36-h$ vertices. On $W$, let $i,j,k,t,f$ count arm degrees zero through four. Call degrees one, two and three leaves, K-rows and cubics. Let $T$ denote the cubics and $l=\sum_{v\in T}l_v$ count their incidences to lower-degree neighbours.

Use Four108 Sections 1–2, d4bf565dc8279714fbfb5506d689b38e16950fa1, **before** its extra energy bound. These give, with $a$ half the sum of ordinary sign rows in $Z$,
$$
 e=\|a\|^2,\quad b=3i+2j+k-f,\quad
 e=96-h-3b-q,\quad P_*=\sum p_v=42+3b+3h,
$$
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,\quad\sum d_v=2e .
$$
In fact the constants are $130-K/2$ and $25+K/4$. A degree-four vertex is unmarked and is the centre of an isolated four-star. H-endpoints have no arm. The arm graph has girth at least six: triangles violate the perimeter bound, squares have zero sign sum and so force contacts to the 32 remaining words, and in a pentagon each column would give an odd number of pairwise nonconsecutive agreements, hence one, inconsistent with 25 total agreements.

We use the following **local** results. No numerical profile or energy-specific exclusion at $K=76$ is assumed.

* Each H-pair has at most eight marks: Four108 Section 3.4 and Four100 Section 3.1 at the same commit, since $q\le14\le24$.
* At arm degrees zero, one and two the mark caps are 15, 10, 6. A cubic satisfies $l_v\ge1$, $p_v\le l_v$, and if marked without a leaf neighbour then $p_v=1,l_v=3$. Use Four108 Section 2 and Four92 Section 2.1, abd63f2778a88ced18a538cff535ec18a175ae85, at $q\le18$.
* Three marks at a cubic with exactly one leaf neighbour are impossible by Section 2 of 4c035ccd25a66d6062e38ec267134a21cc063512, archive 702a64debcfdca00bdbf9d182e2e3ce69f48f922523623a3d2a15cee0c0ac8f8. This is its 20-clean-row test for $E\le7$, with no energy input.
* A K-row with at least five marks touches a leaf: low and k52 at 79704e48c0362e6cb909b9407c01e3787bf8878d, archive 52061eefdd5d97ad3fe88d70c1c4d371dfb8e6e41d2b8ca0aa30fe6c4c2096f5, at $E\le7$. A K-row with exactly four marks cannot have two cubic neighbours by the TT4 test of Four84 Section 2.2 at 3101c24304c60ec369cbfba553f5e816e3ec5ddc. On removing its $z'$ exterior root contacts temporarily, the eleven anchors with $c'\le4$ contacts leave $n=25-z',Q=E-z'-c'$ satisfying $n-Q\ge5+c'$ and $2n-Q\ge28+c'$ since $z'\le E$. Truncation at clean size 23 and recovery of removed exterior rows apply as in that test.
* Use the closed-star bounds of Four100 Section 2 at d4bf565…, and the **binary rank inequality only** of cc1e11be565f7820e0edc713f081c16d85e51cfe Section 3 (archive 228e29fd59fbefd04e4b1ed62c56f670129f3e8795293d000e355d445677cd2c). These are structural. We spell out their application below.

## 2. Arithmetic domain

Let $A,x,B$ be mark sums on $H,T,W\setminus T$ and $y,u,Q$ their contact sums. So $A+x+B=P_*$ and $y+u+Q=q$. Put
$$
 N=j+2k-4f,\quad R=N-l,\quad
 z=\#\text{ K-leaf arms},\quad d=\#\text{ leaf-leaf arms},
 \quad J=j-4f-z-2d .
$$
Outside four-stars, $R$ counts the free lower incidences left after attachments to cubics; $J$ counts direct cubic-leaf arms. Apply
$$
\begin{split}
 L&=\min\{i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor),
 \lfloor(22j+28i+\sqrt{e(i+j)(i+j+20)})/4\rfloor\},\\
 C&=\min\{t+J,\lfloor(l+4J)/3\rfloor,l-t+J\},\qquad F=\min(k,R-z-2d),\\
 G&=3k+F+\min(z,F)([e\ge4]+[e\ge8]),\qquad
 A\le4h,\quad x\le C,\quad B\le L+G .
\end{split}
$$
Here $L$ bounds the total number of marks on isolates and leaves, first pointwise and then by Cauchy. A cubic with $s_v$ leaf neighbours satisfies
$p_v\le1+s_v,\ 3p_v\le l_v+4s_v,\ p_v\le l_v-1+s_v$
by the cited tests, giving $C$. Each K-row with at least four marks requires a lower incidence at that row; at most $R-z-2d$ such incidences are available. Five marks require a leaf and $e\ge4$, six likewise $e\ge8$, giving $G$.

Put $n_0=i+j,\ m'=n_0+\min(z,F)$. Use the joint norm test
$$
 (4(P_*-4h-C-3k-F)-22j-28i)_+^2
 \le e\max\{n_0(n_0+20),m'(m'+20)-24(m'-n_0)\}.
$$
Indeed take the isolates, leaves and all $b'$ K-rows with at least five marks. The remaining K-rows have at most $3k+F-4b'$ marks. The selected rows include at least $b'$ internal arms, so their squared sum norm is at most $(n_0+b')(n_0+b'+20)-24b'$. Use Cauchy and convexity over $0\le b'\le\min(z,F)$.

Let $r,c,v$ count contacts within H, crossing, and within W, respectively. Thus $c=y-2r,\ v=E-y+r$. For $s=h/2$ and $\tau(n,b)$ the sum of $\binom{m_i}2$ on $b$ parts of sizes as equal as possible totalling $n$, take $d_2$ least with $\tau(s-d_2,5)\le r$, and $d_3\ge d_2$ least with $\tau(s-d_3,4)\le r$ or $2(s-d_3-5)\le r$. The closed-star inequalities are
$$
 kd_2\le3c,\qquad kd_2+td_3\le 3c+\min(u,c).
$$

For each class in the next table require $R_0\ge0,\ |D|\le e\cdot\text{size},\ D^2\le eR_0$. The second column is its sum of $d_v$; the third bounds the squared norm of its sign sum. These use $n(n+20)-8\sum D_{ab}$ for $n$ rows with internal unordered defects $D_{ab}=(d(a,b)-10)/2$. A mark sum $B$ in a class forces at least $(2B-P_*)_+/2$ internal marks and a contact sum $Q$ at least $(Q-E)_+$ internal contacts.

| Class | $D$ | $R_0$ |
|---|---|---|
| $H$ | $D_H=20h-4A-2y$ | $h(h+4)-8(2A-P_*)_+-8r$ |
| $W$ | $2e-D_H$ | $w(w-16)+12b-8(P_*-2A)_+-8v$ |
| $T$ | $D_T=10t-4x-2u$ | $U_T=t(t-16)+12l-8(u-E)_+$ |
| $W\setminus T$, size $n=w-t$ | $D_N=2e-D_H-D_T$ | $U_N=n(n+20)-12(j+2k+4f-l)-8(2B-P_*)_+-8(Q-E)_+$ |

The sum vectors in the last two classes have inner product at most $tn-12l$, hence by projecting off $a$ require
$$
 (D_T D_N-e(tn-12l))_+^2\le(eU_T-D_T^2)(eU_N-D_N^2).
$$
At $e=0$ use this last formula as written; both $D$ values already vanish.

File screen.py tries every even $0\le h\le36$, every nonnegative degree count tuple summing to $36-h$ with $j\ge4f$, $b$ even, $e\ge0$. Use integers $t\le l\le\min(3t,N)$ of the parity of $N$,
$0\le z\le\min(j-4f,2k,R/2)$ and $0\le d\le\min(\lfloor(j-4f-z)/2\rfloor,R/2-z)$. Try $A,x,y,u$ throughout their nonnegative ranges with $B,Q$ determined, and $\max(0,y-E)\le r\le\lfloor y/2\rfloor$. All survivors have $i=d=0,\ z\le1$. If $f>0$, they have $(f,j,k,t)=(2,8,0,0)$.

## 3. Two-sided rank subtraction on chains

Let $M=I+\operatorname{Adj}$ over $\mathbf F_2$ on arms alone on $W$ and $\nu=\dim\ker M$. Necessarily
$$
 \nu\ge D_0=14-E-v+\min(2,\lceil r/3\rceil).
$$
This is the cited binary rank inequality: the Gram of labels $(1,|x|/2\bmod 2,x)$ for even binary words has rank at most 22, with entries $1+d(x,y)/2\bmod2$. Delete at most $c$ H-endpoints of crossing contacts. The H-block has nullity at most $r$, improved to $\lfloor2r/3\rfloor$ unless it has a two-vertex component, in which case a nonzero radical difference reduces the rank cap to 20. Inserting $v$ contacts on $W$ changes rank by at most $2v$. These facts yield $D_0$ without an energy assumption.

Two separate four-stars have $\nu=2$, since on each star the homogeneous equations set all values equal. Now assume $f=0$. Suppress the degree-two chains. Set aside any pure cycles (each contributes at most two to $\nu$ by second-order recurrence). No path joins two leaves since $d=0,z\le1$: such a path with an inner vertex would use two K-leaf arms. The $J$ direct cubic-leaf arms and exactly $z$ indirect cubic-leaf chains use $J+z$ of the $l$ incidences, leaving
$$
 m=(l-J-z)/2
$$
chains with cubic endpoints and at least one inner vertex. They include possible loops or parallel edges; direct cubic-cubic arms are not counted in $m$. Bridges are allowed, and no connectivity is assumed.

### 3.1. The block matrix

Along any chain with $a'$ inner vertices the values in a kernel vector satisfy
$$
 w_{i+1}=w_i+w_{i-1},\qquad
 (w_0,w_1,w_2,w_3,\ldots)=(\alpha,\gamma,\alpha+\gamma,\alpha,\ldots).
$$
For a cubic-to-cubic chain with $a'\not\equiv2\bmod3$, $\gamma$ is determined by its endpoints. When $a'\equiv2$, the endpoints have to agree; the variable $\gamma$ then contributes with coefficient one in each endpoint equation (the value on the last inner vertex is $\alpha+\gamma$). A loop therefore gives at most one free variable and no equality between distinct terminals. Each direct leaf value equals that of its neighbour. For the one possible indirect leaf, starting at the leaf gives the sequence $(\beta,\beta,0)$ repeated. The cubic value either determines $\beta$, or is constrained to zero and creates one free variable with coefficient one in that cubic equation.

Let $s$ be the number of **nonloop** cubic chains with $a'\equiv2$, and let $B_0$ be their $t\times s$ unsigned binary incidence matrix. Append to $B_0$ a unit column when an indirect leaf requires a zero value; call the resulting matrix $B_1$. Up to the pure cycles the reduced system has variables (cubic values, free nonloop and leaf variables, free loop variables) and block matrix
$$
 \begin{pmatrix}
 D & B_1 & 0\\
 B_1^\top & 0 & 0
 \end{pmatrix}.
$$
Here $D$ incorporates all remaining terminal contributions, including direct cubic arms. The lower equations enforce endpoint equalities and the possible zero constraint. If $\rho=\operatorname{rank} B_1$, this block matrix has rank at least $2\rho$: take $\rho$ independent columns of the middle block, then $\rho$ columns of the first block whose lower projections are independent. An appended unit column increases rank by one since the original columns have even weight. Hence even counting its additional variable the indirect leaf cannot increase our upper bound. With $L_0$ loops, $C_0$ set-aside cycles, and $r_0=\operatorname{rank} B_0$, we get
$$
 \nu\le t+L_0+s-2r_0+2C_0 .
$$

On the graph of the $s$ columns of $B_0$, every connected component on $n'\ge2$ vertices has rank $n'-1$ by its spanning tree and even parity. It has at most $3n'/2\le3(n'-1)$ edges even with multiplicities. Thus $r_0\ge\lceil s/3\rceil$. Also at least $x-J$ cubics have an incidence to a K-row: without one $p_v\le l_v=s_v$, and otherwise $p_v\le1+s_v$ with $\sum s_v=J$. At most $2(m-s)+z$ such cubics can fail to meet a column of $B_0$. Use
$$
 r_0\ \ge\ \max\left\{\lceil s/3\rceil,\left\lceil\frac{x-J-2(m-s)-z}{2}\right\rceil\right\}
$$
by $n'-1\ge n'/2$. Isolated cubic vertices have no incidence column and are not included in this component count.

### 3.2. Counting chain lengths without generating graphs

Let $a_1$ count the nonloop chains among the $m$ with one inner vertex, and $b_0$ the other nonloops with $a'\not\equiv2$. A one-inner chain has a K-row with two cubic neighbours and hence at most three marks. Therefore
$$
 0\le a_1\le4k+z([e\ge4]+[e\ge8])+L-B.
$$
A loop needs at least five inner vertices by girth. Each of the $b_0$ chains has at least three. Every indirect leaf needs at least one; a separate cycle has at least six. Thus
$$
 s=m-L_0-a_1-b_0,\qquad 6C_0\le k-z-2m-3L_0+a_1-b_0.
$$
Try all nonnegative $L_0,a_1,b_0,s$ of the indicated sum, using the floor of the last bound for $C_0$. This relaxes all joint restrictions, including how the parallel chains are paired. Use upper value $-1$ when not even one length assignment passes. The table gives the count satisfying Section 2, counts with $z=1$ and with stars, the number not excluded if both rank deductions are disabled, and the **maximum upper value minus $D_0$** with them enabled.

| $E$ | Assignments | $z=1$ | Stars | Without rank subtraction | Max gap |
|---:|---:|---:|---:|---:|---:|
|0|130|41|2|73|−3|
|1|265|20|3|243|−2|
|2|178|17|2|145|−2|
|3|254|11|1|211|−1|
|4|248|30|0|141|−2|
|5|377|39|0|299|−1|
|6|338|24|0|218|−1|
|7|249|12|0|197|−1|

The strictly negative gaps prove the theorem.

## 4. A separate local obstruction: no three length-three arms

In fact **two distinct rows cannot be joined by three internally vertex-disjoint paths, each of three arms**, even without assuming a column budget or any particular number of distance-twenty pairs.

Write $x,u_i,v_i,y$ for the paths, $1\le i\le3$. Let $A_i,B_i$ be the five agreement slots of $x,u_i$ and $v_i,y$ respectively. The $A_i$ are disjoint and the $B_i$ are disjoint. The middle arm's agreement slots are disjoint from both $A_i$ and $B_i$. Thus with $r=|A_i\cap B_i|$, the endpoint distance is $6+2r$, so $r$ is common and at least two. A slot belonging to $A_i$ has $x,y$ different exactly when it also belongs to $B_i$; the analogous statement holds for $B_i$. For $i\ne j$,
$$
 d(u_i,v_j)=6+2r-2r+2(5-r)-2|A_i\cap B_j|
           =16-2r-2|A_i\cap B_j|.
$$
This follows by toggling the two five-sets in the difference of $x,y$; the $2r$ removals are distinct by disjointness at the endpoints. Hence $r\le3$. If $r=3$, all six off-diagonal intersections are empty; the six sets $A_i\setminus B_i,B_i\setminus A_i$ need twelve distinct positions among the nine agreements of $x,y$.

If $r=2$, the rows $x,y$ differ on ten positions, six of them inside the three $A_i$. Each $v_i$ differs from $x$ on $A_i\cup T_i$ where $T_i$ is the middle arm's five-set. All $T_i$ avoid the ten positions. Each $T_i$ meets each other $A_j$ at least twice: relative to $x$, $u_j$ has support the complement of $A_j$ and $v_i$ has weight ten, so this follows from minimum distance. Outside the three $A_i$ there are only two positions where $x,y$ agree. Now for $i\ne j$ the two ten-sets $A_i\cup T_i,A_j\cup T_j$ intersect in exactly five (the two $v$ rows are distinct arm neighbours of $y$). They use at least two common positions in each of $A_i,A_j$, and at least one in the third block, where their two subsets of size at least two are drawn from just three agreement slots. Thus the two lower bounds of two are exact, and no two $T_i$ can meet outside the blocks. Each $T_i$ needs exactly one such exterior slot, but there are only two. This proves the obstruction.

## 5. Literal and abstract controls

File check.py checks the six-cycle represented by the even decimal words
$\{0,2092284,16143,2064579,28656,2077503\}$ and the same cycle with the leaf $1990635$ attached at zero. Every other distance is ten, and the arm nullities are respectively two and one. It also computes actual binary nullities of abstract graphs including parallel paths, 70 loop/leaf/cycle cases and 864 mixed subdivisions. Abstract graph feasibility is not a claim of word feasibility.

For a separate check of Section 4, two of the paths form a six-cycle. In cyclic order the six arm agreement blocks have even multiplicity per column, with no adjacent occurrences; thus each column used lies in precisely two blocks. Write $r_i$ for multiplicity on block pair $i,i+2$ and $s_i$ for $i,i+3$, indices modulo six. Three-arm distances give $r_i\ge2$ and $r_i+r_{i-2}\le5$, so $r_i\in\{2,3\}$. The four possible labelled tuples pass $s_i=5-r_i-r_{i-2}=s_{i+3}$. Construct all four up to column permutations and translation, and test all ways of adding one arm at each of two opposite vertices. These new rows cannot have further arms to the cycle: such a chord would make a triangle, a pentagon or a four-cycle, and the latter cannot have an arm from a cycle vertex to a vertex outside that four-cycle by its zero sign sum. Distances eighteen and twenty are excluded by the existing arms. Respectively the four pool-size pairs are $(60,60)$ and three times $(0,0)$; no two new rows are compatible at distance sixteen.

## Replay

Run **sh replay.sh** with Python 3.10+, cmp and sha256sum, assertions enabled. This reruns the entire new integer screen, including every assignment in profiles.txt and all controls. The cited previous tests are inputs and are not rerun here.
