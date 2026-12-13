# Four distance-twenty pairs at column energy 68: at most 25 contacts

**Theorem.** Let 44 even binary words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Append a positive constant column to the sign matrix of these words, giving $U$, and write $U^\top U=44I+2P$, $K=\sum_{i<j}P_{ij}^2$. Suppose $K=68$. Delete the eight endpoints of the distance-twenty pairs. The 36 remaining rows $Z$ have at most **25 unordered pairs at distance twelve**.

This does not rule out energy 68, four deleted pairs, or size 44. We assume exactly $E=26$ contacts (distance twelve), by the preceding theorem 939862e5c53201c2af02dfa12acd396255e9106e.

Run **sh replay.sh** with Python 3.10+ (assertions on), GNU C++20 with 64-bit long long, sha256sum and cmp. Allow 110 MiB of temporary space. This rebuilds all new arithmetic, verifies the hypotheses of the earlier obstructions where they are used, and reconstructs eleven graphs, 26 exact price certificates and one positive control. No floating-point package or previous working files are needed. The cited previous theorems are not rerun. No part of the exploratory, unfinished search through larger graphs with sixteen H-endpoints is an input.

## 1. Necessary profiles

As in 939862e5… Section 1, within $Z$ call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs, with respective degrees $q_v,p_v,\delta_v,\eta_v$. Other degrees and neighbours refer to arms. Write $H$ for the H-endpoints, $W=Z\setminus H$, $T$ for the cubic vertices, $L=W\setminus T$. A K-row has degree two, unrelated to the column energy. For $v\in T$ write $l_v$ for the number of neighbours of lower degree. Use ordinary sign coordinates in
$$
 a=\tfrac12\sum_Z v,\qquad e=\|a\|^2,\qquad d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |d_v|\le e.
$$
The H-pairs are disjoint and incident to no arm. The arm graph has girth at least six, all incident arm agreement blocks are disjoint five-sets, and siblings have mutual distance ten. The no-full-marked theorem at $E\le30$ gives $p_v\le l_v$ on $T$.

Use profiles in order
$$
 h,i,j,k,t,f,e,2E,l,A,y,x,u,B,R .
$$
Here $h=|H|$; $i,j,k,t,f$ count degrees zero to four in $W$; $l=\sum_T l_v$; $(A,y),(x,u),(B,R)$ are the sums of mark and contact degrees on $H,T,L$ respectively. In particular with $b=3i+2j+k-f$ the $K=68$ identities give $e=96-3b-h-2E$, $A+x+B=42+3b+3h$.

Each H-pair is incident to at most ten marks. A pair incident to $p=9$ or 10 marks is called H9 or H10; its anchor consists of those marked rows and the pair. The exterior-set argument of 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2 with the same four actual deleted pairs applies to the empty set, requiring $0\le E-27$ for H10. Thus there is no H10. There are at least $A-4h$ H9.

**First screening.** Use prior.py unchanged (SHA-256 680292438dc0ec4231bd0aaf7a76a999c35c6a22fa09654c36a687ca821074ab), branches(26). Use the bounds of 939862e5… Section 1, 3a954af496f951c4baf427a87509aa84fb370d62 Sections 1–3 and their cited inputs. Specifically, impose $x\le l$, $A\le9h/2$ (735,958 profiles to 110,201), the coarse, weighted and phase bounds with actual deficit $l-x$, and the sharper phase bound for $e=4,j=0$. One all-H case has $A=150$, forcing an H9. This is impossible by the four-deleted-pair version of 4a599f7f5df6cd3a9ac073f5d4664f7010cf175c Section 3: as in 3a954af4… Section 1, after completing the nine mates the base can have at most $26-16+6=16$ internal contacts, within the tested budgets 19 and total 29.

For $i=f=0$ use also:

