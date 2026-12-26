# Separability of APPT states in the five-dimensional Weyl–Bell basis

**Yongxian Zhang** · AI-assisted research draft · [Exact certificate](weyl-five-check.py). No claim of independent review or priority.

This note follows the question about higher-dimensional Bell bases in [Patra and Hiesmayr, p. 13](https://arxiv.org/pdf/2610.12000#page=13). The [four-dimensional proof](weyl-four.md) handles at most one failed line-cone inequality at a time. Here several can fail together. We isolate one exceptional direction of the affine plane and correct all failures simultaneously.

## 1. Statement and construction

Let $F=\mathbb F_5$, $\omega=e^{2\pi\mathrm i/5}$, and define
$$
 \beta_{ij}=\frac1{\sqrt5}\sum_{k\in F}\omega^{jk}|k,k+i\rangle,\qquad
 Y(y)=\sum_{i,j\in F}y_{ij}\beta_{ij}\beta_{ij}^*,\qquad y_{ij}\ge0.
$$
For a nonnegative list $s$ of length five let $D(s)$ be the increasing list of $s_i^2$ and $\pm s_i s_j$ for $i<j$. It is the spectrum of a pure outer product after partial transpose, with trace $\sum s_i^2$.

**Theorem.** Every APPT state $Y(y)$ is separable. More generally it suffices that
$$
                         D(s)\cdot y^\downarrow\ge0 \tag{1}
$$
for these nine lists, where $y^\downarrow$ denotes the entries in decreasing order.
$$
 \begin{array}{ccc}
 (2,3,5,5,8)&(1,2,3,4,7)&(0,1,1,2,2)\\
 (1,1,1,1,4)&(0,1,1,1,3)&(1,2,2,2,3)\\
 (0,1,2,3,4)&(0,1,3,3,4)&(0,0,1,1,5).
 \end{array}
$$
The construction uses the 30 affine lines and at most two additional dephased product states. All coefficient permutations in this basis satisfy the same conclusion. Unrestricted unitary changes of eigenbasis are outside this conclusion.

APPT implies (1) by testing the partial transpose on a vector with Schmidt coefficients $s$ after reverse spectral alignment, as in [Hildebrand's criterion](https://arxiv.org/abs/quant-ph/0502170).

### Three facts about the basis

Write $X|k\rangle=|k+1\rangle$, $Z|k\rangle=\omega^k|k\rangle$.

1. Averaging over powers of $X\otimes X$ and $\bar Z\otimes Z$ dephases in the Bell basis, since it is a joint eigenbasis with distinct joint eigenvalue pairs. Thus a separable operator is obtained from each coefficient vector
   $$
       p_{ij}(a,b)=\left|\sum_k a_k b_{k+i}\omega^{-jk}\right|^2 . \tag{2}
   $$
   Indeed this gives five times the dephasing of the product outer product.
2. The indicator of every affine line in $F^2$ gives a separable operator. For a line through zero, the five Weyl matrices $X^i Z^j$ on that line commute and are trace-orthogonal, so span the diagonal algebra in a common eigenbasis. Its five rank-one basis projections become orthonormal product vectors under $M\mapsto\sum_k|k\rangle\otimes M|k\rangle$, spanning the required Bell subspace. A translation on labels acts by a Weyl matrix on the second factor.
3. More generally affine label permutations with determinant $1$ or $-1$ preserve separability. The Fourier transform and the quadratic phase $\mathrm{diag}(\omega^{k(k-1)/2})$ induce a quarter turn and a unit shear on Weyl labels under conjugation. These generate $\mathrm{SL}(2,F)$ by elementary row operations. Indeed both upper and lower shears with arbitrary entries are available, and a diagonal matrix with entries $t,t^{-1}$ is the product of the three shears with upper, lower, upper entries $t,-1/t,t$, followed by a quarter turn. Conjugation by $U$ on matrices acts as $\bar U\otimes U$ on the two factors. Entrywise conjugation in the product basis implements the reflection $(i,j)\mapsto(i,-j)$ on projectors and preserves separability, giving determinant $-1$ as well.

## 2. A formula for decomposing an array into lines

Use the ordered list of six normals
$$
        (1,0),\ (0,1),\ (1,1),\ (1,2),\ (1,3),\ (1,4).
$$
For each normal $d$, the five lines of its direction are $d\cdot(i,j)=t$, $t\in F$. Denote the indicator array by $L_{d,t}$ and its score on an array $z$ by $S_{d,t}(z)=L_{d,t}\cdot z$. Put $T(z)=\sum_{i,j}z_{ij}$ and $m_d(z)=\min_t S_{d,t}(z)$. A selection $b$ chooses one offset for every direction. Define
$$
   v_b=\sum_d L_{d,b_d}-\mathbf1,\qquad v_b\cdot z=\sum_d S_{d,b_d}(z)-T(z).
$$

**Lemma 1.** A real array $z$ is a nonnegative linear combination of line indicators if and only if
$$
               \min_b v_b\cdot z=\sum_d m_d(z)-T(z)\ge0. \tag{3}
$$

**Proof.** Each line intersects every line of each of the five other directions once, proving necessity. Conversely set $C=T(z)/5$. The nonnegative numbers $C-m_d(z)$ have sum at most $C$ by (3). Enlarge them to numbers $C_d$ of sum $C$. Use coefficients
$$
                   c_{d,t}=\big(S_{d,t}(z)-C+C_d\big)/5.
$$
These are nonnegative and sum to $C_d$ for fixed $d$. By the intersection counts, $\sum c_{d,t} L_{d,t}$ has all the same line scores as $z$. The scores determine the array, since summing the six scores through a point counts that point six times and every other point once. This proves the formula, even without an a priori sign condition on $z$. $\square$

## 3. Only one direction can have a small gap

**Lemma 2.** Under (1), we have $(v_b+v_c)\cdot y\ge0$ in both situations below.

* The selections differ in exactly two directions.
* They agree on five lines through one point and differ on the remaining line.

Section 5 gives the finite proof from the nine tests.

Choose $b$ minimizing each line score of $y$. If (3) holds, Lemma 1 finishes the proof. Otherwise put
$$
         G=-v_b\cdot y>0,\qquad
         \delta_{d,t}=S_{d,t}(y)-S_{d,b_d}(y)\ge0 .
$$
For $t\ne b_d$, $r\ne b_e$, $d\ne e$, changing these two lines in $b$ gives a selection $c$ to which Lemma 2 applies. Consequently
$$
                \delta_{d,t}+\delta_{e,r}\ge2G . \tag{4}
$$
Thus there is at most one direction admitting a change with gap less than $G$. Designate that direction, if it exists, by $d_*$.

We can always take $d_*$ so that the five other selected lines are **not concurrent**. Indeed, if they were concurrent, the second part of Lemma 2 would force every change in direction $d_*$ to have gap at least $2G$. This rules out concurrency when there is a gap below $G$. If no gap is below $G$, choose any direction whose removal leaves a nonconcurrent selection. Such a direction exists because all six lines cannot be concurrent. In that case $v_b$ would be five times a point indicator, contradicting $v_b\cdot y<0$. Also two different choices of a concurrent five would share four lines, forcing all six through the same point.

## 4. A correction independent of the chosen line in one direction

**Lemma 3.** For five nonconcurrent selected lines outside $d_*$ there is a sum $p$ of at most two arrays of the form (2), up to separability-preserving label permutations, with
$$
 \begin{aligned}
  &S_{d_*,t}(p)\text{ independent of }t,\qquad H=-v_b\cdot p>0,\\
  &S_{d,t}(p)-S_{d,b_d}(p)\le H \quad(d\ne d_*,\ t\in F).
 \end{aligned} \tag{5}
$$
The value of $H$ is independent of $b_{d_*}$.

First use a determinant-one label change making $d_*$ vertical, with normal $(1,0)$. This is possible by completing a nonzero row over the field to a determinant-one matrix. The other five offsets, in the order in Section 2, are reduced by affine permutations
$$
            (i,j)\longmapsto (a i+r,\ c i+d j+s),\qquad ad=\pm1 .
$$
The following table supplies (2) for each nonconcurrent orbit. A word $u_0\cdots u_4v_0\cdots v_4$ prescribes $a_k=\omega^{u_k}$ and $b_k=\omega^{v_k}$ as local vector entries in (2). If two words are present, add the two resulting arrays. All input entries have modulus one, so the sum over $j$ for each fixed $i$ is 25 per word by Fourier orthogonality.

| Five offsets | Orbit size | Product words | $2H$ |
|--|--:|--|--:|
| 00001 | 500 | 0002304100, 0011301130 | $25+25\sqrt5$ |
| 00011 | 500 | 0003201342 | $30\sqrt5$ |
| 00012 | 500 | 0023103004, 0011400123 | $-25+55\sqrt5$ |
| 00013 | 500 | 0002301121 | $30\sqrt5$ |
| 00101 | 500 | 0001400221 | $-25+45\sqrt5$ |
| 00102 | 500 | 0012203002 | $40\sqrt5$ |
| 00134 | 100 | 0032002102 | $50\sqrt5$ |

Section 5 verifies all the entries, the orbit coverage and the inequalities (5). The 25 concurrent choices constitute the orbit of 00000 and are excluded here.

**Completion of the theorem.** Put $z=y-(G/H)p$. Then $v_b\cdot z=0$. The score gaps in direction $d_*$ are unchanged. In any other direction a change to a different line has gap at least $G-(G/H)H=0$ by (4), the choice of $d_*$ and (5). Thus $b$ still minimizes all scores for $z$. It follows that (3) holds with equality. Lemma 1 gives a nonnegative line decomposition of $z$. Adding back $(G/H)Y(p)$ gives a separable decomposition of the original operator. $\square$

## 5. Exact verification of the two finite lemmas

The [standalone certificate](weyl-five-check.py) requires only Python 3.10 or newer and the standard library.

~~~sh
python3 -I -B weyl-five-check.py
~~~

**Lemma 2.** For the changes in two directions, translate the intersection of the first two selected lines to the origin. The first two offsets now vanish. For each of the $5^4$ choices of the other offsets, choose two directions out of six and add each of the four nonzero residues to the offset in each of those directions. This gives 150,000 comparisons before sorting. For the second case translate the common point of the five lines to zero. Choose the remaining direction and its two distinct offsets, interchanging the selections if necessary to start at a nonzero offset.

The increasing arrays $w=(v_b+v_c)^\uparrow$ have sum 10. There are 47 distinct lists for the first case and two more for the second. For each list, the certificate finds a row of (1) such that
$$
       \left(\sum_i s_i^2\right)\sum_{i=1}^k w_i
           \ \ge\ 10\sum_{i=1}^k D(s)_i\qquad(1\le k\le25). \tag{6}
$$
The counts at the first successful test are $21,13,7,3,1,1,1,1,1$ in the order displayed in Section 1, read across each row. Summing (6) against $y^\downarrow_k-y^\downarrow_{k+1}$, with $y^\downarrow_{26}=0$, and using rearrangement gives $(v_b+v_c)\cdot y\ge w\cdot y^\downarrow\ge0$. This proves Lemma 2.

**Lemma 3.** For each row of the table, pull back each line $u i+v j=t$ by the 1,000 affine maps above. Its new equation has coefficients $au+cv,dv$ and right side $t-ur-vs$. Scale the first nonzero coefficient to one, then reorder the five offsets by the fixed order of normals. The eight orbits including the concurrent one are disjoint and exhaust all $5^5$ offset lists.

For the gain and gap checks use pairs of integers representing $A+B\sqrt5$. For a word in the table, set $e_k=u_k+v_{k+i}-jk$ modulo five. Then
$$
 2p_{ij}=10+\sum_{k<l}4\cos(2\pi(e_k-e_l)/5).
$$
The cosine terms including the factor four are $4,-1+\sqrt5,-1-\sqrt5$ for differences $0,\pm1,\pm2$, respectively. Compute the six sets of five scores and check (5) after multiplication by two. Opposite signs of $A,B$ require only a comparison of $A^2$ and $5B^2$. Thus no rounding choices enter the comparisons. This proves Lemma 3.
