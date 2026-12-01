# A sharp count of two-base antichain representations and the loss from collisions

Research note, 2026-12-01. Author-side mathematical checks and the finite checks in §6; not externally refereed.

Let $p>q\ge2$ be fixed coprime integers. An admissible representation is a nonempty finite set of terms $p^a q^b$, with $a,b\ge0$, no two of which divide one another. Put
$$
r(n)=\#\{\text{admissible representations of }n\},\qquad
T(X)=\sum_{1\le n\le X}r(n),\qquad D(X)=\#\{1\le n\le X:r(n)>0\}.
$$
All logarithms below are natural. Write
$$
\alpha=\log p,\quad\beta=\log q,\quad s=1/\alpha+1/\beta,\quad
\theta=\frac{\beta}{\alpha+\beta},\qquad
\kappa=\frac{\log(1+\alpha/\beta)}{\alpha}
       +\frac{\log(1+\beta/\alpha)}{\beta}.
$$

**Theorem.** As $X\to\infty$, uniformly over real $X$ for this fixed pair,
$$
T(X)\asymp_{p,q} \frac{X^\kappa}{(\log X)^{3/2}}. \tag{1}
$$
The same order holds if the cutoff “sum at most $X$” is replaced by “every term at most $X$”, counting the representations rather than their values in both cases. For a uniformly chosen representation of sum at most $X$, its number $K$ of terms satisfies $K/\log X\to 1/\log(pq)$ in probability. More quantitatively, for $u\ge0$ and $X$ large,
$$
\Pr\left(\left|K-\frac{\log X}{\log(pq)}\right|\ge u+C\right)
 \le C(\log X)^{3/2}\exp(-c u^2/\log X), \tag{2}
$$
where $c,C>0$ depend only on $p,q$.

Either $r(n)\le1$ identically, so $D(X)=T(X)$, or there is $\delta>0$ such that
$$
D(X)\ll_{p,q} \frac{X^{\kappa-\delta}}{(\log X)^{3/2}}. \tag{3}
$$
In the second case, there are also $\eta,c'>0$ such that a uniformly selected representation of sum $\le X$ has a value $n$ with $r(n)\ge X^\eta$ with probability $1-O_{p,q}(X^{-c'})$. Uniform sampling of representations is not uniform sampling of integers.

For #1110, the distinction between $D$ and $T$ is essential. Formula (1) gives the sharp logarithmic factor for the total count; (3) applies even with a single collision witness, but its explicit savings in the examples below do not establish density zero for $(9,2)$ or $(5,3)$. Neither the theorem nor the samples resolve the open density question for those pairs.

## 1. Paths and wall

Coprimality makes divisibility equivalent to the coordinatewise order on $(a,b)$; the exponent pairs of a representation therefore increase in their first coordinate and decrease in the second when read left to right. In a rectangle $0\le a\le A,\ 0\le b\le B$, they correspond bijectively to east/south paths from $(0,B+1)$ to $(A+1,0)$. A pair $(a,b)$ is the vertex $(a+1,b+1)$ at which an east step is immediately followed by a south step. For the inverse, drop to the height of the first such vertex, move east to it, drop to the next height and repeat. After the last vertex drop to height zero and move east to the endpoint. The empty set corresponds to all south steps followed by all east steps. Thus the correspondence includes all paths, not just paths ending in a certain step.

For $Y\ge2$, let $L=\log Y$, $A=\lfloor L/\alpha\rfloor$, $B=\lfloor L/\beta\rfloor$, $m=A+1$, $n=B+1$, $N=m+n=sL+O(1)$. The height at any vertex $(x,y)$ is $H=\alpha x+\beta y$; the corner term there is $e^{H-\alpha-\beta}$. The initial and final heights $h_0=\beta n,\ h_1=\alpha m$ are each within $O_{p,q}(1)$ of the wall $h=L+\alpha+\beta$ and lie below it. The highest height of a path occurs at an endpoint or east/south corner. Hence the event
$$
\mathcal E_Y=\{H_t\le h\ (0\le t\le N),\ H_N=h_1\}
$$
is exactly the event that the selected path has the prescribed endpoint and every corner term is $\le Y$.