* The optional projected Gram bound in 939862e5… Section 1 and the seven old arm-list exclusions in the same section. The latter use $(t,k,(2k-l)/2)$ in $(6,6,0),(6,6,1),(8,6,0),(8,6,1),(8,4,0),(10,6,0)$, with $j=0$. They require only the local geometry and the actual signed-triple contact budget bounded above by **28**, not equality at 27.
* The TT count there, now through $e=8$. A TT root is a K-row with two cubic neighbours; it has at most five marks. If it has five then $d_o=-4-2q_o$ gives $q_o\le2$ for $e\le8$, contradicting $E+q_o\ge29$ from 17dc727c78f5dce3092c7f088fc5aa443bf1f39e. For four marks we use the incidence bound of eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1. At cubics let $r_v=l_v-p_v$ and give each lower-degree incidence weight $\kappa_v=0$ if $r_v=0$, one if $r_v=1,l_v\ge2$, two otherwise. At a TT root with four marks and all grandchildren of degree two or three, the two weights sum to at least two. As $l_v\kappa_v\le3r_v$, select $n=\max(0,k-(j+2k-l))$ TT roots. At most $2j$ have a leaf grandchild. Hence
$$
 B\le j\lfloor(22+e)/4\rfloor+(k-n)\min(6,\lfloor(16+e)/4\rfloor)+3n+
 \min(n,2j+\lfloor3(l-x)/2\rfloor).
$$

The earlier coarse and phase tests are invoked only in their old domains (the placeholder $G=0$ when $j>0$ rejects nothing). The optional tests just listed are bypassed when $i+f>0$; such profiles still go to grid.cpp.

**Three-class test.** Put $s=h/2$, $n=|L|$, $V=\tfrac12\sum_H v$. Complete all unordered mark and contact allocations within or between $T,L,H$ as in 939862e5… Section 1. After the profile, pairs of fields refer to $TT,TL,LL,HH,TH,LH$, each in order (marks, contacts). The last six fields are the three squared norms and then the three cross products in order $TL,TH,LH$ of the ordinary row sums on $T,L$ and the **halved** sum $V$ on $H$. For example, the internal arm counts of $T,L$ are $(3t-l)/2,(j+2k+4f-l)/2$. Each arm costs twelve in a cross product relative to distance ten; a mark costs eight and a contact four. Check all principal minors. All six entries in the tested range have absolute value below 20,000, ample for 64-bit determinant arithmetic.

For $c_T$ contacts within $T$ and $w=2+e/2$, apply 3a954af4… Section 2: the number $a_9$ of cubic rows in **each** H9 anchor satisfies
$$
 (w-1)a_9\ge u-2t-c_T-(E-23),\qquad
 wa_9\ge36-t-11-E+u-c_T-6.
$$
The first is exterior deletion, the second the upper bound of six clean noncubics. Multiply the resulting nonnegative integral lower bound by $A-4h$ (positive in every input here), requiring that many distinct $TH$ marks. Also apply 939862e5… Section 2: for $s\ge8$ and at most one $HH$ contact, the H-pair triples have a common position and the $HH$ marks number at most $\lfloor s^2/4\rfloor$. Its equal-support exclusion needs a contact-free witness to four endpoints among the other 32 rows, available since $E=26<32$.

Thus 11,469 profiles in idx give 859,871 allocations in alloc. The two output digests, full counts by $(h,j,k,t,e,l)$ and the following exhaustive case check are in expected.txt. No feasibility assertion is made for a surviving allocation.

## 2. Earlier obstructions

For every allocation verify.py checks $i=f=0$ and membership in one of the following cases or Sections 3–4. All referenced local results assume $E\le26$ and the four actual deleted pairs.

* $e=0$: $(h,j,k,t)=(14,0,10,12)$ is excluded by 7938b9ef91ea4218451d12fff9c836167e5f3c6d; $(20,1,6,9)$ by cb47342f173e94fb1c5061f0dc594e05bb4bb37b; $(20,0,8,8)$ by 57ca372a3a2e63168c22b75acbd0eaf63ceb2ee0 case 1; $(26,0,6,4)$ by 40de0b258672ed3b3c1534bf02f802c50f348311 case 1. For $(32,0,4,0)$ the four remaining vertices would form a 4-cycle.
* $e=2$: $(18,0,8,10)$ has $l\ge12$ and $A-4h\ge5$, and $(18,1,6,11)$ has $l=x=13,B=26$. Apply 40de0b25… cases 2 and 3. For $(24,0,6,6)$ and $(24,1,4,7)$ we have $A-4h\ge5$ and $l=8,9$ respectively. Apply 57ca372a… cases 2 and 3.
* Only $e=4$ remains. In both remaining shapes $W$ consists solely of cubics and K-rows. Each K-row has $p_v\le5$; call one with five marks heavy. A heavy row has $q_v=0$ and $d_v=-4$ so it is not a TT root. If any heavy row exists then $a$ has four unit positions and every heavy row is opposite to $a$ on all four, since the only other possibility at $e=4$ is a single entry of magnitude two. The number of K-K arm edges is $X=(2k-l)/2$.

