# The sharp group condition for the Erdős–Hall Poisson profile

**Research note.** This note treats representation multiplicities at a bounded mean, not the threshold for covering an entire group. It gives a pure probabilistic theorem and a conditional arithmetic corollary. It is not externally refereed.

Let $G$ be a finite abelian group, written additively, with $n=|G|$. Let $U_1,\ldots,U_k$ be independent uniform elements of $G$, and set
$$
F_b=\#\left\{\varnothing\ne S\subseteq\{1,\ldots,k\}:
                  \sum_{j\in S}U_j=b\right\},\qquad
\lambda_n=\frac{2^k}{n},\qquad 2G=\{2u:u\in G\}.
$$
The sample is indexed; repeated entries are allowed. Write $\mathsf{Pois}(\lambda)$ for the Poisson law and $\|\cdot\|_{\rm TV}$ for total variation distance.

## 1. Statements

**Theorem 1.** Suppose $n\to\infty$ and the numbers $\lambda_n$ stay in a fixed compact subinterval of $(0,\infty)$. The following are equivalent:

1. $|2G|\to\infty$.
2. For every fixed $m$ and every list of $m$ distinct targets $b_1,\ldots,b_m\in G$, the vector $(F_{b_1},\ldots,F_{b_m})$ has total variation distance $o(1)$ from $m$ independent $\mathsf{Pois}(\lambda_n)$ variables, uniformly in the targets.
3. $F_0$ has total variation distance $o(1)$ from $\mathsf{Pois}(\lambda_n)$.
4. The empirical probability distribution $n^{-1}\sum_{b\in G}\delta_{F_b}$ has total variation distance $o_{\mathbb P}(1)$ from $\mathsf{Pois}(\lambda_n)$.

In item 4, including the empty subset makes no difference: it changes at most one out of $n$ entries. For all four items the conclusion also holds with a uniformly sampled $k$-element subset, since the independent sample has a repeated entry with probability $O(k^2/n)=o(1)$.

For a uniform random target $B$ independent of the $U_j$, there are more precise moment identities, valid without item 1. With $(x)_h=x(x-1)\cdots(x-h+1)$,
$$
\begin{aligned}
\mathbb E(F_0)_3&=\lambda_n^3+\frac{\lambda_n^2}{|2G|}+O((7/8)^k),\\
\mathbb E(F_B)_4&=\lambda_n^4+\frac{\lambda_n^3}{|2G|}+O((15/16)^k).
\end{aligned}
\tag{1}
$$
Here and below the implicit constants in fixed-order moment estimates may depend on an upper bound for $\lambda_n$.

