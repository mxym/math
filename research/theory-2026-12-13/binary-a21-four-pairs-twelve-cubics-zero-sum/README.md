# Four deleted pairs: closed stars, binary syndromes and the zero-sum twelve-cubic case

Let 44 even binary words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Delete their eight endpoints, leaving $Z$ of size 36. Within $Z$, distances twelve, fourteen, sixteen, eighteen are **contacts, marks, arms, H-pairs**, with respective degrees $q_v,p_v,\delta_v,\eta_v$. Other degrees, neighbours and paths refer to arms. Put $H$ equal to the H-endpoints, $W=Z\setminus H$, $T$ equal to the cubic vertices, and call a degree-two vertex a K-row. Write $E$ for the number of unordered contacts within $Z$.

**Theorem.** Assume $E\le26$ and the ordinary sign rows of $Z$ sum to zero. Then $W$ cannot consist of twelve cubics and ten K-rows.

No particular column energy is specified; one inequality for it proved earlier under the four-pair hypothesis is used explicitly in Section 5. This does not by itself exclude 26 contacts or size 44.

Run **sh replay.sh** with Python 3.10+ (assertions enabled), GNU C++20 with 32-bit int, sha256sum and cmp. Allow about 175 MiB temporary storage. All new proofs use only integer operations. The input results cited below are not rerun.

## 1. A forced forest

Assume this case. There are seven H-pairs. For $v\in T$ let $l_v$ count its K-neighbours, $l=\sum_T l_v$. Use the local facts of 57ca372a3a2e63168c22b75acbd0eaf63ceb2ee0 Section 1, with the references there, and the path-or-star argument of cb47342f173e94fb1c5061f0dc594e05bb4bb37b Section 1. More explicitly:

* H-pairs are disjoint and have no incident arms. The arm graph has girth at least six, incident agreement blocks are disjoint, and siblings have distance ten. At a cubic, $p_v\le l_v$.
* Each H-pair has at most nine marks. An H9 is a pair with nine, its anchor the pair with its marks. For every set $D$ exterior to an H9 anchor,
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23\le3
$$
where $c(D)$ counts internal contacts. In particular this applies to any subset of $W$ whose total mark degree is less than the number of H9, using some omitted anchor.
* At a cubic set $r_v=l_v-p_v$ and use weight $\kappa_v=0$ for $r_v=0$, one for $r_v=1$ with $l_v\ge2$, two otherwise. At a K-row with two cubic neighbours and four marks, those weights sum to at least two, since all grandchildren have degree two or three (eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1). One has $l_v\kappa_v\le3r_v$, and also $l_v\kappa_v\le2r_v+2[l_v=3]$.

Let $A,x,B$ be the sums of mark degrees on $H,T,W\setminus T$. The zero-sum identity gives $q_v+2p_v$ respectively $10,5,8$. Thus
$$
 A+x+B=140-E\ge114,\qquad A\le63,\quad x\le24,\quad B\le40.
$$
With $X=(20-l)/2$ K-K arms, at most $2X$ K-rows lack two cubic neighbours. Therefore
$$
 2(B-30-2X)\le\sum_T l_v\kappa_v\le3(20-2X-x).
$$
If $A\le60$, then $x+B\ge54$, hence $x\ge14$ while the displayed bound gives $x\le12-2X$. So $A\ge61$, forcing at least five H9.

Call cubics with $p_v\le1$ light. Every four light cubics need a contact among them by $F\le3$. Two zero-mark cubics are impossible as each contributes three; a zero-mark cubic must contact every other light cubic. Hence the three-edge rule in 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4 applies to every arm path with two cubic interiors: at least one interior is marked, so the ends have distance ten.

In the graph induced on $T$, every vertex of internal degree three is unmarked, forcing each neighbour to have two marks, hence internal degree one. This is a four-vertex star. Other components are paths of at most five vertices, allowing isolates: cycles or longer paths would have four successive light vertices without contact.

Let $n_3$ count isolates in this forest, i.e. $l_v=3$. The second weight bound gives $B+x\le50+n_3$, so $n_3\ge1$. The forest has $(l-12)/2$ components by the degree sum. At most three components with one or more isolates cannot cover twelve vertices. Thus **$l=20$**, there are four components, $n_3\le2$, and every K-row lies between two cubics. Their sizes, with $-4$ denoting the star and positive sizes denoting paths, are
$$
 (1,1,5,5),\ (1,2,4,5),\ (1,2,-4,5),\ (1,3,3,5),\ (1,3,4,4),\ (1,3,-4,4).
$$
Two stars would have two zero-mark centres.

## 2. Generating the arm and mark lists

