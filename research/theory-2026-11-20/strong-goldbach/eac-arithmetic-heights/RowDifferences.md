# Propagating divisibility between pairs of mixed rows

The [coupled tensors](CoupledRows.md) record exact shared factors. Additional information comes from the fact that the same labels are both inputs and factors. This elementary test exploits the equality $x_i-x_j=U_j-U_i$. It does not use the $abc$ preprint.

Let the labels $x_1,\ldots,x_k$ be distinct pairwise coprime odd integers greater than 1, and let $U_i=N-x_i=\prod_j x_j^{A_{ij}}$ for even $N$. Assume every row has at least two factors counting repetitions, and every column is used. Thus $\max x_i<N/3$ and $\min U_i>2N/3$. No primality is assumed in Sections 1–3.

## 1. Updating a family of certified divisors

For an unordered pair $e=\{i,j\}$ let $g_e$ be the componentwise minimum of rows $i,j$ of $A$. Cancel those factors to get disjoint multisets $B_e,C_e$ with multiplicity vectors $A_i-g_e,A_j-g_e$. Write $x^v=\prod_a x_a^{v_a}$. Then
$$
 x_i-x_j=x^{g_e}\left(\prod_{b\in C_e}x_b-\prod_{a\in B_e}x_a\right).
$$
Identical rows are impossible. Start $v_e=g_e$, so $x^{v_e}\mid x_i-x_j$. If the two residual multisets have equal positive size, use the update
$$
 v'_{e,t}=\max\left(v_{e,t},\quad
        g_{e,t}+\max_{\pi:B_e\to C_e}\min_{a\in B_e}v_{\{a,\pi(a)\},t}
             \right).                                               \tag{1}
$$
Here $\pi$ is a bijection of occurrences, and different columns $t$ may use different bijections. Keep $v_e$ unchanged for unmatched sizes. Another valid update for every third vertex $l$ replaces $v_{e,t}$ by at least
$$
                \min(v_{\{i,l\},t},v_{\{l,j\},t}).                   \tag{2}
$$

**Proposition 9.** After any finite sequence of these updates, each $x^{v_e}$ still divides $x_i-x_j$. The following are sufficient conditions for excluding a signature at every height.

* A positive entry occurs in position $i$ or $j$ of $v_e$.
* For some pair $e$, $v_e$ componentwise dominates a convex combination of the rows of $A$.
* More generally, $a v_e$ dominates such a combination for some $a\ge1$ **and** $\max x_i\le 2(2N/3)^{1/a}$ is known. This last test uses that extra size assumption.

**Proof.** For each fixed $t$ and bijection, all paired factors agree modulo $x_t^h$ for $h$ equal to the inner minimum. Their products agree modulo that same power. Reinserting the cancelled factors adds $g_{e,t}$. Pairwise coprimality permits multiplication of the separate guaranteed powers, even for composite bases. Equation (2) follows by subtraction. This proves the invariant. The first obstruction uses $\gcd(x_i,x_j)=1$. If $a v_e\ge\sum_l c_l A_l$ for $a\ge1$, $c_l\ge0$, $\sum c_l=1$, then
$$
              (x^{v_e})^a\ge\prod_l U_l^{c_l}>2N/3.
$$
But $2x^{v_e}\le|x_i-x_j|<\max x_i$ by oddness and distinctness. The stated contradictions follow. $\square$

In (1) the inner optimization needs no enumeration of bijections. At a proposed threshold $h$ connect occurrences when the earlier value is at least $h$. Feasibility means a perfect bipartite matching exists. After closing (2), the threshold classes are equivalence classes, so comparing counts in each class suffices.

## 2. A cycle criterion

There is also a way of rejecting some signatures without knowing the label sizes. Choose a nonempty set of pairs and one matching for each, with every matched pair again in the chosen set. Draw arrows to those matched pairs. Fix a label $t$. If every directed cycle passes through a pair with $g_{e,t}>0$, the signature is impossible. In fact every walk of length equal to the number of chosen pairs encounters a positive cost among its sources. Iterating (1) forces unbounded powers of $x_t$ into a fixed nonzero difference.

## 3. A finite pattern that excludes an infinite family of signatures

Consider any component containing the following rows, where different letters denote distinct labels.
$$
 \begin{array}{ll}
 N-i=q\,a b,&N-j=q\,c d,\\
 N-a=r\,u,&N-b=r\,v,\\
 N-c=r\,w,&N-d=r\,z,\\
 N-t=q r.&
 \end{array}                                                        \tag{3}
$$
Then $a\equiv c$ and $b\equiv d$ modulo $r$, giving $qr\mid i-j$. This contradicts $qr=N-t>2N/3$. The initial common divisor of the first two rows was just $q$. No individual pair of distinct rows in (3) has a common monomial containing any full row. This proof allows any number of further rows, and either residual product can have more factors provided they can be matched with the required congruences. The contradiction excludes the integer models too. It does not single out primes.

## 4. A prime-specific extra test

For a fixed pivot $t$, suppose $x_t$ is prime. For each row put $a_i=A_{it}$ and $b_i=U_i/x_t^{a_i}$. Every $b_i$ is a unit modulo $x_t$. Consequently for all pairs and every $h\ge1$,
$$
 b_i^{(x_t-1)x_t^{h-1}}\equiv b_j^{(x_t-1)x_t^{h-1}}
                      \equiv 1\pmod{x_t^h}.                         \tag{4}
$$
This is the classical unit-group exponent bound. A failure certifies a composite pivot, and hence $S\ge1$ by [Theorem 6](PrimeTensor.md). No general failure follows. In contrast to the size-independent tests above this requires actual integer input. In particular replacing (4) by the same statement for every coprime integer pivot would be invalid.

## 5. Verification and limits

Run `python3 -B -O check_coupled.py` in this directory. It checks the identities of both coupled tensor constructions, tests (1) and (2) on the six published components and the 16-label model, and checks the local obstruction (3). A signature that survives the test need not be realizable. The tests do not exclude every all-mixed component at large $N$.

With a cap of ten iterations the certified divisor increases for 42 of 753 unordered vertex pairs across those six centers, and for 2 of 120 pairs in the integer model. For example, at $N=1928$ one has $U_5=3\cdot641$ and $U_{71}=3\cdot619$. The two rows at 641 and 619 share 11, so (1) gives $33\mid71-5$, compared with the initial common divisor 3.
