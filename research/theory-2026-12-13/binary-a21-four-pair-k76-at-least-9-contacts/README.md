# An arm-nullity obstruction at eight contacts

**Theorem.** Suppose 44 even binary words of length 21 and minimum distance at least ten have exactly four unordered distance-20 pairs. Use the sign matrix $U$ with a constant positive column adjoined, $U^\top U=44I+2P$ and column energy $K=\sum_{i<j}P_{ij}^2$. Assume $K=76$. Delete the eight paired endpoints to obtain $Z$. Then the number $E$ of **unordered pairs at distance twelve in $Z$ is at least nine**.

Use the at-least-eight theorem, 4c035ccd25a66d6062e38ec267134a21cc063512, archive SHA-256 702a64debcfdca00bdbf9d182e2e3ce69f48f922523623a3d2a15cee0c0ac8f8. It suffices to exclude **$E=8$**; $q=2E=16$. No recent upper bound for $E$ is used. This does not exclude energy 76 or 44 words.

## 1. Local input at the new budget

We use the notation and preliminary identities of the cited proof. Contacts, marks, arms and H-pairs in $Z$ are at distances 12, 14, 16 and 18; the $h$ H-endpoints form $H$, and $W=Z\setminus H$ has $w=36-h$ rows. Arm degrees zero through four on $W$ have counts $i,j,k,t,f$, respectively. The names leaf, K-row and cubic refer to degrees 1, 2 and 3. At a cubic row $x$, $l_x$ counts lower-degree arm neighbours and $l=\sum l_x$. The graph of arms has girth at least six: an arm square forces 32 contacts, a triangle violates the binary perimeter bound and a pentagon would have one agreement per column (odd and never consecutive), instead of 25 agreements.

**Changed test.** As in Section 2 of the cited at-least-eight proof, take a cubic vertex with three marks and exactly one leaf neighbour. The other two neighbours have degree two, as three marks require all three neighbours lower. Use the same nine anchors: root, leaf and other two children, three marks, two grandchildren. The charts and literal maps are regenerated. Both grandchildren are stipulated at distance ten to the root, each at distance sixteen to its respective parent, and they cannot coincide. The raw 84 ordered pairs reduce by explicit row and column permutations to three charts of multiplicities 12, 48, 24. There are no internal contacts. This time we need **19** clean vertices: remove one exterior endpoint per contact, leaving at least $27-8=19$ mutually free of contacts and free of contacts to the anchors.

All such vertices have weight ten relative to the root, which has used all marks and arms. Distances to the three children are ten or fourteen (exhausted arms), and distances to the grandchildren cannot be eighteen since both have arms. Other allowed distances are ten, fourteen, sixteen and eighteen. Files clean.cpp and cross.cpp respectively use independent-set removal and greedy color prefixes, as in the previous proof, **both rerun at 19**. None of the pools of sizes 925, 945 and 896 supports this clique. The positive ten-word controls are checked separately.

**Transferred tests.** Use Four108 Sections 1–2 and Four100 Section 2 at d4bf565dc8279714fbfb5506d689b38e16950fa1 and Four92 Section 2.1 at abd63f2778a88ced18a538cff535ec18a175ae85. The exact references are in the previous paper. Four92 applies since $q\le18$. Every cubic has $l_x\ge1$ and a marked one without a leaf neighbour has exactly one mark and $l_x=3$. The cap of eight marks per H-pair still applies, for instance by 035e99a at this same energy and $E\le22$.

For degree two use the low tests of 79704e48c0362e6cb909b9407c01e3787bf8878d, Section 2.2, valid through $E=15$. **Do not** transfer the k52 exclusion requiring $E\le7$. A K-row with six marks requires a leaf neighbour; one with five requires a leaf neighbour or two K-neighbours. A K-row with exactly four marks cannot have two cubic neighbours, by the TT4 test of Four84 Section 2.2, at 3101c24304c60ec369cbfba553f5e816e3ec5ddc: for $z'$ root contacts and $c'$ contacts inside its eleven anchors, $n=25-z',Q=8-z'-c'$ give $n-Q\ge5+c',2n-Q\ge28+c'$ since $z'\le8$. The truncation at clean size 23 and restoration of omitted exterior rows are unchanged.

## 2. Charge and norm conditions

