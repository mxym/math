# Twenty-nine contacts at energy 68 force all H and repeated rows

**Conditional theorem.** Take 44 even binary words of length 21 and minimum distance at least ten with exactly four pairs at distance twenty. Delete their eight endpoints to leave $Z$. Assume column energy $K=68$ and **exactly** $E=29$ unordered distance-twelve pairs in $Z$. Then:

* Every word of $Z$ has a distance-eighteen mate (all H), and $e=\|\frac12\sum_Z v\|^2=2$ for ordinary sign rows $v$.
* Let $M=I+\operatorname{Adj}(G)$ over the binary field, where $G$ is the distance-twelve graph on $Z$. The dimension $d$ spanned by the binary word differences between distinct words with identical rows of $M$ is **one, two or three**.

This does not exclude the 29-contact case. In particular **no even-degree condition** on the contact graph is imposed.

## 1. Short integer reduction

Use the energy and arithmetic conventions in the preceding results 46d3de6aa99d1935c9b3f5cc36b3f8fd0f5925e6 and 62a282b667dc22527490b071b19e378a16a69440, with their fixed inputs. Adjoining a column of ones to the full sign matrix gives $U$; write $U^\top U=44I+2P$, $K=\sum_{i<j}P_{ij}^2$. Distances twelve, fourteen, sixteen and eighteen in $Z$ give contacts, marks, arms and H-pairs. There are $h$ H-endpoints, with no arms. Off H the counts of arm degrees zero through four are $i,j,k,t,f$. Write $T$ for the $t$ cubic vertices. Let $l$ count arms from $T$ to lower degrees. Denote mark and contact degree sums on H, $T$ and the remaining vertices by $(A,y),(x,u),(B,R)$; $q=2E=58$.

Specifically run branches(29) from prior.py, unchanged SHA-256 680292438dc0ec4231bd0aaf7a76a999c35c6a22fa09654c36a687ca821074ab (eb388120fbd971635f21e202c0d01dfcb9a9fbec). As in the $E=30$ arithmetic use $x\le l$, the H10 gate, and the three deficit tests with actual deficit $l-x$: the local full marked cubic test used there holds for all $E\le30$. This yields 64,946 initial rows, 1,326 after the first comparison, then 19. All have $i=j=f=0$.

For these 19, run the integer Gram **test**, not the numerical profile, of 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 2. Denote the remaining $k$ degree-two vertices by $L$. Choose the numbers of unordered marks and contacts inside $T$, across $T,L$ and inside $L$ within the total degrees, then the three remaining pairs of numbers are forced by the H degrees and subtraction. Write $p_{XY},c_{XY}$ for these unordered edge counts; $s=h/2$. The ordinary sign sums $S,J,2V$ over $T,L,H$ respectively have
$$
\begin{array}{ll}
 S^2=t(t-16)+12l-16p_{TT}-8c_{TT},&
 S\cdot J=tk-12l-8p_{TL}-4c_{TL},\\
 J^2=k(k+20)-12(2k-l)-16p_{LL}-8c_{LL},&
 S\cdot V=ts-4p_{TH}-2c_{TH},\\
 V^2=s(s+2)-4p_{HH}-2c_{HH},&
 J\cdot V=ks-4p_{LH}-2c_{LH}.
\end{array}
$$
Here squares denote squared norms, using the distinct-row products $1-4D$ with $D=(\mathrm{distance}-10)/2$. Check all principal minors; the early check on $S\cdot J$ uses the upper bound on $J^2$ omitting marks and contacts.

One row gives all H and $e=2$, with $A=150$. The only other row with a passing allocation is
$$
 (h,k,t,e,l,A,y,x,u,B,R)=(20,6,10,0,12,89,22,10,30,21,6).
$$
The two passing allocations have $c_{TT}=1,2$. SCREEN.txt contains all 19 profiles in the order $h,i,j,k,t,f,e,q,l,A,y,x,u,B,R$ and the number of allocations, then any passing edge counts (each as marks, contacts in class order TT, TL, LL, HH, TH, LH) and Gram entries ($S^2,J^2,V^2,S\cdot J,S\cdot V,J\cdot V$).

## 2. Charging at least eighteen incidences against ten

An H-pair has at most ten marks. When there are exactly nine or ten, its two endpoints and all its marks form a contact-free anchor. Use the nine-mark local test at 98af8fd0fb0295458756c44fc9d9bd4b342e320c and the ten-mark local test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec, both with the actual four deleted pairs. These are the local tests, not the earlier energy-specific conclusions.

For clarity let $X$ be any set of exterior vertices to one such anchor, $c(X)$ its internal number of contact edges and
$$
 J_X=\sum_{v\in X}(q_v-2)-c(X),
$$
where $q_v$ is contact degree in $Z$. Temporarily omitting $X$ leaves $n=n_0-|X|$ exterior rows and contact budget $Q=29-\sum_X q_v+c(X)$ including contacts to the anchor. We claim
$$
 J_X\le6 \quad\text{at nine marks},\qquad J_X\le2 \quad\text{at ten marks}.
