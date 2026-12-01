# Distinct-product admissible sets of positive upper logarithmic density admit an additive certificate off a null set

**Research note with an independent technical check of the structural argument. Not externally peer reviewed.** Let $A\subseteq\mathbb N$ be admissible in the distinct-factor sense of [Erdős #786](https://www.erdosproblems.com/786): if two finite subsets of $A$ have equal products, they have equal cardinalities. Empty subsets are allowed, as usual, so $1\notin A$. For $A\subseteq\mathbb N$ define
$
\overline d_{\log}^{\,B}(A)=
\limsup_{L\to\infty}\ \sup_{Y\ge1}\ \frac1L
\sum_{\substack{Y<n\le Ye^L\\n\in A}}\frac1n .
$
This long multiplicative interval quantity is at least the ordinary upper logarithmic density. An upper natural density is $\overline d(A)=\limsup_{X\to\infty}|A\cap[1,X]|/X$.

**Theorem.** If $\overline d_{\log}^{\,B}(A)>0$, there is a single completely additive $f:\mathbb N\to\mathbb Q$ such that
$
\overline d(A\setminus\{n:f(n)=1\})=0,
\qquad
\sum_{p:\ f(p)\ne0}\frac1p<\infty .
\tag{1}
$
Consequently $\overline d_{\log}^{\,B}(A)<1/e$ for every admissible $A$, including those with zero such density, and $1/e$ is the sharp supremum. Under the assumption of positive upper logarithmic interval density one also has $\overline d(A)<1/e$, even when natural density does not exist. In particular the sharp supremum of existing natural densities of distinct-factor admissible sets is $1/e$. This argument does not bound $\overline d(A)$ when the displayed logarithmic interval density is zero, and does not give a finite-$N$ extremal bound.

## 1. Literature and precise scope

[Erdős, *A survey of problems in combinatorial number theory* (1980), p. 114](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=26), explicitly writes products over subsets and reports that Ruzsa obtained a strict $1/e$ upper density bound. The cited survey does not give a proof or a proof reference. Here the sharp bound for the logarithmic density and for existing natural densities is proved with a stronger structural conclusion in the range above; there is no claim of a new extremal constant against the reported Ruzsa result, or of reproving his stated unrestricted upper natural density. [Li, *A negative answer to Erdős Problem #786*, arXiv:2609.37471 (2026)](https://arxiv.org/html/2609.37471v1) proves upper logarithmic density at most $1/2$, an absolute gap from 1 in the finite cardinality setting, and gives the fresh-pair lifting lemma used below. [Gessel's earlier distinct-factor note](https://gist.github.com/declangessel/f807fd0a11bea766cd1d2e7ae717b7a3) also uses infinitely recurrent prime ratios. The known $1/e$ bound for fixed completely additive nonzero-level sets and the matching prime-block examples are credited to [Erdős, Ruzsa and Sárközy (1973), Theorems 2–4 and p. 2 after Theorem 4](https://doi.org/10.4064/aa-24-1-1-9), and to the Selfridge construction as noted by Li. We give a short direct atom calculation suitable for the summable prime support established here.

## 2. Recurrent ratios and local one-coset behavior

Regard the group of positive rationals as multiplicative. Set
$
\mathcal R=\{q\in\mathbb Q_{>0}^{\times}\setminus\{1\}:
\text{ infinitely many }x\in A\text{ have }qx\in A\},
\quad G=\langle\mathcal R\rangle,\quad
\Gamma=\mathbb Q_{>0}^{\times}/G.
$
Write $[x]$ additively for the class in the countable discrete abelian group $\Gamma$. The inverse of a recurrent ratio is recurrent. For finite disjoint $U,V\subset A$, if $\prod U/\prod V\in G$, then $|U|=|V|$. Indeed, write the ratio as a product of finitely many (possibly repeated) recurrent ratios $q_i$. For each $q_i$ select a pair $x_i,y_i=q_i x_i$ in $A$, avoiding $U\cup V$ and all past endpoints. Each finite forbidden set excludes finitely many candidates since for each forbidden value either $x_i$ equals it or $y_i$ equals it in at most one way each. The resulting equality $(\prod U)\prod_i x_i=(\prod V)\prod_i y_i$ uses distinct factors on each side and adds the same number of factors. This is the infinite recurrence form of Li's lifting argument. Empty products cause no exception.

Fix a finite set of primes $P$, let $\mathcal S_P$ be the integers supported on $P$ (including 1), and let $\kappa_P=\prod_{p\in P}(1-1/p)$. Every integer is uniquely $sm$ with $s\in\mathcal S_P$ and $m$ coprime to the primes in $P$. Fix a finite cutoff $B$ on $s$. For each pair $s,s'\le B$ in $\mathcal S_P$ with $[s]\ne[s']$, there are only finitely many $m$ with both $sm,s'm\in A$; otherwise $s'/s\in\mathcal R$. There are only finitely many such pairs. Except at a finite set of $m$, all $s\in\mathcal S_P\cap[1,B]$ with $sm\in A$ thus have one common class in $\Gamma$ (allowed to depend on $m$).

## 3. Logarithmic packing forces a large convolution atom

Let $V_p$, $p\in P$, be independent with $\Pr(V_p=j)=(1-1/p)p^{-j}$ for $j\ge0$, and let $\nu_P$ be the distribution on $\Gamma$ of $\sum_{p\in P} V_p[p]$. Thus for any $\gamma\in\Gamma$,
$
\nu_P(\gamma)=\kappa_P\sum_{\substack{s\in\mathcal S_P\\ [s]=\gamma}}\frac1s .
$
Denote its largest atom by $M_P=\sup_\gamma\nu_P(\gamma)$. We prove $\overline d_{\log}^{\,B}(A)\le M_P$ for **every finite** $P$ independently.

For $Y<n\le Ye^L$ and $n=sm$ with $s\le B$, we have $Y/B<m\le Ye^L$. At each nonexceptional $m$ the total over the $s$'s in the window of the weight $1/(sm)$ is at most $M_P/(\kappa_P m)$, by §2. The exceptional $m$'s with $s\le B$ add a fixed $O_{P,B,A}(1)$, uniformly over $Y,L$. For a fixed $P$,
$
\sum_{\substack{u<m\le v\\m\text{ coprime to }P}}\frac1m
=\kappa_P\log(v/u)+O_P(1)\qquad(1\le u\le v),
$
by finite inclusion–exclusion and the harmonic sum estimate. If $Y/B<1$, substitute lower bound 1 and include $m=1$ separately. In either case the contribution with $s\le B$ is at most $M_P(L+\log B)+O_{P,B,A}(1)$. For the tail $s>B$, dropping the condition $sm\in A$ and coprimality gives at most
$
\sum_{\substack{s\in\mathcal S_P\\s>B}}\frac1s
\sum_{Y/s<m\le Ye^L/s}\frac1m
\ \le\ (L+O(1))\sum_{\substack{s\in\mathcal S_P\\s>B}}\frac1s .
$
The inner bound is uniform in all $Y/s>0$: if $Y/s<1$, its upper endpoint is at most $e^L$; otherwise the ordinary harmonic interval estimate applies. Divide by $L$, take $\limsup_{L\to\infty}\sup_{Y\ge1}$, and finally $B\to\infty$ with $P$ fixed. The series over $\mathcal S_P$ sums to $1/\kappa_P$, so the tail vanishes. This proves the claim. It is important that the weighting here is harmonic; the corresponding natural-count statement with the same $M_P$ does not follow by this argument.

## 4. A compact dual forces a finite subgroup of typical labels

Write $\delta=\overline d_{\log}^{\,B}(A)>0$. Let $K=\widehat\Gamma$ be the compact abelian character group with normalized Haar measure. For any finite $P$, collision probability is bounded below by $M_P^2\ge\delta^2$, and character orthogonality gives
$
\delta^2\ \le\ \sum_{\gamma\in\Gamma}\nu_P(\gamma)^2
=\int_K\prod_{p\in P}
\left|\frac{1-1/p}{1-\chi([p])/p}\right|^2\,d\chi .
\tag{2}
$
For example the identity follows by integrating $\chi(Z-Z')$ for independent $Z,Z'$ with law $\nu_P$ and using Fubini. The individual factors are in $[0,1]$; their negative logarithms are
$
\log\!\left(1+\frac{2p}{(p-1)^2}(1-\operatorname{Re}\chi([p]))\right)
\asymp \frac{1-\operatorname{Re}\chi([p])}{p}
$
with absolute constants, since the logarithm argument increment is uniformly bounded. Exhaust the primes and use bounded convergence in (2). The infinite product is positive precisely on the set
$
\mathcal U=\{\chi\in K:F(\chi)<\infty\},\qquad
F(\chi)=\sum_p\frac{|1-\chi([p])|^2}{p},
$
which therefore has Haar measure at least $\delta^2$.

The set $\mathcal U$ is a subgroup because $\sqrt{F}$ is subadditive under multiplication of characters by the $\ell^2$ triangle inequality, and $F(\chi^{-1})=F(\chi)$. All level sets of $F$ are Borel, by increasing continuous partial sums. For some finite constant $M$, the set $E_M=\{\chi:F(\chi)\le M\}$ has positive Haar measure. By the compact-group Steinhaus lemma $E_M E_M^{-1}$ contains an identity neighborhood $W$; this follows, for example, from continuity at the identity of the convolution $1_{E_M}*1_{E_M^{-1}}$, whose value there is the positive measure of $E_M$. Every $\chi\in W$ satisfies $\sqrt{F(\chi)}\le2\sqrt M$. In particular $\mathcal U$ is an open subgroup; being an open subgroup it is also closed, hence compact. Cover $\mathcal U$ by finitely many translates $\chi_iW$ with $\chi_i\in\mathcal U$. Subadditivity and the finite values $F(\chi_i)$ show that $F$ is bounded on $\mathcal U$.

Let $H=\{\gamma\in\Gamma:\chi(\gamma)=1\ \forall\chi\in\mathcal U\}$. It is finite: $K/\mathcal U$ is a finite group, and $H$ injects by evaluation into its finite dual, because characters in $K$ separate points of $\Gamma$. Equivalently use the annihilator duality for discrete/compact abelian groups. Integrate the bounded $F$ over normalized Haar on $\mathcal U$; orthogonality and monotone convergence give
$
\int_{\mathcal U}F(\chi)\,d\chi
=2\sum_{p:\,[p]\notin H}\frac1p<\infty .
\tag{3}
$
Indeed, the individual character $\chi\mapsto\chi([p])$ on $\mathcal U$ is identically 1 exactly when $[p]\in H$, otherwise it has integral zero. This argument uses no size or real embedding assumptions on $\Gamma$; the finite torsion part is allowed and is essential to the concentration statement.

## 5. Remove finite fibers and lift to a completely additive level

Given $\epsilon>0$, choose $z$ so that the tail of (3) over $p>z$ is $<\epsilon/2$. Choose $J$ such that $\sum_{p\le z,\,[p]\notin H}p^{-J}<\epsilon/2$. For every $X$, the number of $n\le X$ divisible by a $p>z$ with $[p]\notin H$, or by a $p^J$ for any of the indicated finitely many $p\le z$, is at most $\epsilon X$, by the union bound and $\lfloor X/q\rfloor\le X/q$. For every other $n$, the class $[n]\in\Gamma$ is in a **finite** set: the prime contributions outside $H$ are sums over the finitely many small $p\notin H$ with valuations $<J$, and all other contributions are in the finite group $H$. In this finite set of classes, those having only finitely many $A$-representatives contribute a finite number of $A$-elements. As $\epsilon$ is arbitrary, it follows that all but a set of $A$-elements of upper natural density zero lie in $\Gamma$-classes meeting $A$ infinitely many times.

Let $\mathcal C$ be the set of such infinite-fiber classes. It is nonempty under our positive-density hypothesis: otherwise §5's finite-fiber estimate would imply zero upper natural density, which implies zero upper logarithmic interval density by the uniform partial-summation argument in §6. In the rational vector space $V=\Gamma\otimes_{\mathbb Z}\mathbb Q$, put $v_\gamma=\gamma\otimes1$. Every finite rational relation $\sum_{\gamma\in \mathcal C} c_\gamma v_\gamma=0$ has $\sum_\gamma c_\gamma=0$. To see this, clear denominators to coefficients $k_\gamma\in\mathbb Z$; the sum $\sum k_\gamma\gamma$ is torsion in $\Gamma$, since the kernel of $\Gamma\to\Gamma\otimes\mathbb Q$ is its torsion subgroup. Multiply by its finite order $m$ to get an exact relation. For each positive coefficient $mk_\gamma$ pick that many distinct elements of $A$ from its infinite fiber for a set $U$, and likewise for negative coefficients put their magnitudes in a set $V'$. The sets are disjoint, and the ratio of their products lies in $G$. The lifting conclusion of §2 gives $|U|=|V'|$, i.e. $\sum k_\gamma=0$. Thus a rational linear functional $v_\gamma\mapsto1$ is well defined on their span, and can be extended linearly to the whole space (for instance extend a vector space basis). Its value at $[n]\otimes1$ defines $f(n)$. It is fixed, rational-valued and completely additive. It equals 1 on all infinite-fiber $A$-classes, and $f(p)=0$ whenever $[p]\in H$, since finite torsion is killed in $V$. Equations (1) follow.

## 6. Sharp density bound, and why the statement is scoped

For any fixed completely additive $f$ with $\sum_{p:f(p)\ne0}1/p<\infty$, its distribution under uniform integers $n\le X$ converges in total variation to the law of $Z=\sum_p f(p)V_p$, with the independent geometric variables of §3. For finitely many $p$, this follows by truncating each valuation, counting by CRT, and bounding the tail by $p^{-j}$; for the other active primes, the discarded probability is at most their reciprocal sum both for uniform integers and in the model. Thus a level density exists.

Here is a short strict $1/e$ bound for the nonzero level 1 in this model. Each $V_p$ is a sum $\sum_{k\ge1}kN_{p,k}$ with independent Poisson marks of rates $p^{-k}/k$, because the probability generating function is $(1-1/p)/(1-z/p)=\exp(\sum_{k\ge1}(z^k-1)/(kp^k))$. Total mark rate over active primes is finite. Write $Z=U-W$ as independent strictly positive-jump compound Poisson sums $U,W$, allowing zero rates. If $U$ has nonzero rate $\lambda$, condition on an independent infinite sequence of its iid positive jumps. For each $x>0$ at most one positive jump count can have partial sum $x$. Each Poisson count atom for $j\ge1$ is at most $1/e$, with equality only at $j=1,\lambda=1$: maximizing at $\lambda=j$ gives $e^{-j}j^j/j!$, strictly decreasing as a function of integer $j$. Equality $\Pr(U=x)=1/e$ would require the first jump to be $x$ almost surely. Yet any active positive prime mark gives both $f(p)$ and $2f(p)$ with positive rates, so the first jump is not almost surely any singleton. Therefore $\Pr(U=x)<1/e$ for all $x>0$, also trivially when the positive rate is zero. Condition on $W$ with target $1+W>0$: $\Pr(Z=1)<1/e$. The approximation in (1) then gives $\overline d(A)<1/e$ in its asserted scope. A set of upper natural density zero has zero upper logarithmic interval density, by summation by parts uniformly in the initial $Y$: beyond a fixed $X_0$ its count is at most $\epsilon X$, giving harmonic weight at most $\epsilon(L+1)+O(\log X_0)$. Likewise an existing natural density agrees with this upper logarithmic interval density. This proves the strict bound for the log quantity for all admissible sets. The sharpness is Selfridge's: choose finite blocks of increasingly large primes $P$ with $\sum_{p\in P}1/p\to1$, and take $A=\{n:\sum_{p\in P}v_p(n)=1\}$. Its density is $(\prod_{p\in P}(1-1/p))\sum_{p\in P}1/p\to e^{-1}$. Every such set already has a complete additive certificate.

The deletion in (1) cannot generally be omitted. Take $\{2,4\}\cup\{n:2\nmid n,\ v_3(n)=1\}$, with density $1/9$. In an equal-product identity $v_3$ counts the core factors, and $v_2$ uniquely identifies the chosen subset of $\{2,4\}$ because the respective valuations are 1 and 2. Hence the set is admissible; it cannot lie wholly on one completely additive level 1, because $f(4)=2f(2)$. Also positive upper natural density does not imply positive ordinary upper logarithmic density: intersect $\{n:v_2(n)=1\}$ with half-intervals $(N_j/2,N_j]$ for sufficiently sparse $N_j$. To see that even $\overline d_{\log}^{\,B}$ can be zero, choose $N_j=2^{2^j}$, so block positions in log scale have consecutive gaps tending to infinity, while each block has bounded (at most $\log 2+O(1/N_j)$) harmonic weight. In any long log interval only $o(L)$ such fixed-width blocks occur uniformly in its position: exclude finitely many initial blocks, then their spacings exceed any fixed constant. Upper natural density along $N_j$ is at least $1/8+o(1)$. This is an example showing the hypothesis does not follow from the upper natural density, not a counterexample to the density bound or representation in the unproved generality.

## 7. Exact finite consistency checks (not used for the theorem)

For 144 finite fixtures on $\mathbb F_2^d$, $1\le d\le6$, aggregate the geometric laws by parity: the even and odd numerators at prime $p$ over denominator $p+1$ are $p$ and 1. Compare integer convolution collision sum with the exact Walsh-character square sum multiplied by $2^{-d}$; all agree. The finite-subset property of the example with exceptional factors 2 and 4 was checked for all cutoffs $N\le100$, over 131,007 subsets across cutoffs, by exact product equality and cardinality. These checks illustrate (2) and the need for the null-set qualification; the countable-group and all-$N$ statements are proved independently above.
