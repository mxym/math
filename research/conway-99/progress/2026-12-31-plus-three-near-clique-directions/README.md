# A global bank of at most 627 near-Hoffman directions

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2). For **every** 22-set U containing precisely one edge, form the integral black direction
$$
F_U=(A+4I){\bf1}_U-4{\bf1}.
$$
Counting up to overall sign, at most **627 different directions** occur in the whole graph; at most **91** of them can be nonzero at a specified station. This is *not* a bound of 627 on the number of sets U or square presentations. Both statements hold without a modular rank, palette, or native-set assumption. In fact they bound all length-squared-14 roots in the integral dual sublattice described below, whether or not supplied by U.

## The individual direction

The identities $A^2=12I-A+2J$ and $(A+4I)^2=7(A+4I)+2J$ show that $AF_U=3F_U$, its sum is zero, and its norm squared is $14e(U)$. It takes the two values +1 on the ends of the edge in U, and zero on the other twenty sites of U. For any integral +3 eigenvector H, $F_U\cdot H=7{\bf1}_U\cdot H$.

Any integral +3 eigenvector of norm squared 14 has seven positive and seven negative entries, all unit. Indeed its total sum is zero. A positive entry of size at least two leaves total positive mass at most six, at most four away from that vertex, while its own neighbor sum must be at least six. Negate for negative entries. Each shore has minimum internal degree three, since the internal degree equals three plus the opposite degree. The maximum internal degree is four: for a vertex of internal degree d its d neighbors send at least $2d-2\lfloor d/2\rfloor$ adjacencies to the other $6-d$ vertices because its link is a matching. The latter accommodate at most $2(6-d)$. All internal degrees three are impossible on seven sites by parity. At degree four there is equality: the four neighbors form two matched edges; the two other sites each meet one end of each pair (an adjacent pair already has its cap) and must be adjacent. Thus each shore has one degree-four center and six degree-three sites. The only cross-edge joins the centers. The residual same-shore codegrees in this seven-graph are one on seven pairs forming a triangle-free graph, zero otherwise. Its opposite center sees only its center and so spends no same-shore pair. Every external station sees equally many sites of either shore, at most two by triangle-freeness. Seven external sites touch two on each shore, 61 touch one, 17 neither, since the seven sites on one side send $7\cdot14-22-1=75$ incidences out of both shores.

## One root system for the whole graph

Let L be the integral +3 eigenspace lattice and $L'=\{v\in L:v\cdot L\subset 7\mathbb Z\}$. Norm-14 members of L' form a finite simply-laced reduced root system in their real span after scaling lengths by $1/\sqrt7$: the reflections $w\mapsto w-(v\cdot w/7)v$ preserve L'. In particular the directions are counted only once, not once per supporting set. We use the standard finite crystallographic root system classification, with squared root lengths two after scaling. The projector onto the actual +3 eigenspace is
$$
E=(A+4I-2J/11)/7,
$$
of rank 54 and diagonal 6/11. For the orthogonal projection Q onto any root subsystem's span, $E-Q\succeq0$. Every actual root takes only 0 and ±1 at each station, including those roots implied by the classification.

### No D14 subsystem

Use the standard coordinates $e_i\pm e_j$ for D14 in the original normalization: the fourteen real vectors $e_i$ are orthogonal and each has squared norm 7. Their values at any station are either all zero, a single signed unit, or fourteen signed halves, since all their signed pair sums are in $\{-1,0,1\}$. Let h be the number of half stations and M their $h\times14$ sign matrix. A coordinate has precisely $q=7-h/4$ unit stations. If h were zero, seven signed units could not have zero sum. Orthogonality gives $M^tM=hI$, so $h=16,20,24,28$.

For two distinct half stations, with adjacency flag a, the absolute value of their sign dot product minus $4a-8/11$ is at most $14/11$: apply the two-by-two bound to $E-Q$ with $Q(x,y)=M_x\cdot M_y/28$. The dot product is 2 modulo 4 for equal sign parity, 0 otherwise. It is therefore exactly $4a-2[\text{same parity}]$. For one parity class of size s, the number of neighbors in the other class is fixed: using the diagonal of $(MM^t)^2=hMM^t$ gives $b=(7h/2-48-s)/4$. Checking both class sizes and the cross-edge count gives sizes $h/2,h/2$ and $b=(3h-48)/4$, including the exclusion of an empty class.