File gen.py numbers $T$ from 0 to 11, in component order. First try all cubic mark counts $0\le p_v\le\min(2,l_v)$ with sum $x\ge11$ and at most one zero. A zero cannot be at forest distance one through three from another light vertex. Only actual relabellings identify assignments: permute equal components, reverse paths and permute leaves of a star. Keep the stabilizer of the assignment for use on the added edges.

Each K-row suppresses to an edge $ij$ of a simple graph on $T$, with prescribed degrees $l_v$. Such an edge cannot join vertices at forest distance at most three by girth. Two such edges with a common endpoint cannot have their other endpoints adjacent in the forest, since this would give a five-cycle. Neither can a suppressed edge join a zero-mark vertex to another light vertex, since they would be siblings. Test further that no four light vertices are known to be contact-free from the forest and from shared K-neighbours so far.

Put $w=\kappa_i+\kappa_j$ on a suppressed edge. At least $21-x$ K-rows have four marks since $B+x\ge51$. Hence at least that many edges have $w\ge2$. Start with budget
$$
 \sum_T l_v\kappa_v-2(21-x)\le2n_3-2\le2.
$$
Charge $w-2[w\ge2]$, namely $0,1,0,1,2$ for $w=0,1,2,3,4$. Each charge is nonnegative, so partial overspends can be rejected. The recursion chooses a vertex with positive remaining degree, giving it all its still required neighbours by trying every subset of the proper size from feasible vertices. Suppressed edges are sorted and the K-rows labelled 12 through 21 in that order. A repeated list can be skipped only under the above stabilizer.

In shape order the resulting counts are **2,502; 8,315; 1,115; 6,636; 4,217; 1,079**. Together they give 23,864 lists in GG. The generator log gives the breakdown by $x$.

## 3. Mark incidences in a closed star

An H-pair has a signed triple $g$ on its three agreement places, the half-sum of its sign rows. A row outside it with $m$ mismatches on this triple has distances summing to $18+2m$. Thus $m=0$ is impossible and a mark requires $m=3$, with at most one mark per row to a given pair.

**Closed star bound.** Consider a cubic and its three neighbours. Two neighbours cannot both be marked to the same H-pair: both would be opposite on its triple, forcing the cubic to agree with the triple everywhere by disjointness of incident arm agreements. Thus at most two vertices in the closed star can be marked to that pair. For an H9 at most one can be marked: its nine marked rows are mutually at distance ten, so if a neighbour is marked the centre cannot be. To see the distance-ten assertion, the nine rows agree on the triple, giving at least $3\cdot9^2+18=261$ for the squared norm of their sum from the remaining odd coordinates. The upper bound by minimum distance is $9(20+9)=261$.

Define $\widehat p_v=p_v$ at cubics and $\widehat p_v=3+[w\ge2]$ at K-rows, an upper bound. Write $\epsilon=\sum_W\widehat p_v-51$. This is zero or one by the weight budget. For any subset $S$ of a closed star there are at most $7+(63-A)$ marks from $S$ to $H$, since at most $63-A$ pairs are not H9. Also
$$
 \sum_W(\widehat p_v-p_v)\le\sum_W\widehat p_v-(114-A)=\epsilon-(63-A).
$$
Consequently the number of incidences in $S$ of marks within $W$ is at least
$$
 b(S)=\sum_S\widehat p_v-7-\epsilon.
$$
This cancellation allows for the possibility of a pair with fewer than nine marks. In particular it does **not** assume all H-pairs are H9 yet.

## 4. Integral separation with the additional inequalities

File cuts2.cpp lists the possible columns on $W$ normalizing row zero to bit zero. At each vertex try both bits, requiring the agreeing arm edges to be a matching. No assumption is made that this arbitrary column is an H agreement position. Let $D_j=(d-10)/2$ for each nonarm pair $j$ within $W$; it is zero, one or two. The agreement count is five on arms, eleven on siblings and on ends of three-edge paths with cubic interiors, and $11-2D_j$ on all other pairs, called free pairs.

For each cut use basic entries $21[\,\text{agreement}\,]-b_j$ with $b_j=5$ on arms and eleven otherwise. On averaging over the 21 true cuts, these entries give zero on the fixed pairs and $-2D_j$ on free pairs. For any necessary inequality $\sum_{j\ \mathrm{free}} a_jD_j\ge b$, append the corresponding linear combination of basic entries **plus $2b$**, of nonpositive average. File exact.cpp uses:

* Each four-set of light cubics needs internal defect at least one, as does each pair consisting of a zero-mark cubic and another light cubic.
* For each closed star, take either the full set $S$ or the subset obtained by omitting light cubics. Count each free pair with multiplicity its number of endpoints in $S$. The corresponding sum of defects is at least $2b(S)$ by Section 3, since a mark has defect two. Skip nonpositive lower bounds.

