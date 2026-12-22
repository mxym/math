# From a fixed list of upper deviations to an absolute separability test

**Yongxian Zhang** · AI-assisted research draft · [Rank guide](en/rank-guide.md) · [Rational checks](weighted-spectra-check.py)

The radii in the [rank guide](en/rank-guide.md) concern all perturbations in a norm ball at once. Here we keep the shape of an individual spectrum. Section 5 gives a boundary example with four distinct deviations outside every rank-four Schatten guarantee ball. This result uses the analytic reductions and finite certificates cited below. It leaves the general APPT versus AS question open.

Use complex local dimensions $2\le m\le n$ and $K_r=r(r-1)/2$. We write $\Gamma$ for partial transpose on the first factor. For $1\le k\le K_m$ write $k=K_r+j$, $0\le j<r$. Let $\ell_k$ be the largest adjacency eigenvalue of the complete graph on $r$ vertices with one more vertex adjacent to $j$ of them, omitting the extra vertex when $j=0$. Put
$$
 L_k=\begin{cases}14/25&k=4,\\ \ell_k/(2\sqrt k)& k\ne4.\end{cases}
$$

## 1. Fixed weights

Let $\mu_i(W)$ be the negative eigenvalue magnitudes in decreasing order, padded by zeros, and take $w_1\ge\cdots\ge w_k\ge0$ with $\sum_i w_i^2=1$. Define
$$
 V(w)=\max_{W}\sum_{i=1}^k w_i\mu_i(W),\qquad
 V_*(w)=\max_{\|\psi\|=1}\sum_{i=1}^k w_i\mu_i((\psi\psi^*)^\Gamma).