Within each parity class the projected residual vectors are identical: their mutual entries of $E-Q$ equal their common diagonal $1/22$. A coordinate not constant within the class consequently has its unit stations adjacent precisely to the half stations of matching sign there, by subtracting two entries $7E(x,y)=[x\sim y]-2/11$. By Bessel applied to the indicator of either half class and the fourteen orthogonal sign columns of M, at most two coordinates are constant on that class. At least ten coordinates are mixed on both. For each, the total sum of its half signs has absolute value at most $2q$, because its full coordinate vector sums to zero. Thus each of its q unit stations sees at least $h/2-q$ half stations. For $h=16,20,24$ these ten groups of unit stations alone demand respectively 300, 560, 550 common-neighbor incidences on distinct pairs of half stations. The entire graph permits at most $2\binom h2-bh/2$: respectively 240, 350, 480. For $h=28$, all coordinate vectors are supported on the half stations, so $A_H M=3M$ on that induced graph. But $MM^t=16I-2\operatorname{diag}(J_{14},J_{14})+4A_H$. Multiplication by M and $M^tM=28I$ give zero column sums separately in each class. Applying this same formula to a class indicator then gives zero neighbors in that class from the opposite class, contradicting $b=9$. This excludes D14 and hence every larger D subsystem.

### No A24 subsystem

Use 25 vectors $v_i$ of sum zero with mutual products $7(\delta_{ij}-1/25)$, whose differences are the roots. At each physical site x the displayed values have the form $s_x([i\in B_x]-k_x/25)$, $s_x=\pm1$, choosing the smaller side $k_x=|B_x|\le12$; take the empty side for a constant site. The diagonal of the subsystem projector gives $k_x(1-k_x/25)\le42/11$, so $k_x\le4$. Write $w_i=|\{x:i\in B_x\}|$. Pairwise squared distance 14 forces pairwise intersections $c_{ij}=(w_i+w_j-14)/2\ge0$, so all $w_i$ have the same parity. Their sum is at least $7\cdot25$; for each i, $\sum_{j\ne i}c_{ij}\le3w_i$ gives $w_i\le7(25-2)/(25-8)<10$.

There can be at most fourteen size-seven rows, since they are disjoint. Exhausting the nondecreasing 25-tuples with the preceding integer constraints gives only 24 or 25 size-eight rows and, in the former case, one size-six row (the elementary enumeration is included). At each size-eight row i, at least seven of its eight sites have size four: its intersections with the other size-eight rows total at least 23, each site contributing at most three. Two such four-sites of the same sign containing i must be adjacent. Indeed their subsystem Gram entry times seven is $c-16/25$, where $c\ge1$ is their block intersection. The residual diagonal times seven is $\eta=16/25-2/11<1/2$; at a nonedge the residual cross times seven would be $\eta-c<-\eta$. Thus at least four of the seven sites form a clique, contrary to the unique cap of an edge. This excludes A24, hence all larger A.

### Counting

No E8 component occurs: evaluation at a station is an integral weight on the coroots, taking just 0 and ±1 on roots. Choose a Weyl chamber making it dominant. The coefficients of the highest E8 root on the simple roots are all at least two, so that weight must be zero. This at every site contradicts a nonzero E8 root. By ADE classification the remaining components have types $A_r, r\le23; D_r,r\le13; E_6,E_7$. Their respective unoriented root counts are $r(r+1)/2,r(r-1),36,63$. The integer partition calculation at total rank at most 54 has maximum 627 (as a *numerical allowance*, four D13's and an A2; no realization asserted).

The standard tight-frame identity on an irreducible root system gives $\sum_{\text{axes}} vv^t=14m/r\;Q$ for m unoriented roots in rank r, in the present coordinates. Indeed the sum is Weyl invariant and scalar on the irreducible span, and its trace is $14m$. Here $2m/r\le24$ on every remaining component. Summing and taking a station diagonal gives at most $7\cdot24\cdot6/11<92$ roots nonzero there, because every actual entry is 0 or ±1.

Standard-library replay of the finite cases, including the A24 cardinality exhaustion:
~~~
python3 -IB verify.py
~~~