## 3. Sixteen H-endpoints

Here $t=12,k=8$, and $A+x+B=114$. Write $M$ for the number of unordered marks within $W$ (sum of the $TT,TL,LL$ mark fields) and $c$ for the number of unordered contacts within $H$. The following are the **maxima over retained allocations**, not a claim that such rows can be realized.

    l   A   x   B     count   max M
   12  70  12  32      1952       3
   12  71  12  31        21       1
   14  71  11  32        44       2
   14  71  12  31      2386       2
   14  72  12  30       624       1
   14  72  13  29      5012       1
   14  72  14  28     16687       3
   16  72  11  31       411       1
   16  72  12  30      3584       1

**$l=12$.** Here $X=2$ and $x=l$, so no TT root has four marks. At most four K-rows are not TT. Hence $B\le24+4+\#\{\text{heavy rows}\}$ forces at least three heavy rows. No two heavy rows can be joined by an arm in the presence of a third. Indeed the half-sum of the adjacent two is supported on their five agreement places. Its dot product with the third is at least $4-1=3$ by the four unit positions, but at most one by minimum distance. Two K-K edges therefore cannot serve all three heavy rows.

**The closed-star estimate.** For $l=14,16$ put $\widehat p_v=p_v$ at cubics, five on non-TT K-rows, and $3+[\,\text{two weights sum to at least two}\,]$ at TT roots, upper bounds by Section 1. Put
$$
 \epsilon=\sum_W\widehat p_v-42,\quad r=l-x,\quad R_*=\sum_T l_v\kappa_v .
$$
Write $N$ for the number of TT roots given upper bound four, so $2N\le R_*\le3r$. Since $A\le72$, the total slack is
$$
 \sum_W(\widehat p_v-p_v)=\epsilon-(72-A)\ge0.
$$
For any closed cubic star $S$ (one cubic with its three neighbours), the number of marks from $S$ to H is at most $8+(72-A)$. Indeed Section 3 of 7938b9ef… gives at most one to any H9 and at most two to every other H-pair. Briefly, two marked siblings would both oppose the signed triple of the H-pair, forcing their common neighbour to agree with all of it, impossible by the distance bound. The nine marks of an H9 are mutually at distance ten so the centre and a neighbour cannot both be among them. At most $72-A$ of the eight pairs are not H9. No mark lies wholly inside $S$, by arm and sibling distances. Hence
$$
 M\ge\sum_{v\in S}\widehat p_v-8-\epsilon. \tag{1}
$$
If $R_*>2r$, some cubic has $l_v\kappa_v>2r_v$, possible only when $l_v=3,p_v=1$ or 2 by the weight definition. In particular all its neighbours are K-rows. For $p_v=1$ each such neighbour has upper bound at least four, giving star sum at least 13. For $p_v=2$ the star sum is at least eleven.

**$l=16$.** Now $X=0$, $r=4$ or 5 and $\epsilon=N-r-2\le r/2-2<1$. Thus $\epsilon=0$ and $R_*\ge2r+4$. Apply (1) to the exceptional cubic just obtained; $M\ge3$, contrary to $M\le1$.

**$l=14$, positive slack parameter.** Now $X=1$, so exactly two K-rows are not TT. We have $r\le3$ and $\epsilon=N-r\le r/2$. If $\epsilon>0$ then $\epsilon=1$, $r\ge2$, $R_*\ge2r+2$ and $R_*-2N\le r-2\le1$. Take the exceptional cubic. If $p_v=2$ then $\kappa_v=1$. Not all three neighbours can be TT roots with upper bound three: that would leave at least three incidence units outside the $N$ roots charged two apiece. Thus even here the star sum is at least twelve. Equation (1) gives $M\ge3$, contrary to the table for $x\le12$.

**$l=14$, zero slack parameter.** Here $A=72$ and all bounds are attained. In particular both ends $v,v'$ of the unique K-K edge are heavy. Let $g=(v+v')/2$; then $\|g\|^2=5$. There are $42-2M$ cross marks from $W$ to $H$, thus $15+M$ marks within $H$. For this same allocation we have
$$
 \|V\|^2=8(8+2)-4(15+M)-2c=20-4M-2c.
$$
The two heavy ends have ten marks in total and no contacts. At most $M$ of these marks are to $W$, since their mutual edge is an arm. Hence
$$
 g\cdot V\le8-2(10-M)=2M-12 .
