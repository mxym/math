# Excluding 28 exact-B points at 64 grids

**Author:** Zhang, Yongxian

**Theorem.** In a hypothetical strongly regular graph with parameters $(99,14,1,2)$ and exactly 64 induced $3\times3$ rook grids, the number $b$ of exact-B points satisfies
$$
                         8\le b\le 27 .
$$

The new step is the exclusion of $b=28$. It is a hand proof using previously established endpoint conditions. It does not exclude 64 grids or settle existence.

## 1. The six possible grid types

A line is a triangle; its degree is the number of grids containing it. A line is private if its degree is one, shared if at least two, and high if at least three. At a point, join two incident lines if they occur in a common grid. This clean graph has seven vertices, with degrees equal to the line degrees. Write $g_x$ for its edge count, the number of grids at $x$. Exact B means the clean edge set is, up to relabelling, precisely
$$
                02,03,04,12,13,14,05,56 .
$$

By the [six-case endpoint theorem](https://github.com/mxym/math/commit/3eb39e296f616d6fe2c11be6a5f46567c56e3248), $8\le b\le28$. Assume $b=28$. That theorem gives no degree-zero lines, 128 private lines and 14 degree-four lines. Every degree-four line has two B points, and all four perpendiculars at its third point in its four grids are private. No line has degree greater than four. There are $99\cdot7/3=231$ lines and $64\cdot6=384$ line-grid incidences. Thus the numbers of lines of degrees two and three satisfy
$$
 n_2+n_3=231-128-14=89,\qquad
 2n_2+3n_3=384-128-4\cdot14=200,
$$
so $n_2=67,\ n_3=22$.

Every grid has at least two private lines. Since each private line is counted once and there are 128 of them, every grid has exactly two. There is one in each direction: otherwise the direction with no private line would force the other direction entirely private by the four-line obstruction in [pairs.md §1](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8).

No clean edge joins two high axes. First, every neighbour of a degree-four axis has degree two at the B points and degree one at the remaining point. Second, suppose two degree-three axes are joined. By the [unmarked endpoint theorem](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db) the clean graph has no triangles, so their two other neighbours each form four distinct vertices. The seventh vertex is not isolated and cannot meet either saturated degree-three axis. Its edge to one of the four neighbours gives the forbidden spanning tree (two adjacent centres with two leaves each, one leaf extended by one edge), as a subgraph; see the T exclusion in the same [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8). Extra edges do not remove that subgraph.

Therefore the high lines of a grid are all parallel. Every grid is of one of the following six types, written as its two triples of parallel degrees:
$$
                 (1,2,2)\quad\text{and}\quad(1,a,c),\qquad
                         2\le a\le c\le4.
$$

## 2. An integer sent to a parallel partner

For a shared line $j$ in a grid $P$, its **partner** is the unique other shared line parallel to $j$ in $P$. The row at $(j,P)$ is
$$
                        (d,h,a,c),
$$
where $d=d_j$, $h$ is its partner's degree, and $(1,a,c)$ with $a\le c$ gives the perpendicular degrees in $P$. The two excesses from the [reverse accounting, §2](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db) are $r(P,j)=h-1$ and $b(P,j)=a+c-2$, since there are no marks. This second excess is separate from the exact-B count $b$.

Whenever the partner $K$ has degree four, send to $K$, via $P$, the pair $(d,u)$ where
$$
                u=d+1+\sum_{\substack{E\supset j\\E\ne P}}
                                  (h_E+a_E+c_E-3).              \tag{1}
$$
Here the subscripts are the rows of the other grids **on this same physical line $j$**. There is one such message per occurrence of a degree-four partner, so a degree-four line receives exactly four. A grid with two parallel degree-four lines sends one in each direction.

**Claim.** The four integers $u$ received at any $K$ sum to at most 51.

Indeed at each B point $g_x=8$. At the third point the four neighbours of the degree-four axis are private. The two remaining axes are nonisolated and can meet neither these four nor the already saturated degree-four axis; they are joined to each other. Hence $g_x=5$. Exactly $8+8+5-2\cdot4=13$ grids meet $K$, as the four grids on it each occur three times.

By (1)–(2) of the reverse accounting there are at most $64-13=51$ other A/B charges on $K$, with no overlap allowance because there are no marked grids. For each $P$ through $K$ its first-step charges are $r(P,K)=d-1$ for the partner $j$. Its terminal charges via $j$ are exactly the displayed sum in (1), since each other $E$ contributes $r(E,j)+b(E,j)$. Its other two shared lines are transverse of degree two, each in one further grid whose parallel excess is at least one. These give at least two more terminal charges, producing the $d+1$ term. The four bounds use the four separate last-grid occurrences of $K$ in the reverse formula. This proves the claim.

## 3. Weights and cancellation

Assign row weights $\rho(d,h,a,c)$ by the following rules:
* For $d=2,h=2$, the weights for $(a,c)=(2,2),(2,3)$ and all other pairs are $0,2,3$, respectively.
* For $d=2,h=3,4$ the weights are $1,3$, respectively.
* For $d=3,h=2,3,4$ the weights are $-5,-3,0$, respectively.
* For $d=4$ use $3h-15$.

The four rows of a grid of type $(a,c)$ are two copies of $(2,2,a,c)$ and one each of $(a,c,2,2),(c,a,2,2)$. Their weights sum to zero in every case:

| $(a,c)$ | Sum |
|---|---|
| $(2,2)$ | $0+0+0+0$ |
| $(2,3)$ | $2+2+1-5$ |
| $(2,4)$ | $3+3+3-9$ |
| $(3,3)$ | $3+3-3-3$ |
| $(3,4)$ | $3+3+0-6$ |
| $(4,4)$ | $3+3-3-3$ |

Give a sent pair $(d,u)$ the weight
$$
 \tau(2,u)=-[u\le7],\qquad
 \tau(3,u)=u-12,\qquad
 \tau(4,u)=-[u\le15].
$$
For a physical shared line of degree $d$ put
$$
  D=\alpha_d-\sum_{\text{its rows}}\rho
       +\sum_{\text{sent}}\tau-\sum_{\text{received}}\tau,\qquad
              (\alpha_2,\alpha_3,\alpha_4)=(6,-5,-21).
$$
Each sent pair is received exactly once. If $D\ge0$ on every shared line, summing the zero row totals over grids and cancelling these transfers gives
$$
          0\le\sum D=6\cdot67-5\cdot22-21\cdot14=-2,
$$
the desired contradiction.

## 4. All partner patterns

**Degree two.** A line receives nothing. Each of its two row weights is at most three. A negative sent weight requires a partner of degree four in one row and $u\le7$. By (1) the other row satisfies $h+a+c\le7$, so has weight at most two and cannot itself send. The two row weights sum to at most five in this case, and the one negative sent weight is $-1$. In all cases $D\ge0$.

For either higher degree write $x,y,z$ for the numbers of partners of degrees $2,3,4$, so $x+y+z=d$. Every row has $a=c=2$.

**Degree three.** Again there are no receipts. For each of the $z$ sends, (1) gives $u=11-x+z$. Hence
$$
 D=-5+5x+3y+z(z-x-1)=(z-2)^2+x(2-z)\ge0.
$$
For $z=3$ use $x=0$; otherwise both terms are nonnegative.

**Degree four.** Each of the $z$ sends has $u=16-x+z$. Before subtracting the incoming weights, the available value is
$$
                -21+9x+6y+3z-z[x>z]
                 =3+3x-3z-z[x>z].                            \tag{2}
$$
The received pairs have first coordinates $2,3,4$ with multiplicities $x,y,z$, respectively: the line receiving through each grid is paired to that grid's unique other shared parallel line. Formula (1) gives $6\le u\le10$ for a send from degree two, $10\le u\le14$ from degree three and $14\le u\le20$ from degree four. It follows directly from the three definitions of $\tau$ that
$$
\begin{array}{c|ccc}
d&2&3&4\\ \hline
\tau(d,u)\le&u-7&u-12&u-15\\
2\tau(d,u)\le&u-8&u-10&u-16
\end{array}
$$
If $x=0$, the first row and the total limit 51 bound the incoming sum by $51-12y-15z=3-3z$, equal to (2). If $x\ge1$, the second row bounds the incoming sum by
$$
 \left\lfloor(51-8x-10y-16z)/2\right\rfloor=5+x-3z.
$$
This is at most (2) because $2x-z[x>z]\ge2$. Thus $D\ge0$ also on every degree-four line. This completes the proof.

## 5. Optional arithmetic check

The original `conway99-b27-v1.tar.gz` archive has SHA-256 `c78a5d370b52faf8202475d92ed1369c1926f0760f80a17c4de6ac03a946a6c1`. The hand argument, including the two degree-four incoming-weight bounds, was independently checked. The optional arithmetic check matched the original output byte for byte; see `independent-replay.log`.

~~~sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py > audit.out
cmp run.out audit.out
~~~

The standard-library script checks the six grid types, all 36 degree-two and ten degree-three row multisets, and 2,428 degree-four row and incoming-price patterns with sum at most 51. It allows arbitrary received values in the indicated ranges when they occur in the outgoing lists, ordering within equal rows only. The proof above does not require a solver or these checks.

As a diagnostic only, the script changes the threshold to 52 and gives a nonnegative integral solution on 15 nonzero columns to the **reduced** equations for row matching, pair matching and the four totals $64,67,22,14$. The output lists every selected pattern and count. Exactly six of its degree-four lines have sum 52; it fails the true limit. It is not a graph or even a control for the full earlier count system.