Theorem 1 gives the sharp condition for the empirical Poisson law of [Erdős–Hall, Theorem 1](https://www.renyi.hu/~p_erdos/1978-45.pdf). Their Condition A asks that the proportion of elements of each fixed order tend to zero, and the paper suggests near the start that this might be necessary. It is not: for instance $G=(\mathbb Z/3\mathbb Z)^d$ satisfies $2G=G$ and fails Condition A. The counterexample to the suggested necessity concerns the empirical law itself, not merely a fixed residue.

**Theorem 2 (conditional prime-window divisors).** Fix any $\alpha>0$. There is a fixed $D=D(\alpha)>0$ with the following property. For integers $q\to\infty$ put
$$
X=\left\lfloor\exp(q^\alpha)\right\rfloor,\qquad
Z=\exp(q^{\alpha/2}),\qquad Y=\exp(q^\alpha/(D\log q)).
$$
For $N$ uniform on $\{1,\ldots,X\}$, let $A(N)$ be the product of the distinct prime divisors of $N$ in $(Z,Y]$. Condition on $\omega(A(N))=k$, with $2^k/\varphi(q)$ in a fixed compact subinterval of $(0,\infty)$. Then for any fixed list of distinct reduced classes $a_1,\ldots,a_m\bmod q$ the counts
$$
C_{a_j}(N)=\#\{d>1:d\mid A(N),\ d\equiv a_j\bmod q\}
$$
have joint total variation distance $o(1)$ from independent $\mathsf{Pois}(2^k/\varphi(q))$ laws, uniformly in the classes. Under the same conditioning, the empirical distribution of all reduced-class counts is $o_{\mathbb P}(1)$ in total variation from that law. For example, the fraction of reduced classes represented converges in probability to $1-\exp(-2^k/\varphi(q))$ in the sense that their difference tends to zero.

The arithmetic statement concerns only divisors from the squarefree prime window and only the stated conditioning. In particular it is not an unconditional Poisson statement for all divisors of $N$ or an improved threshold for Erdős problem #697.

## 2. A binary matrix lemma

Fix a moment order $h$. Given $h$ distinct nonempty indexed subsets, form their incidence matrix $M$ with $h$ rows and $k$ columns. Its rows are distinct, nonzero binary words. Denote its set of distinct columns by $T\subseteq\{0,1\}^h$. Let $s_1\mid\cdots\mid s_d$ be the positive Smith factors of this integer matrix. Write $r$ for the number of its unit Smith factors, allowing $r=d$. This equals the minimum over primes $\ell$ of the rank of $M\bmod \ell$. Indeed if $r<d$, any prime divisor of $s_{r+1}$ realizes the minimum, and if $r=d$ all prime ranks are $d$.

For any $b\in G^h$, $\mathbb P(MU=b)$ is either zero or
$$
\frac{1}{|\operatorname{im}(M:G^k\to G^h)|}
=\prod_{i=1}^d\frac{1}{|s_iG|}
\leq n^{-r}.
\tag{2}
$$
This follows from integer row and column operations, which induce bijections over any abelian group, and uniformity on the image.

Choose a prime $\ell$ attaining the minimum rank. Selecting $r$ independent rows gives a coordinate projection that is injective on the $\mathbb F_\ell$ column span. Thus $|T|\leq 2^r$. The only case requiring additional work is $r<h$ and $|T|=2^r$. Then the set of projected columns is the entire binary $r$-cube. Every other coordinate is a linear form in the chosen coordinates modulo $\ell$. Evaluation on the unit columns shows that each coefficient is 0 or 1. If $\ell$ is odd, any form with two coefficients 1 takes value 2 on a two-unit sum, which is forbidden. All rows would therefore be zero or repeats of chosen rows, a contradiction. This also rules out the possibility $r=d<h$ in the equality case, since one could then choose any odd prime.

It follows that in this equality case $\ell=2$, and any nonpivot row is a parity of at least two pivot coordinates because zero and repeated rows are forbidden. Take indices $i,j$ among two of its nonzero coefficients. Form an $(r+1)$-minor with the pivot rows, this other row, and columns whose pivot projections are the $r$ units and $e_i+e_j$. The upper $r\times r$ block is the identity, and subtracting the two unit columns from the last column leaves bottom entry $-2$. The minor has determinant $-2$. Since the first $r$ factors are 1 and $s_{r+1}>1$ divides this minor, $s_{r+1}=2$. In this case (2) improves to
$$
\mathbb P(MU=b)\leq \frac{n^{-r}}{|2G|}.
\tag{3}
$$
No bound on the other Smith factors is required.

## 3. Factorial moments and sufficiency

Consider a mixed factorial moment of target counts with total order $h\geq1$, the targets being distinct. Its expansion has possible terms only from distinct nonzero rows: repetition within one target is forbidden by the falling factorial, and a repeated row across two distinct targets has probability zero. For each admissible row tuple the right-hand side $b\in G^h$ is prescribed.

For $r=h$, (2) gives the exact probability $n^{-h}$. Out of the $(2^k-1)_h$ possible ordered row tuples, all but $O_h((2^h-1)^k)$ do have $r=h$: a tuple whose columns include the $h$ different unit vectors has an $h$-minor of determinant 1, and the number of sequences missing any fixed unit vector is $(2^h-1)^k$. These full-image terms contribute $\lambda_n^h+O_h((1-2^{-h})^k)$.

There are only finitely many $T$ for fixed $h$. Any fixed $T$ yields at most $|T|^k$ column sequences. If $r<h$ and $|T|<2^r$, equation (2) bounds the contribution for one support by
$$
(2^r-1)^k n^{-r} \leq \lambda_n^r(1-2^{-h})^k .
$$
If $r<h$ and $|T|=2^r$, equation (3) instead bounds it by $\lambda_n^r/|2G|$. Consequently, uniformly in the targets and group structure,
$$
\mathbb E\prod_{j=1}^m(F_{b_j})_{h_j}
=\lambda_n^h+O_h\big((1-2^{-h})^k+|2G|^{-1}\big),
\qquad h=\sum_{j=1}^m h_j\geq1 .
\tag{4}
$$
In particular all fixed moments are bounded even without $|2G|\to\infty$.

If $|2G|\to\infty$, on any subsequence where $\lambda_n\to\lambda>0$, the moments converge to the joint Poisson moments. The first moments give tightness and the next-order bounds give uniform integrability for any fixed moment of the sum of the counts. Any subsequential limit has those same mixed factorial moments. They characterize the independent Poisson vector: expanding $\prod_j(1+t_j)^{F_j}$ for nonnegative $t_j$ and taking expectations by monotone convergence gives $\exp(\lambda\sum_j t_j)$ for the limiting vector. Since the state space is discrete, tightness and convergence of atom probabilities also give convergence in total variation. The compact range for $\lambda_n$ now removes the need for convergence of $\lambda_n$, by taking further subsequences. The same argument with an arbitrary choice of target lists on each subsequence proves uniformity over targets.

For the empirical distribution, fix $a\geq0$ and average $\mathbf 1_{\{F_b=a\}}$ over $b\in G$. The uniform one-target law gives the expected value $\mathsf{Pois}(\lambda_n)(\{a\})+o(1)$, and the uniform two-target law makes the variance $o(1)$, since only $1/n$ of the pairs have repeated targets. Finally $n^{-1}\sum_bF_b=(2^k-1)/n\leq \lambda_n$, deterministically, so the tail above $a=A$ in the empirical distribution is at most $\lambda_n/(A+1)$. The Poisson tail satisfies the same upper bound. This upgrades convergence of each fixed mass to convergence in probability in total variation.

## 4. The parity contribution and necessity

In the factorial moment of order 3 at target zero, the only possible support with $r<3$ and $|T|=2^r$ is the even-parity plane in $\{0,1\}^3$. To see this, the argument in §2 makes $T$ a full binary linear space, and its three coordinate forms must be distinct and nonzero. Hence $r\geq2$, and at $r=2$ the three forms are precisely the three nonzero forms. The support has four elements; exactly $4^k+O(3^k)$ ordered column sequences use all of them. Its Smith entries are $(1,1,2)$; zero is always in the image. These terms contribute $\lambda_n^2/|2G|+O((3/4)^k)$, and together with the bounds for the other support classes this proves the first line of (1).

For order 4, a full binary space with four distinct nonzero coordinate forms and $r<4$ must have $r=3$. It is a hyperplane with exactly one nonzero relation over $\mathbb F_2$. The relation has weight 3 or 4, again because rows are nonzero and distinct. Each hyperplane has eight vertices and contributes $8^k+O(7^k)$ ordered column sequences that use the entire hyperplane. Choose three coordinate pivots, with the fourth coordinate in the relation as nonpivot. Since all cube vertices occur, the pivot equations can be set independently using the three unit columns. Subtracting the involved pivot rows from the nonpivot row leaves an equation with coefficients in $\{0,-2\}$, containing a coefficient $-2$ on a column with two involved units. Via the three unit columns the right-hand side of this last equation is $(1-j)B$, where $j$ is the number of involved pivot rows, namely 2 or 3. Thus the probability at common target $B$ is $1/(n^3|2G|)$ if $(1-j)B\in 2G$, and zero otherwise. When $j=3$ this always holds; this is the unique weight-4 plane. When $j=2$ this holds with probability $|2G|/n$ at uniform $B$; the four such planes contribute $O(\lambda_n^3/n)$. The estimates from §3 for other supports give the second line of (1).

If $|2G|$ fails to tend to infinity, there is a subsequence on which it is bounded and $\lambda_n$ tends to a positive limit. Either moment in (1) then exceeds the corresponding Poisson moment by a positive amount asymptotically. The moments of the next order are uniformly bounded by (4) (for a uniform independent target, average the single-target bound). Thus the third or fourth falling factorial, respectively, is uniformly integrable. Poisson convergence of $F_0$ would contradict the first line. Convergence in probability of the empirical profile would give Poisson convergence at an independent uniform $B$ by averaging the bounded total variation distance, contradicting the second line. This proves the remaining implications in Theorem 1. For an independent check on the finite geometry, the proper binary subspaces with nonzero, distinct coordinate forms in ambient dimensions $2,3,4,5$ number $0,1,5,31$, respectively. Direct enumeration finds a minor of absolute determinant 2 in all of them. The proof does not use the enumeration.

## 5. Transfer to divisors in a finite integer interval

All estimates in this section are as $q\to\infty$, with $\alpha$ fixed. Let $\mathcal P$ be the primes in $(Z,Y]$. Introduce an independent comparison model in which each $p\in\mathcal P$ is selected with probability $1/p$. For any fixed $q$ this is also the exact model for a uniform residue modulo the product of these primes, by the Chinese remainder theorem. It is not assumed to be exact for a finite interval.

Put
$$
\mu=\sum_{p\in\mathcal P}1/p,\qquad
w_p=1/(p-1),\qquad W=\sum_{p\in\mathcal P}w_p .
$$
The prime number theorem and partial summation give
$$
W=\tfrac{\alpha}{2}\log q-\log(D\log q)+o(1),\qquad
W=\mu+O(1/Z).
\tag{5}
$$
For each fixed $D$, in particular $\mu\leq C\log q$ and $W\geq c\log q$ eventually, with $C=2+\alpha$, $c=\min(1,\alpha/4)$. The scaling of $k$ gives $k\leq 2\log q$ eventually. Conditional on exactly $k$ selected primes in the independent model, the set is distributed with mass proportional to $\prod_{p\in S}w_p$. Equivalently, it is an unordered sample from $k$ independent draws with mass $w_p/W$, conditioned on all draws being distinct. The repetition probability is $O(k^2/(ZW))$. Writing $p_*$ for the independent model probability of the conditioning event, the elementary symmetric sum gives the lower bound
$$
p_*=\prod_{p\in\mathcal P}(1-1/p)\frac{W^k}{k!}
         \mathbb P(\text{the }k\text{ weighted draws are distinct})
\geq q^{-D_0},\qquad
D_0=2C+2\log(2/c)+2 .
\tag{6}
$$
Indeed the first product is at least $e^{-2\mu}$, the last probability tends to 1, and $W^k/k!\geq(c/2)^k$.

Choose a fixed $E$ large enough that $C+E\log(eC/E)<-D_0-3$. Fix $D=4(E+3)$ in the theorem, so $\mathcal P,Z,Y$ are now fully specified, and let $J=2\lfloor E\log q/2\rfloor$. For $S\subseteq\mathcal P$ of size $k$, apply the even and odd Bonferroni truncations at orders $J$ and $J-1$ to the event that exactly $S$ divides $N$. For each term corresponding to $S\cup T$ with $T\cap S=\varnothing$, the probability in the finite interval differs from $\prod_{p\in S\cup T}1/p$ by at most $1/X$, by the floor formula. The two independent-model brackets have gap $\prod_{p\in S}p^{-1}\sum_{T\cap S=\varnothing,\ |T|=J}\prod_{p\in T}p^{-1}$. Summing these comparison bounds over all $S$ of size $k$ gives
$$
\sum_{|S|=k}\big|\mathbb P_X(\text{exactly }S)-\mathbb P_*(\text{exactly }S)\big|
\leq \frac{(J+1)Y^{k+J}}{X}+\frac{\mu^k}{k!}\frac{\mu^J}{J!}
=o(q^{-D_0}).
\tag{7}
$$
For the first term, $Y^{k+J}\leq \exp(q^\alpha/4)$ for large $q$. For the second, $\mu^k/k!\leq e^\mu\leq q^C$, and $J!\geq(J/e)^J$ by integrating the logarithm, giving $q^{C+E\log(eC/E)+o(1)}$. This proves (7), including the summation over the growing number of supports. The conditioning event for the finite interval therefore has positive probability eventually, and normalizing in (7) using (6) costs $o(1)$ in total variation.

In the weighted independent sample, a draw lands in class $a\bmod q$ with probability $W_a/W$, where $W_a=\sum_{p\in\mathcal P,\ p\equiv a(q)}w_p$. The Siegel–Walfisz theorem applies throughout the interval and uniformly in all reduced $a$ because $q\leq (\log Z)^{2/\alpha}$. For every fixed $L>0$, it gives
$$
W_a=\frac{\log\log Y-\log\log Z}{\varphi(q)}+O_{\alpha,L}(q^{-L}).
\tag{8}
$$
For example, apply the prime-counting form with error $O(x(\log x)^{-B})$ for a sufficiently large fixed $B$, and partially sum from $Z$ to $Y$. The two endpoint errors and the integral of the error are $O((\log Z)^{1-B})$, uniformly in the upper endpoint; replacing $1/p$ by $1/(p-1)$ costs at most $O(1/Z)$. Thus the residue of a weighted draw differs from uniform by $O_{\alpha,L}(q^{1-L}/W)$ in total variation after summing over the classes, and all $k$ draws differ from the uniform independent model by $o(1)$. Removing repetitions of the actual primes also costs $o(1)$ as above. These errors concern joint distributions of the selections or their residues, so remain $o(1)$ under the map taking all the divisor class counts.

Finally for $G=(\mathbb Z/q\mathbb Z)^\times$ we have $|2G|=\varphi(q)/|G[2]|\to\infty$. Indeed $\varphi(q)\geq q/2^{\omega(q)}$, and the Chinese remainder theorem and the elementary prime-power root count for $x^2=1$ give $|G[2]|\leq 2^{\omega(q)+1}$. For an odd prime power the two factors $x-1,x+1$ are coprime at that prime; for the power of 2 there are at most four roots, since one of the two factors has 2-adic valuation 1 when $x$ is odd. Also $q\geq(\omega(q)+1)!$, hence $\omega(q)=o(\log q)$. A nonempty choice of the selected primes gives a distinct divisor $d>1$ by unique factorization, and its residue is the corresponding group product. Theorem 1 therefore applies to the joint target counts and the empirical profile. This finishes the proof of Theorem 2.

## References and scope of comparison

- [P. Erdős and A. Rényi, *Probabilistic methods in group theory*, J. Analyse Math. 14 (1965), 127–138](https://www.renyi.hu/~p_erdos/1965-15.pdf) introduced this random subset-sum model. [P. Erdős and R. R. Hall, *Some new results in probabilistic group theory*, Comment. Math. Helv. 53 (1978), 448–457](https://www.renyi.hu/~p_erdos/1978-45.pdf) is the direct predecessor: see Theorem 1, the discussion of Condition A and Bognár's fourth moment on pp. 448–449, and the real-cube equality lemma on pp. 450–451. They already show failure of the Poisson profile on elementary abelian 2-groups. The present increment is the exact general criterion, the prescribed-target version and the moment obstruction for all sequences with bounded $|2G|$ along a subsequence.
- [J. Ma and Q. Tang, *An Erdős problem on random subset sums in finite abelian groups*, arXiv:2602.05768v2](https://arxiv.org/html/2602.05768v2), Lemmas 2.2–2.3 and Proposition 3.1, use binary incidence ranks and factorial moments for a strong prime-order void estimate in a growing-mean range. That method is close to the moment computation here. The separating point here is the full-cube equality case in characteristic 2 and its single Smith factor 2, for arbitrary finite abelian groups at bounded mean. [A. Koide's preprint](https://figshare.com/articles/preprint/Constant-Accuracy_Thresholds_for_Random_Subset_Sums_in_Finite_Abelian_Groups/34528845) also advertises Smith multiplicities and saturated lattices in the distinct whole-group coverage problem. Its repository abstract was accessible, but the deposited full manuscript was not accessible for this check. This note does not claim to settle or improve the coverage threshold or establish priority relative to an uninspected theorem.
- For divisor residues, [R. R. Hall, *On some conjectures of Erdős in Astérisque, I*, J. Number Theory 42 (1992), 313–319](https://doi.org/10.1016/0022-314X(92)90096-8) settles the threshold in #697. [P. Erdős and G. Tenenbaum, *Ensembles de multiples de suites finies*, Discrete Math. 200 (1999), 181–203, Theorem 4](https://tenenb.perso.math.cnrs.fr/PPP/Suites_finies.pdf) prove an unconditional Gaussian transition for coverage of reduced classes by bounded divisors. [R. de la Bretèche, *Répartition des diviseurs dans les progressions arithmétiques*, Bull. London Math. Soc. 32 (2000), 257–262](https://doi.org/10.1112/S0024609399006773) gives the Gaussian transition for hitting one prescribed class. The conditioning and multiplicity statistic here are different; neither earlier Gaussian law is asserted to be Poisson.
