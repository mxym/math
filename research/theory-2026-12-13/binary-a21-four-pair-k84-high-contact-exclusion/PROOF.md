# At energy 84 with four distance-twenty pairs: at most thirty contacts

**Claim.** Suppose an even binary code of length 21 and size 44 has minimum distance at least ten, **exactly four** pairs at distance twenty and column energy **84**. After deleting those eight endpoints, the 36 remaining words have at most 30 **unordered** pairs at distance twelve. This is not an exclusion of energy 84 or of size 44.

Use the notation and pinned dependencies of Four84 (commit 3101c24304c60ec369cbfba553f5e816e3ec5ddc, README SHA-256 735b5a4be5a0521af9fbb32eed2d4038de00b7923529fd7ffd5bdb822bdeabb2). For the square exclusion use the four-cycle column-cost argument below. No lower bound on the contact count or result for the all-H case is required here.

## 1. Conventions and girth

Use sign rows $V$, zero positive; the Gram matrix of the columns of $[\mathbf1,V]$ is $44I+2P$, where $K=\sum_{i<j}P_{ij}^2$ is the column energy. For distinct words put $D=(d-10)/2$, calling edges of defects 1 to 4 contacts, marks, arms and H-pairs. Triangle defect sums are at most six. Work on the remaining 36 rows $Z$; $q$ is their total contact degree and $E=q/2$ the unordered count. Suppose $q>60$.

Order an assumed arm four-cycle as rows $v_0,v_1,v_2,v_3$. The two diagonals have distance ten by the triangle bound, so
$$
\Big\|\sum_i v_i\Big\|^2=4\cdot21+2(-4\cdot11+2)=0.
$$
Every other row has scalar products with this cycle summing to zero. They are of the form $1-4D$, hence consist of exactly three 1's and one $-3$: every outside row has exactly one contact to the square, and all other distances to it are ten. In particular this square is an entire arm component.

Each ordinary column on the four rows has two positive and two negative signs. Orient each column to be positive on $v_0$; this preserves $K$ and distances. Group columns by their four signs:
$$
A=(++--),\qquad B=(+--+),\qquad C=(+-+-).
$$
The first two have five columns each by the agreements on edges $01$ and $03$, respectively; the last has eleven. For any outside row, take its four scalar products against the square. Their dot product with each displayed pattern is $\pm4$ because the scalar products are three 1's and one $-3$. The patterns are orthogonal, of squared norm four. Hence on **each block** the outside row sums to $+1$ or $-1$.

For a block $J$ of length $r$ the squared norm of the sum of its ordinary columns can now be computed in two ways:
$$
44r+4\sum_{j<l\in J}P_{jl}=4r^2+40.
$$
For either five-block this gives $\sum P_{jl}=-20$ on ten pairs, so by Cauchy the energy there is at least $20^2/10=40$. For the eleven-block $C$ the sum is ten.

* If all $P_{jl}$ within $C$ are even, $\sum_{j<l\in C}P_{jl}^2\ge2\sum_{j<l\in C}|P_{jl}|\ge20$.
* Otherwise take $j,l$ in $C$ with $P_{jl}$ odd. If $w_i$ is the number of negative entries in column $i$, then $P_{ab}=22-d(a,b)\equiv w_a+w_b\pmod2$ for distinct **columns** $a,b$, including the constant column. Thus $P_{ij}+P_{il}\equiv P_{jl}\equiv1\pmod2$ for every $i$ outside $C$. Each of the eleven such columns (the two five-blocks and the constant column) supplies a different odd entry across this cut. These eleven energy terms are not inside any of the three blocks. Within $C$ integrality still gives cost at least ten. The total is at least $40+40+10+11=101$.

Thus $K\ge100$ in all cases, contrary to our hypothesis.

There are also no arm triangles, and a pentagon would have exactly one agreement per column (odd, and never consecutive), not the required 25. Thus girth is at least six.

## 2. A forced marked star

Use Four108 Sections 1–2 with the present energy. Let $h$ count H-endpoints, $W$ the other $w=36-h$ rows, and $i,j,k,t,f$ the counts in $W$ by arm degrees zero through four. Four-stars are whole components. Write $a=\tfrac12\sum_Z v$, $e=\|a\|^2$, $b=3i+2j+k-f$. For a vertex $v$ write $\delta_v,\eta_v,p_v,q_v$ for its arm degree, H-indicator, mark degree and contact degree. Then
$$
 v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |v\cdot a|\le e,\quad
 P_*=\sum_Zp_v=46+3b+3h,\quad q=88-3b-h-e .
$$
Here $h,b,e$ are even. For each cubic vertex $v$ let $l_v$ count its arm neighbours of lower degree, $l$ the sum over cubic vertices and $N=j+2k-4f$. We have $l\le\min(N,3t)$, $l\equiv N\bmod2$. Call a cubic vertex full when $l_v=0$. Let $x$ be the mark sum on cubic vertices and $m$ count full vertices having a mark. Each such vertex has one mark, and all other cubic vertices have $p_v\le l_v$. Thus $m\ge x-l$.

