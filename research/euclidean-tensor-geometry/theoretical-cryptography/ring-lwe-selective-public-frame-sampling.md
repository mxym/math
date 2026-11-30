# Exact public split-frame sampling in a constant expected number of cyclotomic rounds

Generating a fresh invertible public matrix by rejecting the whole matrix can repeat work on every residue component because a single component failed. The standard local rank probabilities do not require this global rejection. An exact selective sampler, without a supplied factorization, retains the already valid components and redraws a single, implicitly represented remaining ideal. Over **every** full cyclotomic residue ring $R/qR$, its expected number of matrix-proposal rounds is bounded by an absolute constant, including composite $q$, arbitrary conductor and arbitrary matrix dimensions. The returned distribution is uniform given any supplied split prefix. A bounded-time version is still *exact conditional on returning*.

This is a known-forward public generation step, not a modification of samples paired with supplied noisy responses or an algorithm for any decision/search oracle.

## 1. Result

Let $A$ be a nonzero finite commutative ring with identity, given by a presentation of its additive finite abelian group and multiplication in those coordinates. In particular $A=R/qR$ is specified by the absolute basis and multiplication of a supplied number order, and binary-encoded $q\ge2$. Dimension parameters are counted by the size of the output. Let $d\ge r\ge k\ge0$, and give a $d\times k$ matrix $B$ over $A$ that is a split column frame: there is $L$ with $LB=I_k$. An empty prefix is allowed. A completion is a $d\times(r-k)$ matrix $C$ for which $[B\mid C]$ is split column rank $r$.

There is a Las Vegas classical polynomial-bit algorithm drawing the exact uniform completion. It needs no factors, residue fields or primitive idempotents supplied. If splitness of $B$ is not promised, it is first tested by integer additive linear equations (one can solve $LB=I_k$ directly) and there is no completion when that test fails. In particular $k=0,r=d$ samples exactly uniform $\mathrm{GL}_d(A)$; $k=0,r<d$ samples the exact conditional full column-rank law without sampling extraneous columns. For $k=r$, return the empty completion deterministically.

For the bounds write $A=\prod_j A_j$ as a product of finite local rings **only in the proof**, let $Q_j$ be the cardinality of the residue field of $A_j$, and set
\[
 p_j=\prod_{i=k}^{r-1}(1-Q_j^{i-d}),\qquad a_j=1-p_j .
\]
For $r>k$ the number $T$ of proposal rounds has the exact law
\[
                   \Pr[T\le t]=\prod_j (1-a_j^t),\qquad t\ge1.       \tag{1}
\]
Consequently $\mathbb E T=O(1+\log(1+\log_2|A|))$ for any finite commutative $A$. If $R=\mathbb Z[\zeta_m]$ is the full ring of integers of a cyclotomic field, then
\[
   \Pr[T>t]\le 2(23/32)^{t-3}\quad(t\ge3), \qquad
   \mathbb E T\le 3+\frac{2}{1-23/32}<11 .                         \tag{2}
\]
These are round and arithmetic-preprocessing bounds, not a blanket wall-clock comparison to all specialized samplers.

The sampler can use at most the following **expected** number of fair bits:
\[
         d(r-k)\sum_j\frac{\log_2|A_j|}{p_j}+2\mathbb E T.
\tag{3}
\]
Its bit time is polynomial in the public input and $P$ if capped with failure probability $\le2^{-P}$; this cutoff preserves the exact uniform law conditioned on success. The output bound (3) is for the uncapped algorithm. Bounds (1)–(3) are analytical: the algorithm never enumerates the factors $A_j$.

## 2. Computing the accept-and-retain mask

A needed basic operation is the idempotent support of an element $x$ in an idempotent component $eA$. Put $h=\lceil\log_2|A|\rceil+1$. The ideals $(x^j)$ stabilize by $h$, so $x^h=c x^{2h}$ for some $c\in eA$. Solve this **additively linear** equation in $c$ in the supplied coordinates. With $f_x=c x^h$, the relation gives $f_x^2=f_x$ and $f_x x^h=x^h$; $x$ is a unit on $f_xA$ and nilpotent on $(e-f_x)A$. Therefore $f_x$ is $1$ in just the local factors where $x$ is a unit and $0$ in the others. This uses the same elementary power-support primitive as the repository's [modular relative trace preprocessing](https://github.com/mxym/math/blob/3f2a7298a13e9dcd4388d08247f39c3e7884eada/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-local-free-relative-trace.md); the sampling and round theorem are different.