Let $a$ be half the sum of the 36 ordinary sign rows, $e=\|a\|^2$ and $b=3i+2j+k-f$. Use
$$
 e=92-h-3b-q,\qquad P_*=\sum p_x=44+3b+3h,
 \qquad d_x=x\cdot a=28-6\delta_x-8\eta_x-4p_x-2q_x,
$$
where $\delta_x,\eta_x,p_x,q_x$ count arms, H-pairs, marks and contacts at $x$. In particular $|d_x|\le e$. Write $A,x,B$ for mark sums on $H,T,W\setminus T$ with $T$ the cubic class, and $y,u,q-y-u$ for contact sums. There is no conflict between mark sum $x$ and a locally named vertex. Thus $A+x+B=P_*$ and $A\le4h$.

Outside the isolated four-stars put $N=j+2k-4f$, $R=N-l$; here $R$ counts **lower incidences**, not contact degrees. There are $R/2$ lower-to-lower arms. Write $z$ for K-leaf arms and $d$ for leaf-leaf arms. Then
$$
 J=j-4f-z-2d,\qquad s=R/2-z-d
$$
count cubic-leaf and K-K arms respectively. By the new cubic test, the per-cubic argument of the preceding paper gives
$$
 x\le C=\min\{t+J,\lfloor(l+4J)/3\rfloor,l-t+J\}.
$$
Indeed with $s_x$ leaf neighbours the mark degree is at most $1+s_x$ and satisfies $3p_x\le l_x+4s_x$; for the last bound $p_x\le l_x-1$ without a leaf, and otherwise $p_x\le l_x$.

Let $V$ count K-rows with at least five marks and **no leaf**. These have exactly five marks and both neighbours are K-rows; $V\le s$ by the incidence count and $V=0$ for $e<4$. The number of K-rows with at least four marks is at most
$$
 F=\min\{k,R-z-2d-V\}
$$
since each needs one of the lower K-incidences and each of the $V$ needs a second. Let $a'$ count K-rows with at least five marks **and** a leaf neighbour, so $0\le a'\le a_{\max}=\min(z,F-V)$. Five or six marks require $e\ge4$ or $8$ respectively by $d_x$. The whole K-row mark sum is therefore at most
$$
 G=3k+F+V+a_{\max}([e\ge4]+[e\ge8]).
$$
For isolates and leaves retain
$$
 L=\min\left\{i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor),
 \left\lfloor\frac{22j+28i+\sqrt{e(i+j)(i+j+20)}}{4}\right\rfloor\right\}
$$
from the preceding paper, so $B\le L+G$.

At least $g=(2V-s)_+$ K-K arms are internal to the $V$ rows. Thus
$$
 16V^2\le e(V(V+20)-24g).
$$
Next use the sum over every isolate and leaf and all K-rows with at least five marks, with no overlap. Besides the $g$ internal arms, each of the $a'$ adds a distinct internal K-leaf arm. Other K-rows contribute at most $3k+F-4(V+a')$ marks. Using their complement as in the previous joint norm, and writing $n_0=i+j+V,\ m=n_0+a_{\max}$, gives
$$
 (4(P_*-4h-C-3k-F)-22j-28i)_+^2
 \le e\big(\max\{ n_0(n_0+20),m(m+20)-24a_{\max}\}-24g\big).
$$
The maximum is valid by convexity of $(n_0+a')(n_0+a'+20)-24a'$ on the full interval; no monotonicity is assumed.

### 2.1. Remaining tests

