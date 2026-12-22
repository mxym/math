# Ordered negative magnitudes under a marginal normalization

**Yongxian Zhang** · AI-assisted research draft. This is an analytic comparison for a class of witnesses. The class contains every pure partial transpose when the smaller factor is used for the normalization.

Let $W$ be block positive of trace one on a finite complex bipartite space. Set $H=\mathrm{Tr}_B W$ and work on its support of dimension $r$. Indeed the [row norm inequality](en/disk.md#1-maximization-and-row-scaling) kills every block meeting a zero row of $H$. Put
$$
 Z=(H^{-1/2}\otimes I)W(H^{-1/2}\otimes I).
$$
The hypothesis of this note is
$$
 \boxed{\qquad \mathrm{Tr}_A Z\preceq I_B .\qquad} \tag{1}
$$
The first marginal of $Z$ is $I_r$. Thus $r\le\dim B$ under (1). Equivalently the map $\Phi(E_{ij})=Z_{ij}$ from matrix units to row blocks is positive, trace preserving and subunital. Positivity follows by testing on product vectors. One can also interchange the two factors.

Use $\mu_i(W)$ for the absolute values of the strictly negative eigenvalues in decreasing order, with zeros appended. For a probability list $h$ write $b_i(h)$ for the decreasing rearrangement of $\sqrt{h_a h_b}$ over $a<b$, with zeros appended.

## 1. Main result

**Theorem 1.** Suppose (1) holds and let $h$ be the decreasing list of positive eigenvalues of $H$.

* If $r\le8$, then $\sum_{i\le j}\mu_i(W)\le\sum_{i\le j}b_i(h)$ for **every** $j$.
* For any $r$, there is a **single** probability list $g$ of length at most $\min(r,8)$ such that
$$
 \sum_{i\le j}\mu_i(W)\le\sum_{i\le j}b_i(g)\qquad(1\le j\le7).
$$

In particular, for any decreasing nonnegative coefficients $a_i$ with at most seven nonzero entries, the maximum of $\sum_i a_i\mu_i(W)$ over this class equals the maximum over pure partial transposes, using the smaller factor for $H$. For smaller local dimension at most eight this is true for all decreasing nonnegative coefficients. Indeed use summation by parts and take a pure state with squared Schmidt list $g$ or $h$. Pure partial transposes themselves satisfy (1) since $Z$ is then a swap on the matched supports, up to local unitaries.

**Corollary 2.** Let $2\le m\le n$, $N=mn$, and let $I+X$ be APPT with $X\succeq0$ of rank $k\le N-m(m+1)/2$. If $m\le8$ or $k\le7$, then no witness obeying (1) on either side can detect any orientation of this spectrum. Indeed $r$ cannot exceed either local dimension by (1). Use the coefficients of $X$ in the bound above. The comparing pure partial transpose has at most $m(m+1)/2$ strictly positive eigenvalues, so the entire list of coefficients can be put on negative or zero slots. APPT bounds their pairing with the negative magnitudes by one. Rearrangement therefore gives a nonnegative pairing with $W$.

In particular for $m\ge4$ and four independent upper deviations a detecting witness would have to violate (1) on both sides. This is a restriction on possible witnesses. General block positivity does not imply (1). For example a normalized product $H\otimes|v\rangle\langle v|$ with $\mathrm{rank}\,H>1$ has $\mathrm{Tr}_A Z=r|v\rangle\langle v|$ on the indicated side.

## 2. A separable matrix at a threshold

For $t>0$ put $x_i=\sqrt{h_i/t}$ and define a real symmetric matrix $C$ by
$$
 C_{ii}=x_i^2,\qquad C_{ij}=\min(1,x_ix_j)\quad(i\ne j).
$$
Divide the indices into $L=\{i:x_i>1\}$ and its complement $S$. For $i\in L,\ j\in S$ put
$$
 d_{ij}=\frac{\min(1,x_ix_j)-x_j}{x_i},\qquad
 D_i=\sum_{j\in S}d_{ij}^2.
$$
If $\sum_{i\in L}D_i\le1$, then
$$
 I_r\otimes I_r+\sum_{i,j} C_{ij}|ii\rangle\langle jj|
 \quad\text{is separable}. \tag{2}
$$

We construct vectors with nonnegative coordinates and Gram matrix $I_r+C$. Use one common unit vector $e_0$. For each $i\in L$ with $D_i>0$ take fresh orthogonal unit vectors $e_{ij}$ for $j\in S$ and put
$$
 f_i=\sum_{j\in S}d_{ij}e_{ij}/\sqrt{D_i}.
$$
If $D_i=0$ use a fresh unit vector for $f_i$ instead. Take additional unit vectors $q_j$ for $j\in S$, all the fresh coordinates being orthogonal to one another and to $e_0$. Set
$$
 v_i=e_0+x_i f_i\quad (i\in L),\qquad
 v_j=x_j e_0+\sum_{i:D_i>0}\sqrt{D_i}\,e_{ij}
                 +\sqrt{1-\sum_iD_i}\,q_j\quad(j\in S).
$$
The inner products across the two groups are $x_j+x_i d_{ij}=\min(1,x_ix_j)$. The remaining inner products give exactly the required entries.

For each coordinate of these vectors let $w_i$ be the coordinate of $v_i$. Average the product projector of
$$
 \left(\sum_i\sqrt{w_i}\,\zeta_i|i\rangle\right)
 \otimes\left(\sum_j\sqrt{w_j}\,\bar\zeta_j|j\rangle\right)
$$
over independent uniform third roots of unity. Summing over coordinates produces $I_r+C$ on the span of $|ii\rangle$, and weight $C_{ij}\le1$ on each product direction $|ij\rangle$ with $i\ne j$. Add the missing product weights. This proves (2).

## 3. From the threshold to the spectrum

The budget in (2) is particularly simple since
$$
 0\le d_{ij}\le\frac{x_i-1}{x_i^2}\min(1,x_ix_j)
             \le\tfrac14\min(1,x_ix_j). \tag{3}
$$
For $x_ix_j\le1$ the first upper bound is an equality. For the opposite inequality use $x_j\ge1/x_i$.

Apply $\mathrm{id}\otimes\Phi$ to (2) in the eigenbasis of $H$, and add $I_r\otimes(I_B-\Phi(I_r))\succeq0$. This gives
$$
 I_r\otimes I_B+[C_{ij}Z_{ij}]_{ij}\succeq0 .
$$
For a projection $E$ of rank at most $j$, $|2\mathrm{Re}\,\mathrm{Tr}(Z_{il}E_{li})|\le1$ when $i\ne l$. Indeed $\|Z_{il}\|_1\le1$ by the row norm inequality and $\|E_{li}\|_\infty\le1/2$ by subtracting $I/2$ from $E$. The diagonal blocks of $W$ and $t[C_{il}Z_{il}]$ agree. Pair with the projection onto the first at most $j$ strictly negative directions to obtain
$$
 \boxed{\quad \sum_{i\le j}\mu_i(W)\le jt+
               \sum_{a<b}(\sqrt{h_a h_b}-t)_+ .\quad} \tag{4}
$$

For $r\le8$ we always have $\sum D_i\le |L||S|/16\le1$. Taking $t=b_j(h)$ gives the first part of Theorem 1. When $b_j(h)=0$ take the limit from positive $t$.

## 4. Arbitrary dimension

It remains to handle $r>8$. Choose $c>0$ with
$$
 \sum_{i=1}^{8}\max(h_i,c)=1,\qquad g_i=\max(h_i,c)\quad (1\le i\le8).
$$
Such $c$ exists by continuity and satisfies $c>h_8$. Let $p$ count the entries strictly above $c$ and set $A=h_1$. Take $1\le j\le7$ and $t=b_j(g)$. The seven pairs joining the first vertex to the others give $t\ge\sqrt{g_1 c}\ge\sqrt{A c}$. Every pair touching an index beyond $p$ in the original list has product of square roots at most $t$. The same holds in $g$, and the lists agree through $p$. Thus the excess sum on the right of (4) is identical for $h$ and $g$.

If $t\ge A$ there is no large group. Otherwise $A>c$ and the $l=|L|$ large indices are among the first $p$. By (3),
$$
 16\sum_{i\in L}D_i\le
 l\sum_{b\in S}\min(1,A h_b/t^2)
 \le l\left(p-l+\frac{A(8-p)c}{t^2}\right)
 \le l(8-l)\le16 .
$$
Here $\sum_{b>p}h_b=(8-p)c$. This proves (4) at all seven thresholds with the same $g$ and completes the proof. $\square$