On the current component $eA$, given a $d\times r$ candidate $M$, let $N=\operatorname{coker}(M^T)$ as an $eA$-module and $J=\operatorname{Ann}_{eA}N$. Its additive subgroup is computable via integer linear equations: an $x\in eA$ is in $J$ exactly when every $x$ times a standard coordinate vector of $(eA)^r$ is in the additive image of $M^T$. Compute the image using additive generators of $(eA)^d$, and take the simultaneous preimages using integer normal forms. If $x_1,\ldots,x_u$ generate $J$ additively, form their support idempotents and take the union
\[
                       f=e-\prod_{\ell=1}^u(e-f_{x_\ell}).
\]
In a local factor $N_j=0$ iff its annihilator is the entire ring; if the annihilator is the entire ring, some additive generator is a unit since the nonunits form the maximal ideal. Thus $f$ is exactly the mask where $M$ is split column rank $r$. This avoids enumerating the minors of a rectangular matrix. If the candidate is square, it is equivalent to take the support of its determinant by [division-free determinant arithmetic](https://doi.org/10.1016/0020-0190(84)90018-8). Smith/Hermite normal forms [in polynomial bit time](https://doi.org/10.1137/0208040) run on bounded representatives: $eA$ itself is the additive image of multiplication by $e$ in the supplied finite group.

Initially $e=1$ and the output part $C=0$. In one round draw a fresh uniform $d\times(r-k)$ block $D$ over $eA$. Compute $f$ for the candidate $[eB\mid D]$. Keep $fD$ by adding it to $C$, and replace $e$ by $e-f$. Ignore the previously accepted components when drawing the next block. Repeated powers of different elements or support-union operations can expose coarser public idempotents, but the algorithm does not take a complete prime(-ideal) factorization as input or perform one as a subroutine.

## 3. Exact law, stopping thresholds and fair bits

A uniform block over $eA$ has independent uniform projections in precisely its active local factors. In any active local factor $A_j$, the prefix is full rank over its residue field, and its next column avoids the span of $i$ preceding independent columns with probability $1-Q_j^{i-d}$. A unit minor in the residue field lifts to a unit minor of $A_j$, so the rank test depends only on that residue. This proves the success probability $p_j$; conditioned on success the **whole local block**, including all nilpotent digits, is uniform over the allowable completions.

One can realize the proof by preassigning independent sequences of uniform candidate blocks per local factor. The algorithm then uses the next available candidate on each active factor, and stops at the maximum of the independent first-success indices $T_j$. This has law (1). Each accepted block is independent of its own $T_j$ (rejection at earlier trials multiplies every success value by the same factor). Across factors these pairs are independent. This proves exact uniformity and, more strongly, independence of the output from the **sequence of masks**, or equivalently the exposed partition by first-success round. No independence from the values of any revealed successful candidates is claimed. For $r>k$,
\[
       p_j\ge\prod_{i\ge1}(1-2^{-i})
            \ge (1/2)(3/4)(1-\textstyle\sum_{i\ge3}2^{-i})
            =9/32 ,
       \qquad a_j\le \frac{1}{Q_j-1}.
\tag{4}
\]
The second bound follows by a union bound on the factor deficits. With at most $\log_2|A|$ nonzero local factors, (1) and (4) yield the stated general expected round bound and an exponential tail after a logarithmic start.

For the fair-bit statement, use a Smith description of the additive group of $eA$ and sample the whole block by a **single uniform integer** in a range of size $N_e=|eA|^{d(r-k)}$, decoded by mixed radix. The [fast dice roller](https://arxiv.org/abs/1304.1916) takes at most $\log_2 N_e+2$ expected bits. Since $\log_2|eA|=\sum_{j\ {\rm active}}\log_2|A_j|$, summing its expected additive cost over the geometric lifetimes gives (3). The coin source is independent of all predeclared labels or Gaussian draws; neither is an input to this procedure.

For a worst-case time cap of failure budget $2^{-P}$, choose a round cap $t_*$ from (1)–(2) with outer failure $\le2^{-P-1}$, using the generic upper bound when the cyclotomic promise is absent. Each integer draw can be capped at $\lceil\log_2 N_e\rceil+P+\lceil\log_2(t_*+1)\rceil+2$ bits: the unresolved mass after $b$ bits is $(2^b\bmod N_e)/2^b$, which is $<N_e2^{-b}$. At each terminating depth accepted residues are equiprobable, so the bit count given termination is independent of the drawn value. Conditionally on the active mask, internal draw times can therefore be generated as ancillary variables independent of the proposed block. The allowed caps depend only on the mask and the round number, not on candidate values. The event of not being capped is then a function of the first-success indices and those ancillary draw times; conditional on that event the accepted blocks are still exactly uniform. This argument allows an explicit failure symbol; a fallback output on failures changes the law by at most the failure budget.

For an additional coupling interpretation, start from one given **fresh uniform candidate** over the whole ring, independent of any forward response that will later be generated. Use it as the first-round block. Each local component that already succeeds is kept **exactly**, and each that fails necessarily must be changed in any successful completion. Thus this exact conditional-law coupling attains the minimum number of changed components pointwise, not merely in expectation. It also attains the minimum probability of changing the full proposal, $1-\prod_j p_j=\operatorname{TV}(U_{\rm all},U_{\rm completion})$. This is a local-component metric, not a statement about number of changed coefficient entries. A product of $t$ copies of $\mathbb F_2$ with $r=d$ and $k=d-1$ gives $\Pr[T\le s]=(1-2^{-s})^t$ for this mechanism, so the generic logarithmic round dependence cannot simply be dropped for arbitrary rings. This is not a lower bound on all samplers given an explicit product decomposition.

## 4. Why the cyclotomic bound is constant

For each rational prime $p\mid q$, remove its full part from the conductor index $m$: $M_p=m/p^{v_p(m)}$. Write $f_p=\operatorname{ord}_{M_p}(p)$, with $f_p=1$ when $M_p=1$, and $Q_p=p^{f_p}$. There are $d_p=\varphi(M_p)/f_p$ local factors above $p$, each with residue cardinality $Q_p$. One can see this directly by reducing the cyclotomic polynomial modulo $p$: its square-free factors are the Frobenius orbits of primitive $M_p$-th roots, with repeated multiplicity from the omitted $p$-part. Only the distinct factors matter here, including when $q$ has prime-power factors. In particular
\[
            M_p\mid Q_p-1,\qquad d_p\le (Q_p-1)/f_p .
\]
This fits the prior [cyclotomic unit-density calculation](ring-lwe-cyclotomic-unit-density.md); unlike global rejection, we need summability of the **cube of local failures**, not of local failures themselves. Using (4) gives
\[
 \sum_j a_j^3
    \le \sum_{p\mid q}\frac{d_p}{(Q_p-1)^3}
    \le \sum_{p\mid q}\frac{1}{f_p(Q_p-1)^2}
    \le \sum_{\nu\ge1}\nu^{-2}
    \le 2 .
\]
Since $a_j\le23/32$, the bound $\Pr[T>t]\le\sum_j a_j^t$ now yields (2). This proof applies at all cyclotomic indices; the algorithm had no need to find $f_p,d_p$ or even $p$. It is a real proposal-count improvement: for fixed conductor the worst ordinary unit-rejection expectation over moduli of bit length at most $b$ already grows on the order of $\log b$ (the fixed-conductor Mertens calculation in the linked note), and square-matrix rejection success is no larger than unit success. It is not a claim that the additional per-round rank/ideal operations always save wall-clock time.

## 5. Source interfaces and limits

* For a **fresh** primitive first column and an invertible completion in [Boudgoust–Jeudy–Roux-Langlois–Wen, Lemma 14 (ePrint 2021/265)](https://eprint.iacr.org/2021/265.pdf) or [journal Lemma 3.1](https://cjeudy.github.io/assets/pub/BJRW22_Hardness_MLWE_with_Short_Distributions.pdf), the classical conditioned draws and completions are no longer predicated on large residue fields to make rejection fast. The source's *separate* comparison from a primitive column to an unconditioned uniform one still has its actual TV gap; it is not reduced by a faster exact conditioned sampler. All subsequent response/decision assumptions remain intact.
* In the repository's [conditional public-image regeneration](ring-lwe-public-image-compression-regeneration.md), the fresh independent uniform invertible presentation on the systematic chart can be generated with the same exact law, replacing whole-matrix rejection. No paired noisy rows are changed. This result does not supply a means to refresh CRT components of a matrix after a response is paired with the original public matrix.
* The local count is standard and present in the journal appendix, and the algebraic operations are elementary finite-ring and integer-linear techniques. The scope claimed here is their combination giving exact **selective** uniform completion and a conductor-, modulus- and rank-uniform constant expected round bound. The finite checker verifies toy Artinian, stopping-time and arithmetic identities, not an oracle implementation. No actual system, secret-recovery procedure, feasibility claim for general Ring-LWE, or conclusion about a quantum outer step is involved.