$$
The first maximum ranges over trace-one block-positive operators, a [compact section](en/triangular.md#1-local-marginals).

**Theorem 1.** If $V(w)\ge L_k$, then every maximizer is a pure partial transpose. Consequently
$$
 \begin{cases}
 V(w)=V_*(w) &\text{if }V_*(w)\ge L_k,\\
 V(w)<L_k &\text{if }V_*(w)< L_k.
 \end{cases}
$$

**Corollary 2.** Suppose $X\succeq0$, $\mathrm{rank}\,X\le k\le K_m$ and $\|X\|_{\rm F}\le 1/L_k$. Then $I+X$ is APPT if and only if it is AS. At any such APPT point, every trace-one block-positive operator with zero pairing is a pure partial transpose. For $X\ne0$ with normalized eigenvalue list $w$ as above, the equivalence extends to the entire ray $I+sX$, $s\ge0$, if $V_*(w)\ge L_k$.

**Proof of the corollary.** For $X\ne0$ put $h=\|X\|_{\rm F}$. By rearrangement the negative of the pairing of any trace-one block-positive $W$ with any rotation of $X$ is at most $h\sum_i w_i\mu_i(W)$. For a pure partial transpose equality is attainable by alignment. Indeed at Schmidt rank $a$ there are $K_a$ strictly negative and $mn-a^2$ zero eigenvalues, hence at least $K_m$ nonpositive positions. Thus APPT means $hV_*(w)\le1$. If $hV(w)\ge1$ and $h\le1/L_k$, Theorem 1 gives $V(w)=V_*(w)$, so APPT forces equality and any zero pairing requires a maximizer. Otherwise all pairings are positive. Apply separable cone duality. For the ray assertion use the first case in Theorem 1 at any scale. The case $X=0$ is immediate. $\square$

## 2. The marginal estimates at fixed weights

We prove Theorem 1. For triangular $k$ and $k=2$, [the squared moment theorem](five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) gives $\sum_{i\le k}\mu_i^2\le L_k^2$ with equality only for pure partial transposes. Cauchy–Schwarz suffices. Otherwise $k<K_m$.

Fix a maximizer $W$ with $V(w)\ge L_k$. Set to zero the weights on padded zeros of its negative list. Divide by the Euclidean norm $\sigma>0$ of the remaining list to obtain $r_i$ of squared sum one. Then $W$ still maximizes for the modified weights, with value $P=V(w)/\sigma\ge L_k$, since the discarded terms are nonnegative at every competitor. Let $R$ have eigenvalues $r_i$ on the corresponding negative directions and zero elsewhere. Thus $R\succeq0$, $\|R\|_{\rm F}=1$, $-\mathrm{Tr}(WR)=P$. For every block-positive $Z$ and unitary $U$,
$$
 -\mathrm{Tr}(ZURU^*)\le\sum_i r_i\mu_i(Z)\le P\mathrm{Tr}\,Z .
$$
Consequently $X_0=R/P$ gives $I+X_0$ AS and in particular APPT. In the notation of the [ordered moment proof](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint) we have $C=1/\|X_0\|_{\rm F}^2=P^2$.

By [local congruence variation](en/triangular.md#2-why-the-two-marginals-agree-at-the-extremum), $W$ and the positive trace-one operator $-WR/P$ have identical marginals $H,K$. Write $D=\sqrt H\otimes\sqrt K$, $a_0=\mathrm{Tr}(WD)$, $v=\mathrm{Tr}\,W_-^2$ and $d=1-\mathrm{Tr}\,W^2$. The [marginal inequalities](en/triangular.md#1-local-marginals) give $W+D\succeq0$ and separability of $D-WR/P$. Thus
$$
 a_0\ge\frac1P\sum_i r_i\mu_i^2\ge \frac P{\sum_i r_i}\ge\frac P{\sqrt k},\qquad
 \sqrt{1-d}\ge\mathrm{Tr}(D|W|)\ge 2v+a_0. \tag{1}
$$
Here the middle lower bound on $a_0$ uses weighted Cauchy–Schwarz. For any $0<c\le P^2$ take $\alpha=\sqrt{c/k}$, $\Delta=1-2c-\alpha$. The selected moments and the [one-row calculation](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers) give
$$
 \begin{gathered}
 S_2=\sum_{i\le k}\mu_i^2\ge P^2,\qquad
 S_3\ge S_2^{3/2}/\sqrt k\ge c\alpha,\qquad a_0\ge\alpha,\\
 \||W|-D\|_{\rm F}^2\le 2\Delta-d,\qquad
 \max(\|H\|_\infty,\|K\|_\infty)\le1/(1+4c).
 \end{gathered} \tag{2}
$$
In detail, a local row projection $E$ of marginal mass $h$ satisfies $-\mathrm{Tr}(EWR)=Ph$. The diagonal block pairing is nonnegative and $\|ER(I-E)\|_{\rm F}\le1/2$ by positivity and unit Frobenius norm, as in the cited calculation. Thus $4ch^2\le\|EW(I-E)\|_{\rm F}^2\le h(1-h)$. This also gives the individual row inequality used in the weighted cubic estimate.

For any pure partial transpose $M$, rearrangement gives
$$
 b=\mathrm{Tr}(M_-R)\le P,\qquad b^2\le g=\sum_{i\le k}\mu_i(M)^2 . \tag{3}
$$
The first inequality uses maximality for the modified weights. The [scaled change of signs](rank-twelve.md#1-allowing-the-reflected-eigenvalues-to-change-magnitude) uses $T$ equal to the selected part of $W_-$, with $\mathrm{Tr}(D T)\ge S_2$. Its bounds therefore hold as written. In the [coupled error estimate](coupled-remainder.md#2-two-estimates-on-a-common-error) the corresponding comparison uses $P R$ and $\mathrm{Tr}(D R)\ge P$, also from $W+D\succeq0$.

## 3. Replacing the power assumption in the column estimate

For ranks $4,5,7,8$ the earlier proofs use a relation between $\|R\|_\infty$ and the leading negative magnitude derived from power weights. We give a replacement. Take the following constants. As in the cited proofs $p_0\le\sqrt c$, with $c=0.3136$ for rank four, otherwise $c=\ell_0^2/(4k)$ using the indicated lower bound on $\ell_k$.

| $k$ | $\ell_0$ | $p_0$ | $\theta$ | $t_0$ | $B_*$ |
|---:|---:|---:|---:|---:|---:|
| 4 | — | 0.56 | 0.80 | 0.136 | 0.52 |
| 5 | 2.5615528 | 0.5727806 | 0.85 | 0.1433 | 0.584 |
| 7 | 3.0861301 | 0.5832237 | 0.72 | 0.139 | 0.50 |
| 8 | 3.3234042 | 0.5875004 | 0.72 | 0.143 | 0.50 |

First apply [the weighted cubic calculation](weighted-cubic.md) for 4b, 7 and 8 and [five-edge concentration](five-concentration.md) for 5. Their initial inequalities are (1)–(3), including the individual row bound and the scaled change of signs. For 4b the needed estimates are $S_3\ge c\alpha$ and $a_0\ge\alpha$ at $\alpha=0.28$. The upper bound $0.281$ in the variance calculation is on this chosen $\alpha$. These steps precede the column estimate. Write
$$
 W^\Gamma=(1-t)Q+tY,\qquad Q=\psi\psi^*,\qquad
 Y\psi=0,\qquad \mathrm{Tr}\,Y=1,\qquad y=\|Y\|_{\rm F},
$$
where $1-t$ is the largest eigenvalue. At $t=0$ the Frobenius bound gives the conclusion directly. Otherwise we have $0<t<t_0$.

**Large leading weight.** By (1) and a second Cauchy–Schwarz inequality,
$$
 \sqrt{1-d}\ge\sum_{i\le k}(2+r_i/P)\mu_i^2
 \ge \left(\sum_i\frac{r_i^2}{2P^2+P r_i}\right)^{-1}.
$$
Decrease $P$ to $p_0$ on the right. The function $x\mapsto x/(2+\sqrt{x}/p_0)$ is concave for $x\ge0$, by differentiating on the interior. If $\|R\|_\infty=r_1>\theta\ge1/\sqrt k$, the sum in the denominator is largest at squared weights $\theta^2,(1-\theta^2)/(k-1),\ldots$ with the weak constraint $r_1\ge\theta$. Indeed equalize the tail by Jensen's inequality and then decrease the first weight to the endpoint. Thus
$$
 \sqrt{1-d}\ge
 \frac{p_0^2}{\theta^2/(2+\theta/p_0)+(1-\theta^2)/(2+\sqrt{(1-\theta^2)/(k-1)}/p_0)} .
$$
The right side exceeds $1$ for $k=5$ and $0.96$ for the other three rows. This excludes the large-weight case at five. For the other rows $d<0.0784$. The largest squared Schmidt coefficient is at most $0.444/(1-0.143)^2<0.8$ by [domination of the marginals of the square](hyperplane-ball.md#2-compression-of-arbitrary-witnesses). Hence $y\le2.5$ by the [uniform estimate](hyperplane-uniform.md), giving
$$
 d=2t-(1+y^2)t^2\ge 2t-7.25t^2 .
$$
The last expression exceeds $0.0784$ at both $0.05$ and $0.143$. Concavity forces $t<0.05$.

**Keeping the actual trace in one term.** In the [common error bound](coupled-remainder.md#2-two-estimates-on-a-common-error) take $M=Q^\Gamma$, $\epsilon=\mathrm{Tr}(M_+R)$, $A=(1+\rho)p_0$ and $t\le t_*$, $(1+\rho)t_*\le1$. By (3),
$$
 -\mathrm{Tr}(Y^\Gamma R)
 =\frac{P-b}{t}+b+\frac{1-t}{t}\epsilon
 \ge \frac{P-b}{t_*}+b+\frac{1-t}{t}\epsilon .
$$
In particular the term added to the squared error in that proof may be taken as $2A(1-t)\epsilon/t$, leaving the same right side in its inequality (1). Completing the square therefore allows the column coefficient $2u_i/(2u_i+B)$ at squared Schmidt weight $u_i$, where
$$
 B=\frac{At\|R\|_\infty}{1-t}.
$$
Likewise the [two-orientation calculation for rank four](rank-four-range.md#2-using-both-orientations) has coefficients $2u_i/(2u_i+B)$ and $2u_i/(u_i+B)$ on its two types of entries. All terms involving $t_*$ outside these column coefficients stay unchanged.

If $r_1\le\theta$, then $B\le p_0\theta/(1-t_0)<B_*$. Otherwise $k\ne5$, $t<0.05$ and the tables have $\rho\le r_*\le9$, so $B\le10p_0/19<B_*$. These are precisely the required upper bounds in the four row and graph comparisons. The [rational check](weighted-spectra-check.py) verifies the scalar comparisons and reads the bounds for $r_*$ from the two tables.

## 4. Applying the rank comparisons

We spell out the case division to clarify where the fixed-weight argument enters the existing proofs. In every case use $X_0$ for the dual perturbation, $C=P^2$ and $\alpha=\sqrt{c/k}$. All lower bounds on $c$ used here are chosen at or below $L_k^2$.

* For $k\ge51$ and $k\in\{20,22,27,29,34,35,37,38,42,43,44,46,47,48\}$ outside the triangular case, take $c=L_k^2$. [Section 5 of the cubic estimate](cubic-radii.md#5-all-exponents) gives the bounds on $c,\Delta$ for its Lemma 3. Apply that lemma with $Z=X_0$, $w=1$, since $I+X_0$ is PPT, $\mathrm{Tr}(W_-X_0)=1$ and $\|X_0\|_{\rm F}^2\le1/c$.
* For the sixteen ranks in [equation (1) of the rank nineteen proof](rank-nineteen.md#1-setup) and $k=9,11,13,17,18$, use $c=\ell_0^2/(4k)$ with its 24 bisections. Equations (1)–(3) above give the full initial estimates there and in [the rank thirteen proof](rank-thirteen.md#1-a-marginal-bound-for-all-the-maximizers), including $d\le1-(2c+\alpha)^2$. Their cubic, projection and graph estimates now exclude $t>0$. At [rank twelve](rank-twelve.md) use $\ell_0=4.2014723$ with the same estimates and the scaled change of signs in Section 2 above. The omitted negative squares and graph comparisons there apply unchanged.
* At [five](rank-five.md#3-combining-the-row-and-rank-bounds), [seven and eight](ranks-seven-eight.md#4-from-the-rows-to-each-graph) and [four](rank-four-range.md#3-certificate-details) use the parameters in Section 3. In each proof the concentration and omitted-square estimates use (1)–(3), the row tests use the resulting ranges of the Schmidt weights and $y$, and the last graph comparison uses the common error bound. Replace the upper bound on the column denominator parameter there by $B_*$ from Section 3. The certified polynomial matrices, trace intervals and graph inequalities are then identical. The contradictions to $t>0$ in those proofs apply.

This exhausts the nontriangular ranks greater than two. In all cases $W$ is a pure partial transpose, proving Theorem 1. $\square$

## 5. Four independent upper deviations

**Corollary 3.** Suppose $4\le m\le n$ and $X\succeq0$ has rank at most four with eigenvalues $a\ge b\ge c\ge d\ge0$, followed by zeros. Put $s=a^2+b^2+c^2+d^2$. For $s\le625/196$,
$$
 \boxed{\quad I+X\ \mathrm{AS}\quad\Longleftrightarrow\quad
 I+X\ \mathrm{APPT}\quad\Longleftrightarrow\quad
 16-4s-4abc+c^2d^2\ge0 .\quad}
$$

**Proof.** By Corollary 2 it remains to calculate the pure maximum. For nonnegative decreasing Schmidt coefficients $x_i$ of squared sum one, negative magnitudes are the products $x_i x_j$, $i<j$, padded by zeros. The first two pairs can be taken as $12,13$. The next two are $14,23$ in either order or $14,15$ when available. Resolve ties lexicographically. Conversely, assigning the four deviations to any four distinct pairs and taking any unit nonnegative vector yields a lower bound for the maximum by rearrangement.

Twice the maximum is therefore the largest of the corresponding weighted adjacency radii by the Rayleigh principle. A star has radius $\sqrt s$. For the triangle with one pendant edge and weights $a,b,c,d$ on $12,13,23,14$ respectively, the characteristic polynomial is
$$
 f(z)=z^4-s z^2-2abc z+c^2d^2.
$$
Putting $d$ on $23$ instead gives $z^4-s z^2-2abd z+c^2d^2\ge f(z)$ for $z\ge0$, so its largest root cannot be larger. Also $f(\sqrt s)\le0$ since $cd^2\le2ab\sqrt s$. This proves that the first triangle assignment gives the maximum, also in dimension four where the star is unavailable.

The squared Frobenius norm of its adjacency matrix is $2s<8$, so at most one eigenvalue can be at least $2$. The largest eigenvalue is at most $2$ precisely when $f(2)\ge0$. By the alignment in Corollary 2 this is the APPT test. $\square$

**Example outside every rank-four Schatten guarantee ball.** Take
$$
 (a,b,c,d)=\left(\frac{11}{10},\,1,\,\frac45,\,\frac3{\sqrt{28}}\right).
$$
These four deviations are distinct, $s=111/35<625/196$ and $f(2)=0$. Thus $I+X$ is AS on the APPT boundary. Increasing all four deviations proportionally violates APPT.

To see why the sharp uniform radii alone miss this example, choose a positive unit Perron vector $x$ for the indicated triangle with a leaf, with eigenvalue $2$. Write $u=(x_1x_2,x_1x_3,x_2x_3,x_1x_4)$. Then $u\cdot(a,b,c,d)=1$. If the given point belonged to a rank-four Schatten $q$ ball guaranteeing APPT, every nonnegative four-vector of the same $q$ norm would pair with $u$ to at most one. Indeed place its entries on the four corresponding negative directions of the pure partial transpose. So equality in Hölder's inequality is necessary. The eigenvalue equations give
$$
 \frac{u_1}{u_2}=\frac{2a+cb}{2b+ca}=\frac{25}{24},\qquad
 \frac{u_2}{u_3}=\frac{4-c^2}{2a+cb}=\frac{28}{25}.
$$
For $1<q<\infty$ these ratios would be $(a/b)^{q-1},(b/c)^{q-1}$. Yet $(25/24)^2<11/10$ forces $q-1<1/2$, whereas $(28/25)^2>5/4$ forces $q-1>1/2$. At $q=1$ all four products would have to be equal, and at $q=\infty$ all four deviations would have to be equal. Both are impossible. No such APPT ball contains this example, and the same follows for AS balls.

## 6. Five independent upper deviations

**Corollary 4.** Let $4\le m\le n$ and let $X\succeq0$ have at most five nonzero eigenvalues $a\ge b\ge c\ge d\ge e\ge0$, padding with zeros. Write $s=a^2+b^2+c^2+d^2+e^2$. If
$$
 s\le \frac{40}{9+\sqrt{17}},
$$
then the common necessary and sufficient test for APPT and AS of $I+X$ is
$$
 \boxed{\quad 16-4s-4a(bc+de)+(be-cd)^2\ge0 .\quad}
$$
The smaller cutoff on $s$ here arises from $1/L_5^2=20/\ell_5^2$ and $\ell_5=(1+\sqrt{17})/2$. For APPT alone in both Sections 5 and 6, one may replace the cutoff by $s\le4$ and use that cutoff together with the respective polynomial inequality as an exact test.

**Proof.** As in Section 5, optimize by assigning the five weights to five pairs. We show the assignment on $12,13,23,14,24$, in that order, has maximum adjacency radius. Its polynomial is
$$
 f(z)=z^4-s z^2-2a(bc+de)z+(be-cd)^2.
$$
After the first two pairs $12,13$, the first five pairs of a decreasing list form one of three graphs. Indeed their set is closed under decreasing either endpoint when the result is a valid pair. Without $23$ it is a star. With $23$ it must contain $14$, and the final edge of the set is either $24$ or $15$.

* For the graph with $24$, that pair follows $14,23$ in the product ordering. Swapping their weights $c,d$ preserves the constant term and increases the polynomial by $2a(b-e)(c-d)z$.
* With $15$, put $u$ on $23$ and the other two of $c,d,e$ on $14,15$. Combine the two pendant edges by an orthogonal rotation of the leaf coordinates. Apart from a zero eigenvalue the polynomial is
$$
 f_u(z)=z^4-s z^2-2abu z+u^2(c^2+d^2+e^2-u^2).
$$
For $u=d,e$ let $v$ be the remaining one of $d,e$. Then $f_c(z)-f_u(z)=(c-u)[-2abz+(c+u)v^2]\le0$ at $z\ge\sqrt s$, since $(c+u)v^2\le2ba^2$. Furthermore
$$
 f(z)-f_c(z)=-2ade z+(b^2-c^2)e^2-2bcde\le0
$$
there, using $b^2e^2\le azde$.
* The star has radius $\sqrt s$. We have $f_c(\sqrt s)\le0$ because $c(d^2+e^2)\le2ab\sqrt s$, so $f(\sqrt s)\le0$ as well.

Thus the claimed graph attains the maximum even when some other graphs require too many vertices. In both Sections 5 and 6 the maximizing radius is at least $\sqrt s$. Therefore APPT requires $s\le4$, and in this range at most one adjacency eigenvalue can reach $2$ or higher. Indeed two such eigenvalues at $2s=8$ would exhaust the sum of squares and contradict trace zero. The polynomial at $2$ gives the exact APPT test. Corollary 2 gives AS in the stated smaller range. $\square$

**A second boundary example.** Take
$$
 (b,c,d,e)=\tfrac1{25}(20,19,18,17),\qquad
 a=\tfrac12\left(\sqrt{(4-b^2-d^2)(4-c^2-e^2)}-bc-de\right).
$$
Here $0.901<a<0.902$, $s<3.02<40/(9+\sqrt{17})$. The factorization
$$
 f(2)=(4-b^2-d^2)(4-c^2-e^2)-(2a+bc+de)^2
$$
places this AS example on the APPT boundary. For the positive Perron vector of the maximizing graph the ratios of the products on $13,23$ and on $14,24$ are both $x_1/x_2$. Membership in a rank-five Schatten guarantee ball for $1<q<\infty$ would imply $(b/c)^{q-1}=(d/e)^{q-1}$ by the same Hölder argument as above. But $be\ne cd$. Nor can the products all agree, since that would imply $x_1=x_2$ and the first two eigenvector equations would then give $(b-c)x_3+(d-e)x_4=0$. This excludes $q=1$, and the distinct deviations exclude $q=\infty$.

### Testing rational examples

For both local dimensions at least four, run the [calculator and checks](weighted-spectra-check.py) with the nonnegative eigenvalues of $X$ as fractions or finite decimals. Omit the zero tail. From this directory, for example,

~~~sh
python3 -I -B weighted-spectra-check.py --deviations 0.901 0.8 0.76 0.72 0.68
python3 -I -B weighted-spectra-check.py --deviations 0.9 0.9 0.9 0.9
~~~

The first gives APPT and AS. The second gives APPT with AS undetermined by the implemented tests. For one to three positive entries the program uses the [three-deviation result](en/three.md). It interprets each supplied number exactly. Running without arguments checks the scalar inequalities, expands the determinant symbolically, tests the two boundary examples and exercises the calculator.

## 7. Other families of norm balls

**Corollary 5.** Fix $k\le K_m$ with $k\ne4$. Let $G$ be a norm on $\mathbb R^k$ invariant under coordinate permutations and sign changes. Assume
$$
 G(x)\ge G(\mathbf1)\,\|x\|_2/\sqrt k .
$$
For $X\succeq0$ of rank at most $k$, apply $G$ to its eigenvalues padded to length $k$. Then the sharp guarantee radii for APPT and AS of $I+X$ in this norm agree. This includes any positive linear combination or maximum of Schatten norms with exponents in $[2,\infty]$ by the power mean inequality.

**Proof.** The equal list $x=t\mathbf1$ violates APPT as soon as $t>2/\ell_k$ by testing the clique with the extra vertex. Thus the sharp APPT radius is at most $2G(\mathbf1)/\ell_k$. Every point of the corresponding closed ball has $\|X\|_{\rm F}\le2\sqrt k/\ell_k=1/L_k$. Corollary 2 applies to each APPT point. The reverse inequality on the radii follows from AS implying APPT. $\square$

More generally, the same argument applies to dilates of any compact family of nonnegative $k$-vectors containing $\mathbf1$ and contained in the Euclidean ball of radius $\sqrt{k}$. Include all global orientations. The first loss of the APPT guarantee occurs at or before scale $2/\ell_k$. Up to and including that scale every individual APPT member is AS. The condition on $k$ is essential to this deduction, since the threshold used for four is larger than $\ell_4/4$.
