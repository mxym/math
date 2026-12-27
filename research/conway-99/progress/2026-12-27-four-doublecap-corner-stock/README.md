# All four tight double-cap populations share the noncube corner stock

Zhang, Yongxian

Let $X_0,X_9,X_{16},X_{18}$ be the populations of the four genuine tight 125 double-cap types in the two no-230 rank-38 fourth supports with genuine 125. The subscripts are **orbit labels**, not norms. Let $K,P$ be the actual cube and prism counts. Write $Q=X_0+X_9+X_{16}+X_{18}$. Then, on the same physical graph,
$$
\begin{aligned}
5X_0+6X_9+6X_{16}+6X_{18}+48K &\le166320,\\
5X_0+12X_9+12X_{18}+48K &\le166320,\\
X_0+2X_9+16K &\le49896+12P .
\end{aligned}
$$
In particular $Q\le\lfloor(166320-48K)/5\rfloor$. At $K=2908$ the entire four-type bank has at most **5,347** fields. This is not an unconditional bound of 5,347 when the cube stock is smaller.

## Two resources on one ordinary root triangle

No 125 or rank assumption is used in this paragraph. In the link of each vertex $p$, write $i^*$ for the triangular mate of $i$. Each nonneighbor of $p$ is $[ij]$, the unique other common neighbor of the distinct nonmates $i,j\in N(p)$. Take an **unordered** triple of labels from three distinct mate classes, $x_0,x_1,x_2$. There are $99\binom73\,2^3=27720$ rooted triples. Write $w_i=[x_jx_k]$ for the outer cell opposite $i$. A corner ticket is an adjacency between two of the three cells. The cube–prism count (commit bba21900b02e1f08804dd7fbaa1f310ba5cab69a) gives $F=8316-6P$ such incidences on valid triples; no triple contains three, and $D$ denotes the number of twice-ticketed triples. There are exactly $27720-F+D$ triples with all three cells independent. Every actual cube uses eight such triples, each with distinct physical rooted triple; conversely the three cells have at most one common neighbor different from the root labels. The number not completed to a cube is therefore exactly
$$Z=27720-F+D-8K.$$

On an independent-cell triple the pair $w_j,w_k$ already sees its common root $x_i$. Let $z_i$ be its other common neighbor. If $z_i$ sees $x_j$, draw the arrow $i\to j$. There is no self-arrow: all $w_j,w_k,z_i$ would lie in the matching $N(x_i)$, with $z_i$ adjacent to both others. Nor can both other labels be hit: $z_i$ would be either $p$ or $w_i$, impossible since $p$ sees none of the cells and the cells are independent. Each physical triple thus has one of exactly $3^3=27$ coarse arrow assignments (no assertion that they are all realizable). A cube has $z_0=z_1=z_2$ and no such arrow: its antipode is not adjacent to any $x_i$ by the induced-cube condition.

**Total arc budget.** A rooted arrow $i\to j$ determines the directed starting pair $(x_j,x_i)$ at $p$; any such pair creates an arrow on *at most one* rooted triple. Set $a=x_j,b=x_i,c=x_k$. In the matching of $N(a)$ the mate of $[ab]$ must be $z_i=[au]$: it sees both $a$ and $[ab]$. So $u$ is uniquely determined, $u\ne b$. The other common neighbor of $b$ and $[au]$ besides $[ab]$ is then $[bc]$, and recovers $c$. The case $u=b^*$ is impossible, since $b^*$ itself would use up this other common neighbor. Thus $\{[ab],[au]\}$ is a valid corner ticket at $a$ of the triple $\{a,b,u\}$, with $b$ chosen as the starting label of that ticket. In particular there are at most $2F$ such oriented starts.

There is a further *actual* deduction of two starts for each double-ticketed triple. For example let $\{a,b,u\}$ be paid at $a$ and $u$. Then $[au]$ sees both $[ab]$ and $[bu]$. Trying to use the $a$-ticket starting at $b$ makes its recovered $[bc]$ necessarily $[bu]$, so $c=u$. But $[au]=[ac]$ would then be a cell of the desired independent triple while next to $[ab]$, impossible. The $u$-ticket starting at $b$ fails for exactly the same reason. These failed starts are distinct globally: the ticket and its orientation already specify the whole triple. Therefore the sum $T$ of all arrows on the actual zero-ticket noncube triples satisfies
$$T\le2F-2D.$$
This is a stock of physical arrows on physical triples, not of independently chosen points per template.

## Which sources can use the same rooted triple