$$
In fact $2n-Q=2n_0-29+J_X$, with $n_0=25,24$ respectively. A violation gives $2n-Q\ge28,22$ respectively. Choose a lexicographically first maximum set of $s$ retained rows clean to the anchor and each other, in the eighteen-bit head order. By the earlier unbudgeted clean tests of Four92 Section 3 (abd63f2778a88ced18a538cff535ec18a175ae85), $s\le6,3$ respectively. At nine marks also $s\ge n-Q\ge28-n\ge3$. Every unselected retained row has at least one contact to the anchor or the clean set. If $j'$ have exactly one, with $u'$ contacts among those, then $Q\ge 2(n-s)-j'+u'$. Covering these internal contacts gives at least $2n-Q-2s$ mutually clean rows of one contact. These are the original targets $28-2s,22-2s$. The lexicographic exchange conditions apply to the retained set. The four actual distance-twenty pairs remain available, and any subsequent unrestricted completion can restore omitted rows. The old local searches give a contradiction.

Let $p_v$ be mark degree. Since $e=0$, the relation $10-4p_v-2q_v=0$ on $T$ implies $(p_v,q_v)$ is $(0,5),(1,3)$ or $(2,1)$. Put $T_+=\{v\in T:p_v\le1\}$. Then
$$
 \sum_{T_+}(q_v-2)\ \ge\ u-2t=10 .
$$
An anchor cannot contain a zero-mark cubic; if it contains $a'$ vertices of $T_+$, they are all one-mark cubics and each costs **one unit** of this sum. For $X$ the part of $T_+$ outside this anchor we have $J_X\ge 10-a'-2$, using $c(X)\le c_{TT}\le2$. Thus a nine-mark anchor must contain at least **two** such cubics and a ten-mark anchor at least **six**.

Let $n_9,n_{10}$ count these anchors among the ten H-pairs. Since $A=89$, necessarily $80+n_9+2n_{10}\ge89$. But their required incidences to one-mark cubics total at least
$$
 2n_9+6n_{10}\ge 2(n_9+2n_{10})\ge18 .
$$
Each incidence uses a distinct mark from a cubic to an H-endpoint: the endpoint belongs to a single H-pair. Thus these incidences are at most $x=10$, the total cubic mark degrees, not twice that total. This excludes the non-all-H profile.

## 3. A one-unit forest gap excludes dimension zero

Now all 36 rows are H-endpoints, so the only distances in $Z$ are ten, twelve, fourteen and eighteen. Use the binary-label argument of Sections 1 and 3 of the preceding **even contact graph** paper (62a282b667dc22527490b071b19e378a16a69440). The label argument and independent-set sign calculation need no even-degree assumption. The binary rank $\rho$ of $M$ is at most $22-2d$, and for $d\ge3$ the independence number is at most 15.

Suppose $d=0$, so $M$ has no equal rows. For a connected nontrivial component of order $n$, size $m$, block rank $r$ put $g=m-2(n-r)$. The induced-forest bound with equality analysis (Section 2 at the paper of README SHA-256 1b2247004f124cf7d53713a44266b86555ed8348b30886f628d197321158ca83) gives $g>0$: an isolated edge, triangle, or nontrivial equality case gives equal rows. Isolates have gap zero. The total gap is $29-2(36-\rho)\le1$, so exactly one nontrivial component occurs, of size $m=29$, gap one and $n=r+14$.

Take a spanning tree, remove at most one chosen endpoint per other edge and if necessary trim further to an induced forest of exactly $2n-m-1=2r-2$ vertices. For the next argument use the nondegenerate symmetric space of dimension $r$ obtained by quotienting the formal block Gram space by its radical. Vertex vectors have norm one and are distinct since the rows are distinct. A shore of a forest bipartition gives an orthonormal system, so neither shore can exceed $r$.

* If one shore has size $r$, it is a basis. The $r-2$ opposite vectors have odd supports in this basis and none can be a unit (equal rows). Pairwise intersections are even and at most one by absence of four-cycles in the forest. Thus $3(r-2)\le r$, giving $r\le3$, impossible with $n=r+14$ distinct nonzero vectors.
* Otherwise both shores have size $r-1$. We may suppose this for every bipartition, so there is no isolated vertex in the forest (it could switch sides). A leaf has product one with just one vector on the opposite shore, which spans a nondegenerate space of codimension one. Subtracting this one opposite vector from the leaf leaves a vector perpendicular to that shore of norm zero. A one-dimensional nondegenerate binary space has no such nonzero vector. Thus two rows are equal, again a contradiction.

Finally, Turán's theorem applied to the complement gives at least fifteen independent contact vertices, since independence at most fourteen costs at least $8\binom32+6\binom22=30$ edges. In particular $\rho\ge15$ by their identity matrix, so $d\le3$. This proves the stated range.

Run **sh replay.sh** for the full new calculation with standard Python 3.10+, assertions enabled, sha256sum and cmp. Prior local tests are not repeated.