The integer search seeks a vector nonnegative on the free pairs and extra entries, unrestricted on fixed pairs, with strictly positive dot product on every cut. Such a vector contradicts the nonpositive average. The final check recomputes the dot product on every original cut using the recorded pair sets, checking strict positivity and the sign restrictions. Only this check proves a separation. Search bounds are explicit: at most 512 entries of magnitude at most 1,024 per cut; the squared norm fits signed 32-bit. Prices and momentum are clamped to absolute value $10^8$, update multipliers to 50,000; sums and products before clamping fit their signed types, with 64-bit dot products, inertia products and division numerators. A failed search leaves the list for further testing.

This separates **21,836** lists; the 2,028 remaining indices, zero-based, are UU. File center.cpp checks the following common features directly on every remaining list:

* Vertex zero is an isolate of the forest, $p_0=1$; every other cubic has $p_v=l_v=1$ or 2, and $x=18$.
* The three K-neighbours of zero have $\widehat p_v=4$; the other seven K-rows have $\widehat p_v=3$. Thus $\sum_W\widehat p_v=51$.

It follows that all mark bounds are attained, $A=63$, $E=26$, and all seven pairs are H9. The closed star of zero has mark degree sum $1+3\cdot4=13$. At least six marks within $W$ are incident with it; none are internal to it as its arms and sibling distances are fixed. With $M$ marks inside $W$, there are $51-2M$ cross marks, hence precisely $6+M\ge12$ marks inside $H$.

## 5. The seven-support syndrome

Each H9 now has one endpoint of contact degree zero and one of degree two, called clean and dirty: $q_v=10-2p_v$ and the two mark counts sum to nine. Its three-place support is $S_i$, its signed triple $g_i$. For a row $v$ define the binary syndrome
$$
 L_i(v)=1+\#\{\text{mismatches on }S_i\}\pmod 2.
$$
On the two endpoints this is one. On any other row, it is exactly the indicator of a contact to this pair. Indeed $m=2$ forces a single contact, and $m=3$ cannot give two contacts since one endpoint is clean. Consequently the clean H-endpoints have the seven different unit syndromes. A K-row with four marks has zero contacts and supplies a zero syndrome. By subtraction the seven binary incidence vectors of the $S_i$ have rank seven.

Between two H-pairs the four defects $(d-10)/2$ sum to $1-g_i\cdot g_j$. A contact is possible only between their dirty endpoints. Thus the supports meet evenly precisely when there is a contact. Equal supports already contradict rank.

**Excluding intersection two.** If two supports meet in two places, there is a contact between the dirty endpoints. Each of the two syndrome entries equals one on four rows of $Z$ (two endpoints and two contacts), and these four-sets overlap on both dirty endpoints. Thus the XOR is one on at most four rows. It is an affine parity on the two positions of the symmetric difference of the supports. The two corresponding sign columns have absolute inner product at least $36-8=28$ on $Z$, so at least twenty on the full code even allowing the other eight rows arbitrary signs. In the notation $U^\top U=44I+2P$ for the sign matrix with appended positive constant column, this **single** term would give $P_{ij}^2\ge100$, contradicting $\sum_{i<j}P_{ij}^2\le68$ from 9eb806708f9daf38c888d2df1c9df04d687a7703 under the four-pair hypothesis. This is not a column bound for arbitrary 36-row lists.

Thus the supports are disjoint on the edges of a graph $\Gamma$ of maximum degree two (the contacts between dirty endpoints), and meet in one place otherwise. Write $z$ for its edge count, $r$ for the size of their union, $o$ the number of places used oddly often. With $V=\sum_i g_i$, summing the defects between H-pairs gives
$$
 o\le\|V\|^2=21+2(21-z-2(6+M))\le15-2z.
$$
At most $14-2z$ contacts join $H$ to $W$, so at least $8+2z$ rows of $W$ have zero syndrome. Their projections to those $r$ places lie in a fixed affine space of size $2^{r-7}$. Each projection appears at most twice: otherwise three rows have perimeter at most $2(21-r)\le28$ on the remaining places, impossible since every pair is at distance at least ten. Hence $8+2z\le2^{r-6}$.

## 6. Projection eliminates every nonstar

