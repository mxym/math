# All 480 recorded 35-point cores fail at every rank

Zhang, Yongxian · 20 December 2026

**Theorem.** None of the 480 labelled adjacency matrices encoded in **chatty_review/Endtest/kerne480.jsonl** of the [Conway99 Research public 1.0.1 archive](https://github.com/ibenarb/conway99-research/tree/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1) can occur as an induced subgraph of an SRG$(99,14,1,2)$. There is **no restriction on the Seidel rank**, on symmetries or on the vertices beyond the 35 specified ones.

This is a separate, stronger conclusion for a fixed finite input to [§8.6, Proposition 8.4 of the proposed rank-36 proof](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/rank36.pdf), coordinated by Ralph Beckmann. The public data and the original rank-36 test are due to that project. We go directly from 35 points to extensions required by remaining common-neighbour counts, using an exact real Gram test. We do not use the supplied 41-point stars, chosen common neighbours, rank tests or floating-point tests.

**Scope.** The 480 occurrences came from a search with a rank hypothesis. This proof does not show that they exhaust norm-16 supports at other ranks. It also does not verify completeness or pruning of the upstream search, the other branches of the proposed rank-36 proof, or nonexistence of the 99-graph.

## 1. The 35-point input forces the exterior types

Write $A$ for the full adjacency matrix. The conditions imply $A^2=12I-A+2J$. On the all-ones vector $A$ acts by 14 and on its orthogonal complement its eigenvalues are 3 and $-4$. In particular $A+4I$ and $M=3I-A+J/9$ are positive semidefinite.

Order the recorded sites as $P,Q,H,Z$ of sizes $8,8,8,11$. After the table index, each record gives eight masks for $Q$ against $P$, eight for $H$ against $P\cup Q$, eight for $H$ against $Z$ and eleven for the adjacency on $Z$. All other edges are absent. [verify.py](verify.py) checks that the two shores $P,Q$ form an induced four-regular bipartite graph, $H$ sees two of each sign and $Z$ neither sign.

Let $f=1_P-1_Q$, zero elsewhere. Then $f^\top(A+4I)f=0$, so $(A+4I)f=0$. At each exterior site the two shore counts therefore agree. All $2\binom82=56$ common-neighbour incidences on pairs of $P$ are already used by $8\binom42=48$ in $Q$ and eight in $H$. Thus an exterior point sees at most one vertex of each shore. There are $8(14-4)-16=64$ edges from $P$ to the 64 exterior points. Each exterior point consequently sees exactly one of each shore. Call the exterior set $Y$.

For $y\in Y$ write $h,z$ for its numbers of contacts in $H,Z$. The $y$ coordinate of $A^2 1_P$ gives $15=4+2h+d_Y(y)$. The degree equation gives $14=2+h+z+d_Y(y)$. Hence $z=h+1$ and $0\le h\le5$. Every outside point has at least three of its neighbours in the original 35. **The 35-site contact masks are all distinct**, since a repeated mask would give two points at least three common neighbours.

## 2. Searching by residual demands

For the adjacency $C$ on the current $k$ sites let

$$D=12I+2J-C-C^2.$$

Its diagonal gives missing degrees and its off-diagonal entries give missing common neighbours. A candidate mask $m$ is a subset of the current sites. It consumes one unit at each unordered pair of its elements including repeats. Every such entry of $D$ must be positive. A candidate must also satisfy

$$|m|\le14,\qquad |m\cap (N_C(i)\cup\{i\})|\le2\quad\text{for every }i.$$

The second test is just the common-neighbour bound for $i$ and the proposed vertex. At order 35 enumerate all masks from §1. Start with the two shore contacts, append $h$ elements of $H$ in increasing order, then $h+1$ of $Z$. Check demands and the closed-neighbourhood inequalities incrementally. The initial two contacts cannot violate the latter inequalities.

At any stage at least $99-k$ distinct masks must be available, and each pair including a repeated pair $ij$ needs at least $D_{ij}$ available masks containing it. If either count fails, return. Otherwise take a positive demand with the fewest available choices. Branch over **every** current mask $m$ containing it, appending its point $y$. For each other mask $q$, try both values $\epsilon$ of adjacency to $y$. The following checks update all of the preceding restrictions.

* A shared old site needs at least two remaining neighbours, and a shared pair needs demand at least two. Put $c=|m\cap q|$. We need $c+\epsilon\le2$. This excludes the chosen mask itself.
* For $\epsilon=1$, both old masks have size at most thirteen. At each site of $q$, the old closed-neighbourhood count of $m$ must be at most one, and conversely at each site of $m$ for $q$. These are just the tests for an extra common neighbour supplied by the proposed edge.
* Apply the Gram restrictions of §3. Retain each surviving mask extended by its chosen bit.

In a genuine completion the vertex required by the selected demand is among the branches. All other genuine columns persist at that branch. Distinctness remains true by restriction to the initial 35. Recomputing $D$ on the new induced subgraph is exact. No choice of geometric representative, symmetry reduction or assumed ordering of a solution is involved.

## 3. A fraction-free Gram test

Keep a positive definite principal block $T$ of $M$ on some of the current sites. Let $d=9\det T$ and $B=dT^{-1}$ with zero padding on sites omitted from $T$. Start with $d=9$ and the empty block. For a contact mask $m$ let $v_m=\mathbf1/9-1_m$ and compute

$$
u=Bv_m,\quad r=(d-\mathbf1^\top u)/9,\quad a=3d+r+1_m^\top u.
$$

Here $a=d(28/9-v_m^\top Bv_m/d)$ is the scaled squared length perpendicular to the block. A negative value is impossible. Process the initial 35 successively by the same rule. If $a>0$, enlarge the block by $y$ and replace the padded pair by

$$
d'=a,\qquad
B'=\begin{pmatrix}
(aB+uu^\top)/d & -u\\
-u^\top & d
\end{pmatrix}.
$$

These formulas follow from the block inverse. For $a=0$ retain the old block with zero padding on $y$. Ignoring extra zero directions is safe since every test is necessary on the selected principal block.

For an available $q$ with scaled length $b$ the scaled residual inner product with $m$ is

$$w=r+1_q^\top u-\epsilon d.$$

The two residuals require $ab-w^2\ge0$. When the block grows, update the scaled length of $q$ to $(ab-w^2)/d$ by the Schur complement. If $a=0$ the inequality requires $w=0$ and the old length is retained. This avoids refactoring the block for each possible pair.

The relevant determinants multiplied by nine are integral by multilinearity, since two columns from the constant term would be proportional. The code checks exact division, including the sums divided by nine. Bounds on $d,B$ and retained lengths are checked at $2^{50}$ in absolute value. With fewer than 56 coordinates and at most 14 contacts, $|u_i|<21\cdot2^{50}$, all sums for $r$ fit signed 64-bit arithmetic, and $|w|<2^{60}$. Products and differences use signed 128-bit intermediates. A failed bound, failed division, lack of a branching demand, or exhaustion of array space aborts the check. None certifies a rejection.

## 4. Results and reproduction

Use the original [Conway99_R36_Public_1.0.1.zip](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/Conway99_R36_Public_1.0.1.zip), SHA-256 `a4a3a84a7b26af8edf1759d3aba4d999719c1a76a18974df8db05efbd1f89710`. From this directory, with Python 3.10+ and GCC or Clang supporting C++17 and 128-bit integers, run

```sh
python3 verify.py /path/to/Conway99_R36_Public_1.0.1.zip --jobs 4
python3 verify.py /path/to/Conway99_R36_Public_1.0.1.zip --jobs 4 --reverse
```

The Python front end checks the archive digest, all 1,079 manifest entries and the endpoint input digest. It reconstructs 52,047 interval addresses from 338 prefixes and 86 table sizes. Every address occurs once in the archived results. Exactly 299 contain survivors. Their complete records with multiplicity match the 480 input records. This is an integrity and accounting check, without running any archived program.

The new [search](search.cpp) gives the following results. The second run reverses the labels within each stratum before searching. This changes both the order of additions to the initial positive block and tie-breaking among demands.

| Labelling | Initial masks, summed | Search nodes | Largest order visited | Extendible inputs |
|---|---:|---:|---:|---:|
| [Original](normal.txt) | 1,390,000 | 1,105,365 | 47 | 0 |
| [Reversed](reverse.txt) | 1,390,000 | 1,119,450 | 47 | 0 |

Each output row contains the zero-based input index, initial mask count, number of recursive visits and largest order visited. Records 2 and 38 already give a negative pivot on the initial 35 sites. The rest terminate by shortages of masks or common-neighbour capacity. The two runs use the same checker. The theorem for the fixed matrices only requires one of the two exhaustive runs.