In canonical template labels types #0 and #9 each contribute the rooted triple $(p;x_0,x_1,x_2)=(0;7,8,9)$, forgetting the order of the last three sites. The two other types each contribute **two** distinct rooted triples, $(0;7,8,9)$ and $(4;10,11,12)$. If multiple descriptions of an actual template are possible, fix one realization per actual source; for #16 and #18 the two roots in a realization are different. All six intrinsic roles have three independent cells and at least two physically distinct $z_i$ already named, so none represents a cube. Other triples of these sources are not counted.

On any such physical rooted unordered triple, let $(n_0,n_9,n_{16},n_{18})$ count the distinct sources that paid one of the designated roles there. The following are coordinatewise maximal vectors in the conservative compatibility test; any actual vector is at most one of the vectors on its line.

| Number of arrows | Possible maximal vectors |
|---|---|
| 0 | $(0,0,0,0)$ |
| 1 | $(0,0,2,1)$ |
| 2 | $(0,0,2,2)$ or $(0,1,2,0)$ |
| 3 | $(3,0,0,0)$ or $(0,1,0,0)$ |

Here is a reproducible finite proof, without enumerating graphs on 99 vertices. Specify an order on the physical triple. The six intrinsic roles and its six permutations give 36 ordered candidates. All three $w_i$ of each candidate are named. If the additional common neighbor $z_i$ is named, its neighbors among the triple give the exact arrow or its absence. If it is not named, keep the absent arrow, and try each possible target $x_j$. The common neighbor $z_i$ would have to be the unique triangle cap of $x_j$ with the one cell of $\{w_k:k\ne i\}$ that sees $x_j$. If this cap is named and does not see the other required cell then the arrow cannot occur. All unruled arrows are retained.

For each pair of candidate roles equate the root and the three corresponding ordered neighbors. If the supported common-neighbor lists of an identified pair together exceed the physical codegree (one or two), branch on *every* further identification that could cure the excess, keeping all induced adjacencies. A realization must follow at least one such branch. This is only a necessary test. At a branch with no further requirement, discard the possibility of **two distinct** sources if they share six positive sites and a clean signed key, by the applicable theorem b323282b6e22288720dc16f670564e44e87f6924. A common positive diagonal of a clean signed square in both fields is enough, since the two common neighbors are fixed by the physical graph.

There is no hidden multiplicity within an ordered role. For #16/#18 the self-comparison already yields six positives and a common clean key. For #0/#9 each self-comparison fixes labels $0,1,2,3,7,\ldots,12$, hence in particular a complete signed native two-cross ticket with the *same ordered role*. That ticket has at most one field in that role by f25a669d7a0df1d60e336b7f8b10c5b59cb2edc2. Distinct candidate role labels may still describe one field; counting instead pairwise compatible **distinct** fields only enlarges the upper bound. Enumerate all cliques of the 36-role compatibility graph in each of the 27 arrow assignments. The checker verifies the displayed maxima directly. In particular the #0 three-cycle cannot share its triple with any of the other three types.

## Elimination and present numerical limits

For $t$ arrows, the table gives both
$$
5n_0+6n_9+3n_{16}+3n_{18}\le3(2+t),\qquad
5n_0+12n_9+6n_{18}\le3(2+t).
$$
Summing over **the same $Z$ triples** uses $(X_0,X_9,2X_{16},2X_{18})$ on the left. Since $2Z+T\le55440-16K$, this proves the first two stated bounds; both $D$ and $P$ have canceled. Also $n_0+2n_9\le t$. The old third-cube bound $8K\le16632+D+12P$ now proves the third inequality. An additional useful combined form is $Q\le\min(3Z,3T/2,3(Z+T)/4)$, from the same small table. No two different field ledgers have been added.

The previous joint two-cross price $X_0+3X_9+2X_{18}\le16632-12P$ and one-hole price $40K+X_{16}\le116424$ remain valid simultaneously. At $K=2908$ at least 275 prisms are required by $8K\le20790+9P$; the old two inequalities by themselves then give $Q\le13436$, versus **5347** now. At $P=0,\ K=2598$, the new price gives $Q\le8323$. These are comparable conditional ceilings, not assertions that the extreme graph parameters occur.

For the two supports let $A$ be all genuine 125s and $B$ the three bottom $a=2$ types, disjoint from these $a=0$ four. The joint original-coordinate price and $B\le3K+4U_{228}$ yield $A-B\ge15029-3K$ (plus the previously established nonnegative reserve). Consequently
$$
5(A-B-Q)\ge33K-91175
$$
before those reserves, and at $K=2908$ at least **958 actual 125s** are outside both the three bottom and four tight double-cap types. This does not exclude the supports. In particular a nontight source may still pay two retained fees and the global number of actual short-pair cover vertices is not bounded here.

Run `node verify.cjs` (no libraries, solver or outside data). Pinned native bitmasks are the same as the two-cross and cube/prism packages, not new candidate populations.