File support.py enumerates the 29 component lists for $\Gamma$, paths including isolates and cycles of length at least three, ordered by size with cycles before paths on a tie. Label the supports accordingly. Place one triple at a time. Choose a subset of the already used positions and the necessary number of new positions, enforcing exactly the prescribed pairwise intersection sizes with earlier triples. Among columns with identical incidence on the earlier triples choose an initial segment, valid by permutation of these positions. Sort the resulting incidence columns after each step. This gives 245 lists before rank, 166 after rank seven, 141 after $o\le15-2z$, **21** after the projection capacity bound. SUPPORT records every remaining list, each column given by a seven-bit incidence mask. The nonstar lists are as follows.

* Fourteen have $z=4,r=10$. The sixteen available zero-syndrome rows must use every projection exactly twice. The program exhibits a place belonging just to support $i$. Flip this one place in the projection of clean endpoint $i$ to obtain an allowed zero-syndrome projection. The two rows there with this clean endpoint have perimeter at most $2+2\cdot11<30$.
* Six have $r=11$, with $z=4$ or 5. In each the check exhibits a nonempty set $Q$ of at most four places whose incidence columns XOR to zero. Translation by $Q$ pairs the sixteen affine projections. In each pair of projections there can be at most two rows in total: three have perimeter at most $2|Q|+2\cdot10<30$. Thus $z=5$ is impossible and for $z=4$ every pair must have exactly two rows. In this latter case the script also exhibits a place $j$ belonging to just one support $i$, with $|Q\cup\{j\}|\le4$. Flip $j$ in the clean endpoint projection for $i$, and take the resulting projection pair. Its two rows together with that clean endpoint give perimeter at most $2\cdot4+2\cdot10<30$.

The remaining list is the common-centre star: seven triples with one shared place and fourteen distinct petals, $z=0$.

## 7. The centre contact cover

Two triples of this star contribute a mark precisely when their centre signs differ. At least twelve marks within $H$ force a four-three split and exactly twelve such marks. Thus $M=6$ and the star of arm vertex zero receives exactly seven marks from $H$, one from each H-pair. Normalize the centre sign of the three-pair minority to positive. The fourteen H-endpoints have sign sum $-2$ at this place; exactly twelve rows in $W$ are positive there by zero sum.

The four negative triples send $4(9-3)=24$ marks to positive rows of $W$; the other three send $3(9-4)=15$ marks to negative rows, since any marked row is opposite on the triple. Thus the positive rows have total mark degree between 24 and $51-15=36$. Among the closed star of vertex zero the positive rows receive four H marks and the negative ones three, giving positive degree sum between four and $13-3=10$.

For $v\in W$ let $c_v$ count its contacts to $H$; $\sum_W c_v=14$. For an arm $uv$ whose centre signs differ, in each petal pair where the two syndrome entries coincide the two rows differ on exactly one of the two places: the parity of the two mismatch counts on the entire triple is the same and their centre bits differ. On other petal pairs allow two differences. Counting the centre and the six other positions gives
$$
 16\le1+7+c_u+c_v+6,\qquad c_u+c_v\ge2.
$$
Thus even after clipping $c_v$ at two, the inequalities must hold with total at most fourteen and $0\le c_v\le\min(2,q_v)$.

File center.cpp considers each actual candidate column in PP, allowing complementation so precisely twelve entries are positive. First check the two mark totals. Across all opposite-sign arms each endpoint needs at least two minus the cap at the other; take the maximum of these and zero. Check the individual caps and total lower bound. Try all values between this lower bound and the cap at positive vertices, then take the least values needed on the negative vertices. This covers every feasible assignment since only opposite-sign edges are tested. The 2,028 graphs give **854,423** balanced cuts, **543,626** after the mark checks, **15,079** after forced lower bounds, and **zero** after 42,792,679 recursive calls. This proves the contradiction.

As a positive control, omit just the total budget of fourteen. File control.py checks index 6,550 and the actual balanced cut 1,919,669 (bit one means positive, complemented if necessary). Its mark totals are 26 and 5. The explicit vector in CONTROL meets the caps and all opposite-arm inequalities with sum 19. It is a control for the centre-cover step, not a code.

## Reproduction notes

The complete graph and cut streams GG and PP and the residual indices UU are regenerated, with SHA-256 checks in INTERMEDIATE, not needed as external inputs. Every separation is checked on the original cuts, and SUPPORT, SEPARATION, GENLOG, CENTER and CONTROL are the corresponding transcripts. Graph identifiers are zero-based. No numerical linear programming output or uncompleted search is used.

## Archived verifier

```
printf '%s  %s\n' f7b1c8d8e64878ecde9b8ba874a9b98dd4270c1b9bfae08cf2db2827050188e3 binary-a21-four-pairs-twelve-cubics-zero-sum-20261213.zip | sha256sum -c
unzip binary-a21-four-pairs-twelve-cubics-zero-sum-20261213.zip -d h14-replay
cd h14-replay
sh replay.sh
```