Use independent east steps of probability $\theta$ and south steps of probability $1-\theta$. The increments $+\alpha,-\beta$ have mean zero. A height endpoint $h_1$ at time $N$ forces precisely $m$ east and $n$ south steps, so every prescribed-endpoint path has probability
$$
w_Y=\theta^m(1-\theta)^n\asymp_{p,q}Y^{-\kappa}. \tag{4}
$$
Moreover $m-\theta N=O_{p,q}(1)$, since $\theta s=1/\alpha$. Binomial probabilities give $\Pr(H_N=h_1)\asymp_{p,q}(N+1)^{-1/2}$ by Stirling. More generally the maximum point probability of $t$ independent steps, with either sign of these increments, is $O_{p,q}((t+1)^{-1/2})$.

## 2. Two-sided wall probability

We use the following elementary walk estimate. Between starting and ending heights at distances $u,v\ge0$ below a fixed wall, the probability of staying below the wall for $t$ steps and landing exactly at the specified end is at most
$$
C\,\frac{(u+1)(v+1)}{(t+1)^{3/2}}. \tag{5}
$$
The constants may depend on the two step sizes.

For the one-sided bound, start a centered walk $S_j$ at zero, let $D_0$ bound the absolute step, and take the first exit $\tau$ from $[-R,u]$ with $R=\sqrt{t+1}$. At $\tau\wedge j$ the state lies in $[-R-D_0,u+D_0]$. On that interval the quadratic $f(z)=(z+R+D_0)(u+D_0-z)$ is nonnegative. The increment identity for the stopped walk is $\mathbf E f(S_{\tau\wedge j})=f(0)-\operatorname{Var}(S_1)\mathbf E(\tau\wedge j)$. Thus $\mathbf E\tau\ll (u+1)(R+1)$. The stopped linear martingale, with bounded overshoot, gives $\mathbf E S_\tau=0$, so exiting on the lower side has probability at most $(u+D_0)/(R+u+D_0)$. Surviving below $u$ for $t$ steps implies a lower exit first or $\tau>t$. These two bounds show the survival probability is $O((u+1)/(t+1)^{1/2})$ for $t\ge1$, and the zero-step version holds upon enlarging the constant. The argument is valid for the increments with either sign.

For (5), divide the steps into three contiguous pieces of comparable length. The first piece must survive forward from its prescribed start and the last piece must survive backwards from its prescribed end. The reversed last increments have the opposite sign and are independent of the first piece. Conditional on both pieces, the middle piece must attain a single prescribed displacement, with probability at most its maximum binomial point mass. Multiplying yields (5); finitely many very short lengths are covered by increasing the constant.

In particular $\Pr(\mathcal E_Y)\ll (N+1)^{-3/2}$. To prove the reverse bound, fix a word with the prescribed step counts, whose displacement is $d=h_1-h_0$, and cyclically start it at a maximum of its partial sums. Before wraparound the resulting partial sums are at most zero; after wraparound they are at most $d$. If the chosen maximum is the terminal index, the unchanged word itself has all sums at most $d$. At least one word in every rotation orbit thus has partial sums at most $\max(0,d)$. Since an orbit has at most $N$ members and all members have the same probability, at least $1/N$ of the endpoint words stay below $\max(h_0,h_1)\le h$. This gives
$$
\Pr(\mathcal E_Y)\asymp (N+1)^{-3/2}. \tag{6}
$$
No coprimality of the two *step counts*, no lattice assumptions on the two logarithms, and no zero-displacement assumption enter this rotation bound. It is the usual maximum-cut cyclic argument.

## 3. Enforcing the sum rather than a termwise cutoff

Let $M$ be the sum of the terms of a path (zero for the empty set). On $\mathcal E_Y$ the normalized sum $M/Y$ is at most $\sum_{t=0}^N \exp(H_t-h)$, counting all vertices, not just corners. We claim
$$
\mathbf E\left[1_{\mathcal E_Y}\sum_{t=0}^N e^{H_t-h}\right]\ll (N+1)^{-3/2}. \tag{7}
$$
For fixed time $t$ and a height $z\le h$ at distance in $[j,j+1)$ from the wall, condition on that particular height. Apply (5) to each of the two independent pieces by the walk Markov property, with respective endpoints $h_0,z$ and $z,h_1$. The probability of the joint event with $H_t=z$ is at most
$$
\frac{C(j+2)^2}{(t+1)^{3/2}(N-t+1)^{3/2}}.
$$
At a fixed time the heights lie on a progression with spacing $\alpha+\beta$, so there are $O_{p,q}(1)$ possibilities per strip. Multiplying the displayed bound by $e^{-j}$, summing over $j$, and then using
$$
\sum_{t=0}^N (t+1)^{-3/2}(N-t+1)^{-3/2}\ll(N+1)^{-3/2}
$$
proves (7). In particular the conditional mean of $M/Y$ on $\mathcal E_Y$ is bounded independently of $Y$.