The short highscreen.py uses these necessary conditions:

* Try even $h$ from 0 to 36, all nonnegative counts summing to $w$ with $j\ge4f$, even $b$ and all even $e$ from 0 through $26-3b-h$. This is the entire $q>60$ range, not just three selected $q$ values. For each allowed $l$, use $x\le C=\min(3t,t+\lfloor2l/3\rfloor)$ (Four108 Section 2). When $q\le66$, cap $C$ also at $\lfloor(3t+5l)/6\rfloor$ by Four84 Section 2.1.
* The isolates and leaves have mark sum at most $L=i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor)$. The four-star centres have none. Among degree-two vertices at most $N-l$ have a noncubic neighbour, and those with two cubic neighbours have at most five marks (Four108 Section 3.2). Thus their mark sum is at most $G=\min(k\min(6,\lfloor(16+e)/4\rfloor),5k+N-l)$.
* Try the total mark degree $A$ on H from $\max(0,P_*-C-L-G)$ to $\min(P_*,5h)$ and its contact degree $y$ from 0 to $q$. If $A>9h/2$ some H-pair has ten marks, so $y\ge h-2-\min(10,h/2-1)$ by Four108 Section 2: the other H-vertices outside this pair and its marks each have at least one contact.
* With $d=20h-4A-2y$, the product of the H sum with $a$, require
$$
 d^2\le e\{h(h+4)-8(2A-P_*)_+-8(y-E)_+\},\qquad
 (2e-d)^2\le e\{w(w-16)+12b-8(P_*-2A)_+-8(E-y)_+\}.
$$
These are Four100 Section 3.2's norm tests: each internal unit of defect costs eight in the squared norm of a sum. The program also requires the second braces nonnegative.

Only $q=68,70,72$ remain (245, 75 and 10 rows respectively), with
$$
 4(P_*-L-G-A-l)-(3t-l)\ge8.
$$
Thus $4m>3t-l$. If every full marked vertex had at least one neighbour outside their set, we would have $m\le3(t-m)-l$ by counting the cubic-to-cubic incidences on its complement. This contradicts the strict inequality. There is a full marked root with **all three** arm neighbours full and marked.

## 3. Simultaneous extension on the three branches

Use exactly the 34 marked charts from Four92 Section 2.2 (charts.py edge); each fixes a root $x$, its three arm neighbours, all six grandchildren and its one mark. For each branch separately, with child $y$, use the sixteen-anchor generation from that section and Four84 Section 2.1: add the four grandchildren of $y$ not through $x$, and its mark. In particular the four grandchildren are new by girth and the root mark's distances to its eleven-word neighbourhood. The mark of $y$ is new as $y$ has distance ten to the root mark and the other two neighbours of $x$ and the four grandchildren through those two neighbours; the two through $y$ are its arm neighbours, not marks. Translate $y$ to zero and use the three five-blocks on its arms. Its mark agreement set uses one slot of each block and four residual slots. Each new grandchild has support the entire home block, two slots in each of the other blocks and one residual slot. Try all such choices with sibling distance ten and all mutual distances at least ten. Apply the same exterior pool as in Four92: weights ten or twelve relative to $x$, distances at least ten but not twenty to the eleven, not eighteen to the ten with arms and not sixteen to $x$ or its three neighbours.

The only new scoring threshold for these separate trials is **four**, using $E\le36$ just proved. With $c$ contacts in the sixteen, score a compatible exterior subset by twice its size minus its internal contacts and its contacts into the sixteen. Taking the actual twenty other words yields at least
$$
 2\cdot20-E+c\ge4+c.
$$
So require a subset meeting $4+c$. This uses only true exterior words at distances at least ten and not twenty to the fixed words and each other. The possible routine of Four84 Section 2.1 starts with weight two minus the number of contacts to the sixteen. Nonpositive weights can be discarded without reducing the score. Branch on the last selected word, charge each of its contact predecessors one and again discard nonpositive weights. The remaining positive sum bounds further score from above. No choice of deleted pairs is required in this calculation.

Only 6,198 of the 2,393,171 sixteen-word lists pass. For each root chart separately, keep a list of passing five-word extensions for each **specified** branch; the charts on the three sides must agree on the very same eleven fixed words. For all three sides to occur simultaneously, every two distinct words across their extensions must have distance at least ten and not twenty. We explicitly **allow identical words across different branches**: they might represent one and the same word, and we impose no further restrictions on such coincidences. This is a relaxation, not a claim that every overlap can occur.

On 32 root charts all three lists are nonempty. Test each of the 184,516 choices for the first two sides: eight survive. With these fixed, 804 choices for the third side are tested and none pass both cross checks. This contradicts the forced star and proves $q\le60$.

## 4. Replay

Use **sh replay.sh** in a fresh directory with Python 3.10 or newer (standard library), GNU C++20, sha256sum and cmp. Assertions must remain enabled. The chart hash is the public Four92 hash. The deterministic terminal comparisons cover both the integer range and all three-way compatibility checks.