Let $r,c,v$ count contacts internal to $H$, crossing to $W$ and internal to $W$, so $c=y-2r,\ v=E-y+r$. Use the closed-star bounds of Four100 Section 2, with $s_0=h/2$. In detail, let $B(n,m)=m\binom{j'}2+j'b'$ for $n=mj'+b',0\le b'<m$. Put
$$
 d_2=\min\{u': B(s_0-u',5)\le r\},\qquad
 d_3=\min\{u'\ge d_2:B(s_0-u',4)\le r\ \text{or}\ 2(s_0-u'-5)\le r\},
$$
over integers in $[0,s_0]$. These are lower bounds on H-pairs touched by crossing contacts at the closed star of a K-row or cubic, respectively. Require
$$
 kd_2\le3c,\qquad kd_2+td_3\le3c+\min(u,c).
$$

For any class of $n$ rows, with product sum $D'$ and squared norm of the sum bounded above by $U'$, require $U'\ge0,|D'|\le en,(D')^2\le eU'$. With baseline $n(n+20)$, subtract eight per internal defect. The tests for $H,W,T,W\setminus T$ are those of the previous proof, using the exact $r,v$ for the first two contact counts. For $T,W\setminus T$ let the corresponding bounds be $T',U'$ and product sums $D',H'$. Their cross product is at most $t(w-t)-12l$ by the $l$ arms. Projecting off $a$ gives
$$
 (D'H'-e(t(w-t)-12l))_+^2 \le (eT'-(D')^2)(eU'-(H')^2).
$$
For $e=0$ this states $0\le0$ by the product tests.

## 3. The binary rank cost

Let $\nu$ be the binary nullity of $I+\operatorname{Adj}$ on the graph of **arms only** on $W$. We claim
$$
 \nu\ge D_0=14-E-v+\min(2,\lceil r/3\rceil).
$$
If an entire component of that graph is a six-cycle, the necessary bound improves to $\nu\ge D_0+2$.