An admissible representation of sum $\le X$ is termwise bounded by $X$. Its upper count follows from (4), (6), with $Y=X$. For the lower bound use $Y=X/D_1$, for a fixed $D_1$ large enough that Markov's inequality and (7) give $\Pr(M\le D_1Y\mid\mathcal E_Y)\ge1/2$. There are $\gg Y^\kappa/(\log Y)^{3/2}$ corresponding paths, by (4), (6). After excluding the empty set they give the lower bound in (1). This constant shift in the cutoff matters: a deterministic bound by the number of terms times the largest term would instead lose a factor on the logarithmic scale.

For (2), work in the rectangle with $Y=X$. The event of the specified endpoint and $0<M\le X$ has probability $\asymp(\log X)^{-3/2}$ by (1) and (4). All words in the event are equiprobable. In the independent unrestricted word, $K$ is the sum of consecutive east/south transition indicators with mean $(N-1)\theta(1-\theta)=L/(\alpha+\beta)+O(1)$. Split the indicators into the two parities of their starting positions, obtaining independent Bernoulli variables within each parity. The union bound and Hoeffding's inequality, then conditioning at cost $O(L^{3/2})$, give (2). The growth $K\asymp\log X$ concerns typical representations, not the number of terms needed in a shortest representation.

## 4. From a single collision to an exponential saving

Suppose that two unequal admissible exponent sets have the same positive sum. Encode them in a common fixed rectangle as above. Prepend one south step and append one east step to each word. The extra initial step simply descends from a higher starting height, and the final step introduces no additional east/south corner. Thus the two fixed words $U,V$ are distinct, have the same counts of east and south steps, begin with the same letter and end with the same letter, and have equal sums of their internal corner terms.

These are interchangeable blocks in any longer rectangular word. If a block begins at $(x_0,y_0)$ and has $b$ south steps, its internal corners are those of the block's own rectangle translated by $(x_0,y_0-b)$. Their weights are all multiplied by $p^{x_0}q^{y_0-b}$. The two vertices where the block meets its neighbors are unchanged, and because its first and last letters are unchanged, any corner involving one outside step is also unchanged. Replacing $U$ by $V$ therefore keeps the total sum and the endpoint exactly, in every context, with no further wall constraint needed for the replacement: the resulting corners are positive, with the same total.

Choose the lexicographically smaller of the two words as the allowed direction of replacement. Use $U$ to denote the larger one. A lexicographically least representation word for any $n\le X$, in the rectangle with $Y=X$, cannot contain $U$. Let $\ell=|U|$, $a_U=\#\mathrm{E}(U)$ and
$$
\pi=\theta^{a_U}(1-\theta)^{\ell-a_U}>0,\qquad
\delta=\frac{s}{4\ell}\big[-\log(1-\pi)\big]>0.
$$
Divide the independent word into four contiguous intervals of length $N/4+O(1)$. An endpoint word below the wall must survive forward in the first interval and backwards in the last. The second interval must avoid $U$ at its nonoverlapping length-$\ell$ blocks; this has probability $(1-\pi)^{\lfloor (N/4+O(1))/\ell\rfloor}$. Given all increments outside the third interval, the third has the endpoint point-mass bound $O(N^{-1/2})$. Multiplying by the independent first and last survival bounds $O(N^{-1/2})$ each gives a probability $O(N^{-3/2}X^{-\delta})$. Divide by $w_X$ to bound the number of canonical words. This proves (3) with the displayed explicit $\delta$; it is not claimed optimal.

