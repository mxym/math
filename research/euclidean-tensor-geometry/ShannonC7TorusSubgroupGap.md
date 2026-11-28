# The exact subgroup packing threshold around the seven-cycle in five dimensions

Let $\mathbb T=\mathbb R/\mathbb Z$, $\|x\|_{\mathbb T}=\min_{k\in\mathbb Z}|x-k|$, and for a finite subgroup $G\le\mathbb T^d$ with at least two points put
$$
\delta(G)=\min_{0\ne g\in G}\max_j\|g_j\|_{\mathbb T}.
$$
This is the largest side length of equal axis-parallel cubes with disjoint **interiors** centered on $G$. Real coordinates and all finite abelian group types are allowed. Translation gives the same statements for one coset of a subgroup.

**Five-dimensional gap theorem.** The largest order at $\delta(G)\ge 2/7$ is **343**, with one equality class. If $|G|>343$, the sharp upper bound on $\delta(G)$ is instead **$54/191=108/382$**. Equality in this second bound requires $|G|=382$ and, up to permutations and independent reflections of the coordinates, the unique subgroup is
$$
\{\,t(1,7,7^2,7^3,7^4)/382\bmod1 : t\in\mathbb Z/382\mathbb Z\,\}.
$$
Thus no finite subgroup above order 343 has distance in $(54/191,2/7]$ or higher. The group of order 382 is [Polak and Schrijver's construction, Proposition 2.1](https://arxiv.org/abs/1808.07438); it is **not new**. What the theorem adds is optimality and rigidity amongst all finite subgroups above order 343, not just geometric progressions of frequencies or fixed orders.

For completeness the exact $2/7$ packing numbers through five dimensions are:

| Dimension | Maximum order | Representatives, up to signed coordinate permutations |
|---|---:|---|
| 1 | 3 | cyclic frequencies $(1)$ |
| 2 | 10 | cyclic $(1,3)$ |
| 3 | 31 | cyclic $(1,3,9)$ |
| 4 | 105 | cyclic $(1,3,10,30)$ and $(1,3,10,31)$ |
| 5 | 343 | the single rank-three $7$-torsion subgroup below |

A cyclic frequency vector at order $n$ denotes $t\mapsto (ta_1/n,\ldots,ta_d/n)\bmod1$. Reparametrizing the source group does not change its image. The order-343 class can be written
$$
(x,y,z)\longmapsto (x,y,z,x+y+3z,2x+4y+z)/7\bmod1
\quad ((x,y,z)\in\mathbb F_7^3).
$$
[Baumert et al., Theorem 7](https://www-math.mit.edu/~rstan/pubs/pubfiles/17.pdf) exhibit the same class with last two forms $2x+2y+2z,\,2x+4y+6z$. Our classification also checks this equivalence. The existence of 343 points is therefore not a new lower bound.

## A finite reduction with no grid assumption

For any $\delta>0$ in the range used here, an arbitrary $\delta$-separated configuration in $\mathbb T^j$ has size at most $H_j$, where $H_0=1$ and $H_j=\lfloor H_{j-1}/\delta\rfloor$. Indeed, points with one coordinate in a half-open arc of length $\delta$ must still be separated in their projections on the other coordinates. A uniformly translated arc contains each original point with probability $\delta$, so $|C|\delta\le H_{j-1}$. The open end of the arc matters at equality. The two sequences here are
$$
(1,3,10,35,122,427)\quad(\delta=2/7),\qquad
(1,3,10,35,123,435)\quad(\delta=54/191).
$$
In particular, to prove the sharp five-dimensional distance above 343 points it suffices to check orders **344 through 435** at $54/191$, then analyze equality. This argument needs no external bound for $\alpha(C_7^{\boxtimes4})$ or $\alpha(C_7^{\boxtimes5})$.

Write a possible source group in invariant factors $A=\prod_i\mathbb Z/m_i$, with $1<m_1\mid\cdots\mid m_r$, and $L=\operatorname{lcm}_i m_i$. For each coordinate the possible characters to $\mathbb T$ are exactly
$$
\chi_a(x)=\frac{1}{L}\sum_i (L/m_i)a_i x_i\pmod1,\qquad a\in\prod_i\mathbb Z/m_i.
$$
For $\delta=p/q$, let $F_a$ contain the nonzero $x$ for which $q\min(v,L-v)\ge pL$, where $v$ is the numerator above, reduced to $[0,L)$. A $d$-coordinate packing exists **if and only if** $d$ such sets cover $A\setminus\{0\}$. Coverage already guarantees injectivity: a nonzero kernel element would be covered nowhere. Negating either a character or the tested element does not change the predicate.

The enumeration lists the partitions of each prime exponent in $|A|$; ordering each prime's parts increasingly and padding on the left gives every invariant-factor type. If $r>d$, any prime dividing $m_1$ gives a rank-$r$ elementary subgroup that cannot embed into the $p$-torsion of $\mathbb T^d$. A coordinate character of order $e$ has $e$ equally spaced levels, each occupied $|A|/e$ times. The first $\lceil e\delta\rceil$ consecutive levels lie in an arc of span strictly less than $\delta$, hence
$$
\lceil e\delta\rceil\, |A|/e\le H_{d-1}.
$$
We discard characters violating this necessary inequality. For exclusions a zero character can be replaced by any nonzero one without damaging the other coordinates' coverage. The equality searches below retain zero explicitly where necessary.

## Exhaustive cover test

Index the unordered pairs of allowable characters, with repetition. For each nonzero $x$ up to sign, store a bitset whose pair entries are one exactly when at least one of the two characters covers $x$. After choosing $d-2$ prefix characters, intersect the bitsets of the still-uncovered elements. A remaining bit is equivalent to a valid completion; an empty intersection excludes that prefix. This is a deterministic integer calculation.

For efficiency reduce the first character by automorphisms of the dual group. The code multiplies a coordinate by units and adds $(m_i/\gcd(m_i,m_j))a_j$ to $a_i$. The addition is well defined modulo $m_i$ and has the evident subtraction inverse. Via duality a common such change reparametrizes the source. Negating an individual character is harmless as well. Partition into the orbits **actually reached**; generation of the full automorphism group is not required. In any cover choose a first character belonging to its earliest appearing orbit and move it to that orbit's representative. Its other characters stay in their respective orbits. Enumerating the next $d-3$ as an unordered prefix from that orbit or later is therefore sufficient; allowing all pairs in the last two positions only duplicates some tests.

There are **194** group types at orders 344 through 435, including the sole group of order 382. The other 193 admit no five-character cover at $54/191$. At order 343 the two types $\mathbb Z_{343}$ and $\mathbb Z_7\times\mathbb Z_{49}$ do not reach $2/7$. The same procedure excludes $32$ through $35$ in dimension three and $106$ through $122$ in dimension four at $2/7$. Together these give 236 negative group-type tests in the packaged replay.

## Equality and the 382-point scaffold

At order 382 the group is cyclic. Consider all signed frequencies $0\le a\le191$. The domain units act transitively on residues of a given gcd with 382: one can write $a=g u$ for some unit $u\bmod382$ when $\gcd(a,382)=g$. Some nonzero frequency may thus be fixed as $1,2$, or $191$. Enumerate two further frequencies and complete with the same two-coordinate bitset test at numerator threshold 108, **retaining every completion**. After signs and permutations the only list with a frequency normalized in this way is $(1,7,39,49,109)$. Since $7^3\equiv-39$ and $7^4\equiv109\pmod{382}$, this is the stated group. Its minimum numerator is exactly 108 (e.g. $t=56$ gives maximum 108). This proves both the upper bound and uniqueness, not just absence at a rounded cutoff. Since $2/7-54/191=4/1337>0$, the order-343 upper bound follows as well.

The maximizing orders in dimensions 1 through 4 are squarefree. Enumerating their full frequency multisets modulo a common unit and coordinate signs/permutations gives respectively $1,1,1,2$ classes as in the table. Before common-unit identification there are $1,1,15,48$ sorted sign-normalized solutions. In dimension four the two lists also have different multisets of gcds with 105.

For the remaining order-343 type, a faithful map from $\mathbb F_7^3$ has three independent coordinate forms. Permute them first and reparametrize to the identity basis. Only the nonzero vectors of $\{0,\pm1\}^3$, i.e. 13 up to sign, remain to be separated by the last two rows. Enumerate all unordered pairs of those rows up to sign, including zero. Exactly 240 pairs cover the 13 tests. From the displayed representative, choose every ordered independent triple of its five rows, normalize it to the identity, and allow basis-coordinate signs and signs/order of the remaining two rows. This produces **all 240** pairs, proving the single equality class.

## Scope and reproducibility

The unrestricted seven-cycle problem remains open. A configuration with $\delta\ge2/7$ rounds coordinatewise via $u\mapsto\lfloor7u\rfloor$ to an independent code in $C_7^{\boxtimes d}$, but the rounded image need not be a subgroup on the seven-grid. Conversely, a favorable rounding, alteration or extension is not obliged to begin with a subgroup having this minimum distance. In particular the Polak–Schrijver 367-point code does not contradict either theorem. The separate [four-dimensional classification of translation-invariant discrete codes](https://github.com/mxym/math/blob/3559cbce2fb06e937ee8e9b3c0049b49552a25b1/research/euclidean-tensor-geometry/ShannonC7FourthTranslationSpectrum.md) concerns unions of grid translation orbits, not the continuous subgroups classified here. The earlier [finite power-frequency search](https://github.com/gokhanmergen/information-theory-problems/blob/main/attempts/shannon-capacity-c7/code/search_cyclic_direct.cpp) tests tuples $(1,q,q^2,q^3,q^4)$ in cyclic groups; it does not cover arbitrary character vectors or noncyclic source groups. We make no first-publication claim for the individual witness codes.

Run `python3 verify_shannon_c7_torus_subgroups.py --jobs 4`. Only Python's standard library and integer arithmetic are used. The full replay checks 3,484,478 orbit-prefix tests across 236 negative types, then runs the independent frequency enumerations above. `--range A B` restricts the group-exclusion pass to the stated orders and explicitly labels the result partial.