Use the binary labels $\lambda_x=(1,|x|/2\bmod2,x)$ with $x$ an even binary word, as at 035e99a Section 4. The form
$$
 \mathcal B((p,q,x),(p',q',x'))=pp'+pq'+qp'+x\cdot x'
$$
is nondegenerate on the 22-dimensional sum of the first two coordinates and the even-weight space in odd length 21. On the labels it gives $1+\operatorname{dist}(x,y)/2\bmod2$, so the Gram matrix is identity plus adjacency on **arms and contacts**. Every principal submatrix has rank at most 22. If its label span $L$ has a radical of dimension at least $d'$, then $\dim L^\perp\ge d'$, hence the Gram rank is at most $22-2d'$.

Delete the H-endpoints incident with any crossing contact, at most $c$ rows. The remaining principal Gram matrix is block diagonal on the retained H-endpoints and the whole of $W$. Let the nullity of the first block be $b_H$. Always $b_H\le r$, using the independent set left by deleting one endpoint per internal contact.

* If the retained H graph has a two-vertex component, its two rows in this principal Gram are identical. The label difference is nonzero, so the principal Gram has rank at most 20.
* Otherwise $b_H\le\lfloor2r/3\rfloor$. Indeed isolates contribute no nullity. For a connected component on $n$ vertices with $m\ge2$ edges, delete one endpoint of each non-tree edge to leave a forest on at least $2n-1-m$ vertices. One bipartition class gives an identity minor of order at least $\lceil(2n-1-m)/2\rceil$, hence nullity at most $\lfloor(m+1)/2\rfloor\le2m/3$. Sum over the components.

Adding the $v$ contacts inside $W$ to the pure arm matrix can lower rank by at most $2v$. Thus the principal Gram has rank at least $36-c-b_H-\nu-2v$. Substituting the appropriate rank cap and $E=r+c+v$ proves the bound $D_0$.

### 3.1. Why a six-cycle costs two more

Suppose an arm component on $W$ is exactly a six-cycle. The kernel of its pure arm matrix has the three nonzero cyclic shifts of $110110$, by the three-term recurrence.

**An internal $W$ contact touches the cycle.** Insert one such contact first, at positions $i,j$ with $i$ on the cycle. Let $M$ be the pure arm matrix and $M'=M+e_i e_j^\top+e_j e_i^\top$. There is $x\in\ker M$ with $x_i=1$. For any $y\in\ker M'$,
$$
 0=x^\top M'y=y_j+x_jy_i .
$$
Thus the image of $\ker M'$ on the two coordinates has dimension at most one. The image of $\ker M$ has dimension at least one, and their subspaces vanishing at both coordinates are identical by the update formula. Hence $\dim\ker M'\le\dim\ker M$. This first update costs no rank, regardless of whether $j$ lies on the same six-cycle. The remaining $v-1$ contacts cost at most $2(v-1)$, proving the improvement.

**No internal $W$ contact touches the cycle.** Crossing contacts have already been removed by deleting their H-ends. The three kernel vectors above extend by zero to the principal Gram. All three give nonzero sums of binary labels. Otherwise one shift would imply, in cyclic notation,
$$
 x_i+x_{i+1}=x_{i+3}+x_{i+4}\quad\text{over }\mathbf F_2
$$
on the underlying binary rows. Then the agreement blocks of arm edges $i$ and $i+3$ would be equal. These five-sets are disjoint from the blocks at edges $i+1$ and $i+2$ respectively. Since the consecutive middle blocks are also disjoint, the first three blocks are pairwise disjoint. Thus after three steps the endpoints differ on only $21-15=6$ coordinates, impossible. Since the three nonzero sums are the images of all three nonzero vectors of a binary plane, the image is two-dimensional, and lies in the radical. The principal Gram rank is therefore at most **18**. Using just $b_H\le r$ gives $\nu\ge14-E-v+4\ge D_0+2$. This does **not** add independent penalties for the H-block and the cycle.

## 4. Finite application

File screen.py enumerates all even $0\le h\le36$ and nonnegative arm class sizes summing to $36-h$ with $j\ge4f$, $b$ even and $e\ge0$. It uses $t\le l\le\min(3t,N)$ of the parity of $N$, $0\le z\le\min(j-4f,2k,R/2)$, $0\le d\le\min(\lfloor(j-4f-z)/2\rfloor,R/2-z)$, and $0\le V\le\min(k,s)$ subject to the energy condition. It tries all admissible $A,y,r,x,u$ under the above totals and bounds. There are **1,044** surviving assignments and 101 distinct shortened rows. All have $i=f=d=0$. For each of 26 groups $(j,k,t,l,z)$ take the separate minima of $V$ and $D_0$, denoted by $V_0,D_*$; using separate minima only relaxes the requirements.

File graphs.py reconstructs all necessary arm graphs:

1. Set aside connected components consisting entirely of degree-two vertices, which are cycles of lengths at least six. Suppress all other degree-two chains, giving a multigraph on $t$ cubic vertices and $j$ leaves. Pair the first outstanding incidence with every possible partner, including at the same vertex when available; reorder by actual permutations of each degree class. There is **no** connectedness or bridgelessness requirement.
2. Give each multiedge $a_i\ge0$ inner vertices. A loop needs at least five. Parallel lengths may be sorted, and each consecutive parallel pair needs $a_i+a_{i-1}\ge4$ by girth. A length-one edge (no inner vertex) is counted against the required direct totals: $(3t-l)/2$ cubic-cubic, zero leaf-leaf and $j-z$ cubic-leaf. On this path $\min(2,a_i)$ K-rows fail to have two K-neighbours. Hence the sum of these losses is at most $k-V_0$. Assign the remaining degree-two vertices to every nondecreasing partition into the set-aside cycle lengths; this includes the empty multigraph.
3. These tests give 5,189 assignments. Expand to simple graphs and check degrees and the count of possible two-K-neighbour rows explicitly. The distance-two branches from each root must avoid the root's neighbours and one another, with no edges within the second layer. This rejects triangles, squares and pentagons, leaving 4,276 assignments.
4. Binary elimination gives $\nu$ for each graph. Only the three entries below have $\nu\ge D_*$; all have equality. These are assignment counts, not a count up to graph isomorphism.

Terminal labels start with the cubics at zero, followed by leaves. The inner counts are in the displayed edge order.

| $(j,k,t,l,z)$ | $V_0$ | $\nu=D_*$ | Multiedges | Inner counts | Separate cycles |
|---|---:|---:|---|---|---|
|0,18,2,6,0|8|6|01,01,01|2,2,2|6,6|
|1,14,3,9,0|6|5|01,01,02,12,23|2,2,2,2,0|6|
|2,12,4,10,0|4|5|01,01,02,12,23,34,35|2,2,1,1,0,0,0|6|

Every entry contains a separate six-cycle. Section 3.1 rules out all three, proving the theorem.

## Replay

Run **sh replay.sh** with Python 3.10+, GNU C++20, cmp and sha256sum. The separate modes **sh replay.sh local** (both size-19 tests, charts, maps and controls) and **sh replay.sh short** (all arithmetic and graph rank tests) can be run independently. Keep assertions enabled. The previous 20-word clique exclusion does not stand in for the new 19-word tests.
