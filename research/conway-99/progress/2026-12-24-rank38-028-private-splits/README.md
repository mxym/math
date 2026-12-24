# Hard physical splitting limits on one real 028 axis, including a nonnative box spectrum

Zhang, Yongxian. Suppose $G_{016}=G_{026}=0$ in the mixed 018 box problem. No absence of B is required below. Each split is an unordered decomposition of a fixed choice of sign of $h$, a real norm-28 neutral field, as $h=x_i+y_i$ with true norm-18 summands. Let $n$ be the number of its different splits. No division by two is applied to $n$.

* If $h$ has $j=0,1,2$ coordinates of magnitude two, then $n\le15,9,11$, respectively. A splittable $h$ can have no other $j$.
* At rank 38, every nonnative $h$ has $n\le8$ and at most 20 actual mixed boxes. For $n=1,\ldots,8$ the universal lower and upper bounds on the number of these boxes are respectively $(0,0,0,2,4,8,15,20)$ and $(0,1,3,6,10,12,15,20)$. These endpoints are exact for the abstract quotient-space code, not claimed sharp for a hypothetical graph.

## Private stations

Write $g_i=(x_i-y_i)/2$. We have $g_i^2=11$ and $h\cdot g_i=0$. For different splits $g_i\cdot g_j\in\{0,1,-1\}$, using the [two complementary alternatives](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73): $7+7$ or $6+8$. In particular $g_i\pm g_j$ are actual integral neutral fields (the half-sums cancel) on one of the unit-only shells 020,022,024. For 022 the usual argument at an entry $-2$ shifts to charge one of norm at most 17; hence it too is unit-only. It follows that no two $g_i$ can be simultaneously nonzero at an $h=0$ station: both values there would be signed units, producing a forbidden double in one of their two sums. Write $P_i$ for the resulting pairwise disjoint private sets.

At each of the $28-4j$ singleton coordinates of $h$ all $g_i$ have magnitude $1/2$; at doubles all are zero. Thus $|P_i|=4+j$, and they use only the $71+3j$ zero stations. Each shore of $h$ has unsigned mass $M=14-j$. Two doubles of the same sign would each require at least eight opposite mass among their neighbors. Their common opposite neighbors then carry at least $16-M=j+2$ mass but there are at most two, each carrying at most two. This forbids $j\ge3$ (pigeonhole), and if $j=2$ two doubles on the same shore would have only singles opposite and common mass at most two. Thus $j=0$, or one oriented positive double, or one double per sign.

The internal same-sign edges of $h$ can only join singleton vertices: at a double both 018 summands have the same sign, and each 018 shore is independent. Let $j_+,j_-$ count the positive, negative doubles; let $e,g$ be the positive and negative internal edge counts. For each nonzero station let $d_v$ be its internal same-sign degree, zero at doubles. With $p=h^+$ and $n=h^-$ (magnitudes), $(A+4I)(p-n)=0$ yields
\[
 g=e+4(j_+-j_-).
\]
Indeed compare $\langle p,An\rangle=4\|p\|^2+2e=4\|n\|^2+2g$, where $\|p\|^2=M+2j_+$, $\|n\|^2=M+2j_-$.

At every zero station let $k_v=(Ap)_v=(An)_v$. At a private station, a double of $h$ cannot be adjacent (one of the two 018 summands would see its own sign). The private neighbors of the same split must be on the opposite private shore. Its own 018 opposite-neighbor count is four. Each adjacent positive or negative singleton must belong to whichever split summand sees it as an allowed sign, so that precisely $k_v$ of either sign are supplied by the singleton stations. Consequently the internal private bipartite degree is exactly $4-k_v$. We enumerate all bipartite simple graphs on $4+j$ sites with at most two common neighbors per pair; allowing additional outside compatibility would only tighten the price.

One can compute the exact zero-station moments from the graph itself. Write $V=\sum_{h_v\ne0}\binom{d_v}{2}$. Then
\[
 \sum_{h_v=0}k_v=10M-2(e+g),\qquad
 \sum_{h_v=0}\binom{k_v}{2}=M(M-7)+12j_+-16j_- -e-8g-V.
\]
The first is the total $14M$ incidences of $p$ minus $2e+4M+2g$. For the second apply $A^2=12I-A+2J$ to $\|Ap\|^2$. Nonzero-site values are $d_v$ on positives and $4n_v+d_v$ on negatives, with $\sum n_vd_v=2g$ since doubles have $d_v=0$. Subtract those squares and then subtract the first moment to obtain twice the second binomial moment. The same identity at a zero station gives $\sum_{w\sim v,h_w=0}k_w = 2M-5k_v-\sum_{w\sim v,h_w\ne0}d_w$, so $k_v\le\lfloor2M/5\rfloor$. Also $0\le V\le\binom e2+\binom g2$ since a single pair of internal edges can meet at most once.

Take the sumsets of first and second moments of $n$ private graphs on disjoint sites, and allow arbitrary heights from zero to $\lfloor2M/5\rfloor$ on all remaining $71+3j-(4+j)n$ stations. The accompanying integer certificate compares the two exact total targets above, including all relaxed choices of $V$. At $j=0$, $n=16,17$ are impossible; at $j=1$, all $10\le n\le14$ are impossible; at $j=2$, $n=12$ is impossible. Greater $n$ already exceeds the private-site count. In every range checked it suffices to enumerate $0\le e<20$: even the first moment and the minimum first moment of one private graph imply this (the minima are 8,10,10 respectively). The resulting caps do not assert that lower cases are feasible.

## Rank-38 nonnative angular inventory

If $h$ is nonnative, its class is a nonzero isotropic point. Its orthogonal quotient by that point is a nonsplit four-space over $\mathbf F_7$. The $g_i$ define unoriented points of norm $11=4\bmod7$ there. Two distinct splits cannot project to the same projective point: with equal norm their product would be $\pm4$, impossible for $0,\pm1$. Fix one representative from every opposite pair of vectors of norm four in the model $\operatorname{diag}(1,1,1,3)$. There are 175. A pair can occur together only if the product is 0 or $\pm1$; the latter edges correspond exactly to actual $6+8$ boxes. By Witt isometry, the first chosen point can be fixed. It has 84 allowed neighbors; 56 have nonzero product. Exhaust **all** cliques through that point, recursively increasing the remaining vertex indices. The numbers at sizes 1 through 8 are $1,84,1722,10948,21483,13944,3920,336$; none has size nine. The min/max nonzero edges give the stated spectrum.

On the face $B=0$ the [previous mixed price](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73) forces $T_1\ge157806$ when $T_0=0$. Then at least $7891$ different splittable nonnative unoriented 028 axes are required, regardless of how many *unsplittable* 028s also populate the theta shell. In general one may charge at most $20$ per splittable nonnative axis and at most $\binom{n_{\max}(j)}2$ per splittable native axis. A ceiling on the whole raw 028 count substituted indiscriminately in these rows is not enough to exclude the face.