$$
Indeed the two half-sums give 32 cross products divided by four; a mark reduces one product by eight. Consequently $(12-2M)^2\le5(20-4M-2c)$. For $0\le M\le2$ this fails even at $c=0$. When $M=3$ the eighteen marks within $H$ exceed sixteen, so $c\ge2$ by the common-position argument in Section 1. Again the inequality fails. This covers all 30,721 allocations with $h=16$.

## 4. Twenty-two H-endpoints

All 227 allocations have $t=8,k=6,l=x=8$ and $B\ge23$. Thus $p_v=l_v$ at each cubic. No TT root can have four or five marks, and $X=2$ means at most four K-rows are not TT. The bound $B\le18+4+\#\{\text{heavy rows}\}$ forces a heavy non-TT row.

**Eleven graphs.** The generator is the one in 57ca372a… Section 3, now with only six K-rows. There is no K-only component by girth. Suppress K-chains into edges joining cubics, labeling each with the number $m\ge0$ of K-rows it uses. Then $\sum m=6$, $\sum(m-1)_+=2$. No loop can reach length six. Parallel edges require their labels to sum to at least four, so two separate double edges cannot fit. A triple would require at least six K-rows and leave six cubics with none, impossible by girth: an edge between cubics requires at least ten vertices in its component by expanding two steps on either side, since the minimum degree is two. Each component thus has at least ten vertices: without an edge between adjacent cubics it has at least four cubics and at least one K-row per compressed edge. Hence the graph is connected.

Use graphs(8,6,2) in core.py directly, **without** the optional permitted filter. Breadth-first discovery in cubic.py and core.py tries all old later neighbours with room and labels all new ones consecutively. With a double pair start at that pair with both endpoints having one incidence left. Only genuine relabellings identify graphs. Allocate the two surplus units to a multiset of edges and set $m$ to one plus multiplicity there. On unused edges choose enough ones to reach total six. Test the parallel cycle and all simple cycles of length three to five for expanded girth, allowing the shorter parallel edge first. There is no restriction on bridges; when there is a double pair, any simple cycle using the longer copy is no shorter than the one tested on the first copy. This gives eleven lists, indexed from zero. Labels 0–7 are cubics.

**Exact certificates.** In each column normalize the bit of row zero to zero. The agreeing arm edges must be a matching, by disjoint incident agreement blocks. File cuts.py recurses on the bits and independently checks the resulting cuts against all $2^{13}$ masks for each list. A cut column of the integer matrix consists of one followed by the agreement indicators, first on the 18 edges, then on the nonedges in the printed loop order. The target $b$ is 21 followed by fives for arms and elevens otherwise. For each nonedge allow a unit slack column unless it is fixed at agreement eleven, initially for siblings. A solution therefore has nonnegative multiplicities with this target. On a free pair the slack is $d-10$.

For lists 0–9, prices gives one integral row $y$ for each system, verified nonnegative on every cut and every allowed slack column but with $y\cdot b<0$. For list 10 all eight cubics have $l_v=p_v=1$. Also fix the ends of each three-edge path with cubic interiors to agreement eleven: both interiors are marked, so this follows from 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4, recalled in 40de0b25… Section 1. Exactly four non-TT rows remain: 8, 9, 12 and 13.

* For each of the four, omit its incident free slack columns. Each of the four resulting systems has a separating price as above.
* For each of the twelve free pairs touching at least one of the four, require slack at least four by decreasing the corresponding target by four and retaining the slack column. All twelve systems again have separating prices.

Thus each of these four rows is incident to positive slack but none to slack at least four. Even distances force an actual contact at each, impossible at a heavy row. To check the boundary, the control line in prices consists of 21 literal masks for list 10 satisfying the unmodified system, with slack two at $(12,9),(13,8)$ and zero everywhere else. This gives a local realization, not a full code. Prices were found by numerical linear programming followed by rounding and repair; verification uses only the listed integers on every original column. No claim of infeasibility is made by solver status.

This exhausts all allocations and proves the theorem.

## Archived verifier

```
printf '%s  %s\n' 8195fd734a1deb83618dd42115ca6719af06610e7618651f8af9c0dd550c69cc binary-a21-four-pairs-energy68-at-most-25-20261213.zip | sha256sum -c
unzip binary-a21-four-pairs-energy68-at-most-25-20261213.zip -d a21-E25-replay
cd a21-E25-replay
sh replay.sh
```
