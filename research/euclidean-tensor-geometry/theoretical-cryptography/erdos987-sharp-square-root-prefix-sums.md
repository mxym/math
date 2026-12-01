# A square-root upper bound for Erdős problem 987

Research note, 2026-12-01.

**Theorem.** There is a sequence $(x_n)_{n\ge0}$ in $(0,1)$ and an absolute constant $C$ such that for every integer $k\ge1$,
$
\sup_{N\ge1}\left|\sum_{0\le n<N}e^{2\pi i k x_n}\right|
\le C\sqrt{k}.
$
This removes the logarithm from the $O(\sqrt{k\log(2k)})$ upper bound in Alexeev–Putterman–Sawhney–Sellke–Valiant, *Short proofs in combinatorics, probability and number theory II*, [§3, Theorem 3.1](https://arxiv.org/pdf/2604.06609#page=8). It matches the frequency order of [Clunie's infinitely-often lower bound](https://doi.org/10.1112/jlms/s1-42.1.133) for the smaller limsup over prefix lengths, also recorded explicitly in [Erdős's follow-up, item 1](https://www.renyi.hu/~p_erdos/1975-31.pdf#page=1). The question as phrased in [#987](https://www.erdosproblems.com/987), whether an $o(k)$ bound is possible, was already settled. The binary scrambling is borrowed from the 2026 paper. The two changes are a support-sensitive partial coloring within each level and the exact subsequent averaging factors in the Fourier recurrence. Targeted searches located the prior $O(\sqrt{k\log(2k)})$, not this improvement.

Write $e(t)=e^{2\pi i t}$.

## 1. A finite grouped coloring lemma

Let $D=2^\ell$. Suppose groups indexed by $h=0,1,\ldots,\ell$ contain at most $2D2^h$ real row vectors each, all in $\mathbb R^D$; each row in group h has at most $2^{\ell-h}$ nonzero entries, of absolute value at most 1. Then there is a sign vector $\varepsilon\in\{-1,1\}^D$ for which every row $v$ in group h satisfies
$
|\langle v,\varepsilon\rangle|\ll 2^{(\ell-h)/2}(h+1)^{3/2}.
\tag{1}
$
All constants here and later are absolute.

We use [Lovett–Meka, *Constructive Discrepancy Minimization by Walking on The Edges*, Theorem 4](https://arxiv.org/pdf/1203.5747#page=3). Given any $s$ free variables, an initial $x_0\in[-1,1]^s$, and finitely many rows $v_j$ with thresholds $c_j$ satisfying $\sum_j e^{-c_j^2/16}\le s/16$, it gives a move in the cube with each row change at most $c_j\|v_j\|_2$, fixing at least half the variables at signs. The exact existential version follows from the theorem's $1-\delta$ form by taking $\delta\downarrow0$ and using compactness; extract a subsequence on which the same at least $\lceil s/2\rceil$ coordinates and signs are nearly fixed. We use the theorem for arbitrary real vectors, not only incidence vectors.

Start at zero. At a stage with s free variables restrict every row to those coordinates and delete any then-zero row, whose change is automatically zero. Assign threshold
$
c_h=4\sqrt{\log(16D/s)+(h+1)\log4}
$
to group h. The exponential criterion holds since
$\sum_h 2D\,2^h(s/(16D))4^{-(h+1)}\le s/16$.
Freeze the coordinates at signs and repeat from the current fractional values on the remaining free coordinates. For a fixed group h, the Euclidean row norm at that stage is at most $\sqrt{\min(s,2^{\ell-h})}$. Put $q=\log_2(D/s)$. Between nonempty stages q increases by at least one. The total row change is therefore bounded by a constant times
$
2^{(\ell-h)/2}\sum_{\text{stages}}
 \min\{1,2^{-(q-h)/2}\}\sqrt{q+h+1}.
$
For $q\le h$ there are at most $h+1$ stages, each costing $O(\sqrt{h+1})$ inside the sum. For $q>h$, sum a decreasing exponential times a square root over unit intervals in $q-h$; the bound is $O(\sqrt{h+1})$. This proves (1). Real and imaginary parts of complex rows can be counted separately; if both satisfy (1), their complex absolute contribution satisfies it with an extra absolute factor.

## 2. Choosing the levels of the binary tree

Let $d_\ell(n)=\lfloor n/2^\ell\rfloor\bmod2$. At each level $\ell\ge0$ we choose a bit $\eta_{\ell,u}$ for every $0\le u<2^\ell$. Define the output digits and their finite truncations by
$
y_\ell(n)=d_\ell(n)\mathbin{\oplus}\eta_{\ell,n\bmod 2^\ell},\qquad
x_n^{(\ell)}=\sum_{0\le j<\ell} y_j(n)\,2^{-j-1},\qquad
x_n=\lim_{\ell\to\infty}x_n^{(\ell)}\pmod1.
$
The output prefix of length $\ell$ depends only on $n\bmod 2^\ell$. Moreover the map $u\mapsto x_u^{(\ell)}$ is a bijection onto the grid with spacing $2^{-\ell}$, because one can recover input bits successively from output bits, using the already recovered lower input prefix to find the flip bit. No randomness is required for this property.

Once levels below $\ell$ have been fixed, choose all $\varepsilon_u=(-1)^{\eta_{\ell,u}}$ simultaneously. Write $D=2^\ell$. For every $0\le r\le\ell$, partition $\{0,\ldots,D-1\}$ into the aligned intervals $I=[a2^r,(a+1)2^r)$. The group $h=\ell-r$ consists of the real and imaginary parts of the rows
$
\left(1_{\{u\in I\}}e(kx_u^{(\ell)})\right)_{0\le u<D}
\quad (I\text{ as above},\ 0\le k<D).
$
There are precisely $2D\,2^h$ rows with multiplicity and support at most $2^r$. Frequencies modulo D suffice here because $D x_u^{(\ell)}$ is integral. Applying (1) then gives, for every such I and every integer k,
$
\left|\sum_{u\in I}\varepsilon_u e(k x_u^{(\ell)})\right|
\ll 2^{r/2}(\ell-r+1)^{3/2}.
\tag{2}
$
This may be done successively at each level: (2) involves only prior levels and the signs just chosen, so choosing later signs never changes it. It gives one infinite choice with uniform constant, not a different choice for each k, block, or prefix. Alternatively, choose the first satisfactory sign vector in a fixed finite order each time, with an absolute constant that works in (1).

## 3. Propagation of one binary refinement: the cell-average argument

Fix an arbitrary dyadic block $J=[P2^r,(P+1)2^r)$ of indices and an integer $k\ge1$. Let $I_\ell(n)=[x_n^{(\ell)},x_n^{(\ell)}+2^{-\ell})$, and let $F_\ell(n)=2^\ell\int_{I_\ell(n)}e(kt)\,dt$. These cell averages tend to $e(kx_n)$ by continuity. Within J the $r$-cells partition $[0,1)$ because the low r input residues run through all r-bit words and the output prefix is a grid bijection. Thus
$
\sum_{n\in J}F_r(n)=2^r\int_0^1e(kt)\,dt=0.
\tag{3}
$
This takes care of grid resonances as well.

For $\ell\ge r$, write $\beta=2^{-\ell-1}$ and $A=\beta^{-1}\int_0^\beta e(kt)\,dt$. The averages over the left and right halves of $I_\ell(n)$ are $e(kx_n^{(\ell)})A$ and $e(kx_n^{(\ell)})e(k\beta)A$. The coarse mean is their half-sum, and the next output digit $y_\ell(n)$ chooses a half. Therefore
$
F_{\ell+1}(n)-F_\ell(n)
=e(kx_n^{(\ell)})\,(-1)^{y_\ell(n)}
\frac{1-e(k\beta)}2\,A.
$
On J the input digit $d_\ell(n)$ is constant for $\ell\ge r$. The residues $u=n\bmod 2^\ell$ run once through the aligned interval I beginning at $(P\bmod 2^{\ell-r})2^r$ and of length $2^r$, even when P is large. By the fixed digit and the periodicity of $x_n^{(\ell)}$, the sum of the first signed factor is
$
(-1)^{d_\ell(P2^r)}\sum_{u\in I}\varepsilon_u e(kx_u^{(\ell)}),
$
bounded by (2). The remaining coefficient has exact magnitude
$
\left|\frac{1-e(k\beta)}2 A\right|
=\frac{\sin^2(\pi k\beta)}{\pi k\beta}
\le\min\bigl(\pi k\beta,(\pi k\beta)^{-1}\bigr)
\ll\min(k/2^\ell,\,2^\ell/k).
\tag{4}
$
This decay holds in both directions from the frequency scale. Equivalently, (4) retains the future averaging in the recurrence of the raw truncated Fourier sums, rather than bounding each such averaging factor by 1.

Now telescope the cell averages in $\ell$ and use (2)–(4), with absolute convergence for each fixed k and r. The resulting dyadic block sum $B_{P,r}(k)=\sum_{n\in J}e(kx_n)$ satisfies
$
|B_{P,r}(k)|\ll 2^{r/2}\sum_{\ell\ge r}
 (\ell-r+1)^{3/2}\min(k/2^\ell,\,2^\ell/k).
\tag{5}
$
The estimate is uniform in P. No uniform limit over k is needed: the row bounds hold for each finite layer simultaneously in all frequencies, and we pass to the limit for each k and block.

## 4. Summation over dyadic block sizes

Let $b=\lfloor\log_2 k\rfloor$. In (5), the minimum is at most $2\cdot2^{-|\ell-b|}$.
If $r\le b$, use
$\ell-r+1\le (b-r+1)(|\ell-b|+1)$
and sum to obtain $O(2^{r/2}(b-r+1)^{3/2})$. If $r>b$, shift $\ell=r+j$ to obtain $O(2^{b-r/2})$. These bounds are uniform in P. Every finite prefix $[0,N)$ is a disjoint union of aligned dyadic blocks containing at most one block for each r, by the binary expansion of N. Summing the upper bounds over every r costs at most
$
O\left(2^{b/2}
 \left(\sum_{s\ge0}2^{-s/2}(s+1)^{3/2}
       +\sum_{s\ge1}2^{-s/2}\right)\right)
=O(\sqrt{k}).
$
Finally translate all $x_n$ by the same value modulo 1, avoiding the countably many translates that put any point at 0. This puts the representative sequence in $(0,1)$, and absolute Fourier sums do not change.

## Scope and finite cross-checks

The bound has the same frequency order as Clunie's universal lower bound along infinitely many k. It does not assert a sharp leading constant, a lower bound for every frequency, or that the original question was previously unsolved.

For finite consistency checks, one random prefix tree down to level 9 was generated with Python Random(987). All 11 truncation lengths 0 through 10 gave exact permutations of the dyadic grids. In 6,500 sampled level/block/frequency cases, including block locations up to $2^{45}-1$ and resonances $2^r\mid k$, the aligned residue groups and the constancy of the next input bit were checked. Across 151,361 point incidences, the equivalent finite Fourier recurrence for the unaveraged sums was verified by coefficient multiplicities in the integer group ring of the cyclic group of order $2^{\ell+1}$, comparing the doubled identity. Another 2,500 coefficient checks verified the binary expansion of the finite products of the averaging factors, including coincident exponents. These are checks on the indexing and local identities, not tests of the infinite theorem.