Conversely, in an independent word, the number of appearances of $U$ at fixed disjoint blocks of length $\ell$ is a binomial variable with $\lfloor N/\ell\rfloor$ trials of success probability $\pi$. Except for probability $O(e^{-c_0N})$ it is at least $\pi\lfloor N/\ell\rfloor/2$, by the elementary binomial lower-tail bound. Conditioning on the prescribed endpoint and $0<M\le X$ loses a factor $O((\log X)^{3/2})$ only. Replacing any subset of those occurrences gives distinct words of exactly the same sum: the positions are disjoint, and the boundary-letter argument still applies to neighboring replacement blocks. Hence with probability $1-O(X^{-c'})$ the original word's sum has at least
$$
2^{\pi\lfloor N/\ell\rfloor/2}\ge X^\eta
$$
representations for all large $X$, for example $\eta=\pi s\log 2/(4\ell)$.

## 5. Relation to the original density problem

[Erdős and Lewin, *d-complete sequences of integers* (1996)](https://www.jstor.org/stable/2153618) asked for the density of nonrepresentable values outside the pair $\{2,3\}$; see [Erdős problem #1110](https://www.erdosproblems.com/1110). [Yu and Chen, *On a conjecture of Erdős and Lewin* (2022)](https://doi.org/10.1016/j.jnt.2021.09.018) obtained zero density for representable integers when $q>3$, or $q=3,p>6$, or $q=2,p>10$. Their publisher abstract was accessible; their full density proof was not available for a priority comparison. The numerical entropy exponents for three of the small pairs were already recognized as counting heuristics in [Bécart's notes on the $(7,2)$ certificate](https://github.com/Jrbecart-uo/erdos-1110-72/blob/main/README.md#6-remarks), which also describe positive lower density for $(7,2)$ and $(4,3)$.

The emphasis here is the matching $(\log X)^{-3/2}$ factor *under the actual sum cutoff*, and the strict drop in an upper bound for the distinct-value growth exponent as soon as any collision exists. Formula (1) itself gives zero density if $\kappa\le1$; it does not give positive density when $\kappa>1$. For reference $\kappa$ is strictly decreasing in each log base (its partial derivative in $\alpha$ is $-\log(1+\alpha/\beta)/\alpha^2$), and it is already below one at $(11,2),(7,3),(5,4)$. For a rational check of the numerical comparison, use $(2.397,0.693),(1.945,1.098),(1.609,1.386)$ as componentwise lower bounds on $(\alpha,\beta)$ in those rows. For $z=(x-1)/(x+1)$, the first 40 terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ approximate $\log x$ from below, with error at most $2z^{81}/(81(1-z^2))$ for $x>1$. The resulting upper bounds on $\kappa$ are $0.991,0.932,0.928$, respectively. This recovers the previously known zero-density ranges rather than adding them as new. The same counting problem is not the unrestricted multibase partition function of [Krenn, Ralaivaosaona and Wagner](https://doiserbia.nb.rs/img/doi/1452-8630/2015/1452-86301500018K.pdf), which allows comparable terms. The rotation argument is in the spirit of [Dvoretzky–Motzkin's cycle lemma](https://doi.org/10.1215/S0012-7094-47-01423-3), but the simple required version was proved above.

## 6. Finite collision witnesses and checks

The following equal sums are exact; each side is an exponent antichain:
$$
\begin{array}{c|r|r|r}
(p,q)&\text{terms on one side}&\text{terms on the other}&\text{total}\\\hline
(7,3)&27+3087+16807&19683+189+49&19921\\
(5,4)&256+320+400+3125&4096+5&4101\\
(9,2)&8+729&512+144+81&737\\
(5,3)&27+225+375+3125&2187+1215+225+125&3752
\end{array}
$$
For reproducibility, the equal-sum block words used to check the replacements are:
$$
\begin{array}{c|l|l}
(7,3)&\texttt{SSSSSSSESEEESSEESE}&\texttt{SESSSSSSESSSESEEEE}\\
(5,4)&\texttt{SSSESESESSEEESE}&\texttt{SESSSSSSESEEEEE}\\
(9,2)&\texttt{SSSSSSSESSSEEESE}&\texttt{SESSSSSESSSSESEE}\\
(5,3)&\texttt{SSSSSESEESESEESE}&\texttt{SESSESSSESSESEEE}
\end{array}
$$
The resulting $\delta$'s from §4 are approximately $1.15\cdot10^{-7},7.06\cdot10^{-7},1.15\cdot10^{-6},4.00\cdot10^{-7}$, respectively. These are examples of strict, not optimized, exponent losses. The small savings do not bridge $\kappa-1\approx0.0454$ or $0.0342$ for the last two rows.

As separate sanity checks, all 12,854 path words over rectangles $0\le A,B\le6$ were enumerated independently of the lists built by choosing and oppositely sorting the two exponent sets. They agree exactly. The four witness words were also decoded in all four pairs of neighboring letters and on a $3\times3$ set of coordinate translations, checking 144 contexts. The proof of (1)–(3) does not depend on finite enumeration.
