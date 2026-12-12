# Excluding the exact clean bicubic on a 33-site chart

**Claim.** In any SRG$(99,14,1,2)$, the clean graph at a vertex cannot be **exactly** a $K_{3,3}$ together with an isolated axis. This is type C in the [four-type endpoint argument](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99). The proof assumes neither symmetry nor any global count of grids. Combined with the exclusion of exact type D, this leaves at least four points of type A or B if the number of grids is exactly 64. It does not by itself exclude supergraphs of the displayed pattern, reduce the global upper bound or settle the existence problem.

Use the terminology and elementary facts in [the type D argument](https://github.com/mxym/math/tree/c51cfc413047b689e8995078aeb3a781ee467591/research/conway-99), Sections 1 and 3: signed contacts at a root, clean-cell projections, the bound of two internal edges in a dirty cell, and the seven-pair test. The finite search excluding D is not needed for the local claim here.

Use the seven axes, cells and signed contacts at a root from the type D argument. Suppose the entire clean graph consists of a $K_{3,3}$ on classes $U,V$ and one isolated axis $z$. Write $T_i$ for the cell on $U\setminus\{i\}$ and $X_i$ for the cell on $i,z$, with primes for $V$. The nine clean cells are $C_{ij}$ for $i\in U,j\in V$.

## 1. A field of small norm

For any cell $B$ let $v_B=(P-3I)\mathbf1_H-\mathbf1$ for the adjacency matrix $P$ and the nine sites $H$ consisting of the root, the cell and its four parents. As before $Pv_B=-4v_B$, $\sum v_B=0$. The field vanishes at the root and all parents. At a child in cell $D$ it gives the number of contacts in $B$, less two if $B=D$, less one if the axes of $B,D$ are disjoint and unchanged otherwise. The clean fields vanish. The sum of the fields at any one axis is zero by the signed contact counts. For any $-4$ eigenvector $f$ vanishing on root and parents,
$\langle f,v_B\rangle=-7\sum_B f$.

Put $u_i=v_{T_i}$ and $F=\sum_{i\in U}u_i$. The axis sums give $v_{X_i}=u_i-F$; summing over $i$ and using the equation at $z$ gives $F=-\sum_j u'_j$.

At a site in $T_i$, write $t$ for its internal degree, $h$ for its total number of contacts to the other two $T$ cells. Axis $i$ already gets three contacts at the three clean cells from $i$, so $h\le1$ and the site sees $1-h$ sites in $X_i$. If $h=1$, the shared axis of that edge gives $t\le1$. Hence $F=t+h-2\le0$. At each opposite axis the site has exactly one contact in a clean cell and thus three left. The three opposite $T'$ cells receive a total $3-F$, so the total in the three $X'$ is $9-2(3-F)=3+2F$. Thus $F\ge-1$.

At a site of $X_i$ use $t$ for internal degree and $b$ for its contacts to $T_i$. At each other axis of $U$ exactly one contact is left after the clean cells. At axis $i$ the contacts to the other two $T$ cells total $2-t$. Consequently $b\le1$, there are $t-2b$ contacts to the other two $X$ cells, and by axis $z$ there are $2-2t+2b$ contacts to $X'$. This leaves exactly
$$
        (t,b)=(0,0),(1,0),(2,1).
$$
Now $F=1+b-t$ is the indicator of being internally isolated. All these rules hold on the opposite side with $F$ negated.

At a clean site in $C_{ij}$ only $u_i$ can be nonzero among the $u$'s; indeed its cell shares an axis with every other $T$ cell. Likewise among the $u'$'s only $u'_j$ can be nonzero. Thus $F=u_i=-u'_j$ there takes values in $\{-1,0,1\}$. Its sum on each clean cell is zero by the Gram identity.

## 2. Compression

Let $a_i$ be the number of $T_i$ sites at value $-1$, and $a=\sum a_i$. Then $\|F\|^2=7a$; in particular $a$ is the same on both sides. The number of isolated sites in $X_i$ is $a-a_i$ by $v_{X_i}=u_i-F$ and the Gram identity. Thus the six $T,T'$ cells consume $2a$ units of squared norm and the six $X,X'$ cells consume $4a$. Exactly $a$ nonzero sites remain in the clean cells. In particular $a$ is even. Also $a\le6$ since the three $X$ cells on the unprimed side have only twelve positions in which to put the $2a$ isolated sites.

Let $h_i$ be the total $h$ over $T_i$. There are $4-h_i$ edges to $X_i$, equal to the number of degree-two vertices in $X_i$ by Section 1. A dirty cell has at most two edges, so at most one vertex of degree two and $h_i\ge3$. If $h_i=3$ then $X_i$ consists of a two-edge path with an isolated vertex, so $a-a_i=1$. Also $a_i=8-2m_i-h_i$, with $m_i$ the number of internal edges in $T_i$, so $a_i\ge1$ when $h_i=3$. The sum of the $h_i$ is even. Thus if any $h_i=3$ there are two, forcing $a\le2$. Excluding that case below leaves $h_i=4$ throughout.

If $a=2$, the field has norm squared 14. The counts in the dirty-cell proof show that every two vertices of positive sign have both common neighbours of negative sign: seven negative vertices, each seeing at least four positive ones, exhaust the $2\binom72$ quota. Yet the four isolated vertices of the $X_i$ cells are positive and use just two signed parents on $z$. Two share such a parent, of field zero, a contradiction.

For $h_i=4$ throughout, $T_i$ has maximum internal degree one and $a_i=4-2m_i$ is even. There cannot be four isolated sites in $T_i$: at either of its two axes $j$, sites in $T_i$ require a total of $8-2m_i-2$ contacts in $X_j$ (the two cross-$T$ edges using that axis are subtracted). Each $X_j$ site has room for at most one, so $m_i\ge1$. Here cross-$T$ edges form a matching with two edges between each pair of cells, by the three $h_i=4$ totals. Thus $a_i=0,2$ only, with the isolated indicator on $T_i$ equal to $-F$.

## 3. The zero case

Suppose $a=0$. All $T_i,X_i$ cells and their primed versions have an internal perfect matching. All $T_i$ sites have one cross-$T$ contact. Every $X_i$ site sees one site in a different $T$ cell and one in a different $X$ cell, no opposing $X'$ sites. Every $T_i$ site has exactly one contact in the three $X$ cells, by the two signed-axis counts and the cross-$T$ contact. These facts apply to the primed side too.

At any $X'$ site all $u_i$ vanish: it has no $X$ contacts and shares axis $z$ with those cells, and $v_{X_i}=u_i$. Thus it has one contact in each $T_i$. Its only other possible neighbour with nonzero $u$ vector is its unique $T'$ contact, since all clean sites have zero field. Each $T_i$ contact contributes $-e_i+e_j$ where $j$ is the other $T$ cell it meets. The eigenvector equations therefore force each coordinate at that $T'$ contact to be at most 1. This applies to every $T'$ site. As the three coordinates there are at least $-1$ and sum to zero, their squared sum is at most two.

But $\sum_i\|u_i\|^2=3\cdot28=84$. On each of the 24 sites in the unprimed $T,X$ cells the vector is $-e_i+e_j$ for some $i\ne j$, contributing 48 in total. The only other nonzero values are on the 12 primed $T'$ sites and could contribute at most 24, not the required 36. This is impossible.

## 4. The chart on one side when $a=4$ or 6

Index $U$ by $0,1,2$. The tuple $(a_i)$ is $(2,2,2)$ for mode 0 ($a=6$), and after relabeling is $(0,2,2)$ for mode 1 ($a=4$). This is only a naming of axes, not an automorphism assumption. Write $q(t)$ for the internal isolation bit of a $T$ site. All $T$ sites have one cross-$T$ contact and each pair of different $T$ cells has two edges between them.

Here and below, $i,j,k$ are distinct in $U$. A site of $T_j$ whose cross-edge goes to $T_r$ needs $q(t)+[r=i]$ contacts in $X_i$: of its two contacts using axis $i$, there is the internal mate if not isolated, and the cross-edge uses $i$ precisely when $r\ne i$. There are no $T_i$–$X_i$ edges. A site of $X_i$ is isolated internally or has internal degree one, so it has one contact in each of $T_j,T_k$, or in just one of them, respectively. In the latter case a contact to $T_j$ requires a contact with $X_j$ and none with $X_k$. This follows from the one remaining contact at each of $j,k$ after clean projections. All isolated sites of $X_i$ have no cross-$X$ contacts within this side. In mode 0 all $X$ sites are internally isolated. In mode 1 there are two nonisolated sites in each of $X_1,X_2$ and none in $X_0$, so there is a matching between these two pairs and internal edges on the pairs. Their $T$ contacts are necessarily in $T_2,T_1$, respectively.

The chart includes the 24 sites in $T_0,T_1,T_2,X_0,X_1,X_2$ (positions 0 through 23, in this order), the parents for $U,z$ (24 through 31), and the root 32. Its generation is as follows.

1. In half.py, name a site of $T_i$ by $(i,j,b)$ when it matches to $(j,i,b)$ in $T_j$, with $b=0,1$. Use lexicographic order. The cross-edges thus join position pairs $0,4$; $2,8$; $6,10$ and the same pairs plus one at both ends. Choose the internal edge in each $T_i$; in mode 1 also join the other two sites in $T_0$. Keep the least choices under permutations of $U$ preserving the mode tuple and swaps of the two cross-edges of each cell pair. This yields 27 templates.
2. At $X_i$ form a list of the demanded sites from $T_j$, with repetitions by the formula above, and likewise for $T_k$ (use $j<k$). Each list has length four, except in mode 1 where the list from $T_0$ has just two entries. Complete a short list by two blanks. Try every possible pairing of entries; sort the pairs and eliminate identical lists. This labels the four $X_i$ sites in an arbitrary order. In mode 1 the blank pairs come first in each affected list, so add the two internal edges and try both matchings between them. There is no other restriction from the temporary ordering of these four sites, since their actual signs are still free.
3. In C.cpp check the common-neighbour quotas within the 24 sites. For each of the four axes, each of its three cells splits into two sites of sign zero and two of sign one. In the first cell the lowest-index site can have sign zero by sign reversal, explaining the three masks $3,5,9$. Each site on the axis can have at most one chart child neighbour of either sign on this axis. A same-sign pair needs room for its common parent. Try all sign assignments satisfying these tests. Any two axes must have one common site of signs $0,0$; as the two signs are individually balanced this enforces the four sign pairs exactly once. Add parents and the root with the prescribed edges. This gives induced charts, allowing duplicates.

## 5. Exterior traces

The six omitted parents see only the root in the chart. For a remaining child let $S$ be its trace (set of chart neighbours). Let $t_i,s_i$ count contacts in $T_i,X_i$.

* A clean site in $C_{ij}$ sees one of the two parents on $i$. Put $g=F(y)$. It sees $1+g$ sites in $T_i$ and none in the other two $T$ cells, no contacts in $X_i$ and $1-g$ contacts in each other $X$ cell. These follow from $v_{X_k}=u_k-F$. Exactly $a/2$ clean sites have $g=1$.
* A site in $T'_j$ has no visible parent. Its $F$ value $q$ is 0 or 1; $\sum t_i=3+q$ and $s_i=t_i-q$, since all six cells are disjoint from its axes. Thus $q=1$ means $t$ is a permutation of $(2,1,1)$. There are exactly $a$ such sites.
* A site in $X'_j$ sees one parent on $z$. Its value is $-q$, $q=0,1$. Here $\sum t_i=3-q$ and $s_i=t_i-1+q$ since it shares axis $z$ with every $X_i$. Thus for $q=0$ all $t_i=1$ and all $s_i=0$, and for $q=1$ the two triples coincide. Exactly $2a$ sites have $q=1$.

The program lists all 11,268 subsets with these forms, imposing as extra demands the three indicated counts. Their traces are distinguished respectively by size three, size five with no parent, and size five with a parent on $z$. Every listed set has at least three sites. Thus duplicates cannot occur in a solution.

For the chart adjacency matrix $D$, demand $14-\deg_D(i)-6[i=32]$ occurrences of each site $i$ and $2-D_{ij}-(D^2)_{ij}$ of each unordered pair $i,j$. Reject negative demands and forbid any trace using a zero demand. A trace meets each chart closed neighbourhood at most twice by $\lambda,\mu$. If the exterior child has $h$ omitted parents, where $h$ is two minus the number of visible parents, then the known $|S|+h$ neighbours in its seven-edge matching touch exactly $|S|+h-e(S)$ edges. Thus require this to be at most seven. Two selected traces cannot meet in three or more sites. These are the exact-cover filters of the type D argument.

At any unmet demand the search tries each available trace as the first still available one used in a solution at that demand. It therefore keeps earlier first choices unavailable during later trials. Choosing a trace removes conflicts and any traces touching a saturated demand. An undersupported demand rejects the branch. The 'penalty' variable affects only the choice of demand. There is no visit limit. A surviving cover would exit 4.

## 6. Receipt and control

The [terminal receipt](C-run.txt) reports 11,268 catalogue sets, 13,312 chart visits, 7,516,356 individually retained traces across the charts, no chart deficient in the size-three demand alone, 8,924 supported charts, 51,275,764 search calls, a maximum 2,774,296 calls on one chart, and **zero covers**. Thus neither remaining case admits a chart completion.

The last two lines give the following counts, before quotienting any further duplications:

| Mode | $a$ | 24-site graphs | Passed pair bound | Each axis has a sign option | Compatible signs on $U$ | With $z$ signs |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 6 | 3,796 | 3,796 | 212 | 324 | 4,096 |
| 1 | 4 | 11,220 | 11,220 | 752 | 1,960 | 9,216 |

For the **positive control** only, keep all 33 singleton equations, 252 pair equations involving at least one parent or the root, the three special demands and all zero bans; drop the equality requirements for the 276 pairs within the 24 children. [Chart 1](positive.txt) admits 60 selected traces in this relaxed test. The file lists the one-based chart number and mode, the chart's 33 adjacency masks and the 60 selected masks; bit $i$ represents site $i$. The [separate Python check](control.py) verifies the structure and the retained equations of this live control. It confirms that 144 of the 276 omitted equations fail, so it is a negative control for the full test as well. The [control builder](control_build.py) emits an auxiliary search for this one chart only, requiring exactly 60 selected traces and stopping at the first success. It does not modify the main program or feed it any input.

## 7. Reproduction

Use Python 3.10+ and GNU C++17 with assertions enabled. The package includes the input half.dat and original standard output and progress log. Use a fresh directory for replay:

~~~sh
set -eu
sha256sum -c C-SHA256SUMS
cp half.dat original.dat
python3 -B -S half.py
cmp original.dat half.dat
g++ -std=c++17 -O3 -march=native C.cpp -o C
./C <half.dat >C.out 2>progress.log
diff -u C-run.txt C.out
diff -u C.log progress.log
python3 -B -S control.py >control.out
diff -u control-run.txt control.out
python3 -B -S control_build.py
g++ -std=c++17 -O3 -march=native weak.cpp -o weak
./weak <half.dat >positive.out
diff -u positive.txt positive.out
~~~

