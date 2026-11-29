# A deterministic additive receiver for signed two-stage phase paths

A static one-bit mean with independent phase labels used at most twice can be rewritten exactly as a classical causal process of fresh, randomly gated XOR bits. The measurement is a binary quadratic sign times an affine endpoint indicator. When the process has two layers of random dependencies, **arbitrary** such signs and endpoints admit a deterministic fully polynomial additive scheme. This extends the affine-only receiver in [FactorTwoUseZeroModePrecision](FactorTwoUseZeroModePrecision.md). General interleaved two-use paths need not have the two-layer promise; neither ordinary BQP nor the four-use universal family is covered here.

## 1. Exact normal form for at most two occurrences

Use the Pauli path conventions of [FactorPauliActivityRank](FactorPauliActivityRank.md). At a fixed path let $h_j$ indicate an anticommuting occurrence and $y_j$ its choice of sine rather than cosine, so $y_j=0$ when $h_j=0$. After pushing fixed Cliffords into the axes, $h_j$ is an affine function of earlier sine bits. The endpoint Pauli support giving a nonzero stabilizer expectation is affine in all sine bits.

For a single occurrence of a uniform label, only $h_j=y_j=0$ survives averaging, which gives one. For two occurrences, the activity bits must agree; if both are zero the sine bits are zero and the weight is one. If both are one, the sine bits must agree and each common choice has mean $1/2$. These statements follow from the first and second uniform sine/cosine moments. Thus use one common bit $s_\ell$ per repeated label, in the order of its **first backward occurrence**. Its first activity $\ell_\ell(s_{<\ell})$ is affine in earlier common bits, since every occurrence preceding its first one is a singleton or has an earlier first occurrence. Generate
\[
                 s_\ell=b_\ell\,\ell_\ell(s_{<\ell}),\qquad
                        b_\ell\ \text{independent and fair}.
\]
At the endpoint impose the affine support condition, zero activities of singletons, and equality of activity at the two occurrences of every repeated label. This reconstructs all the correct absolute path weights, regardless of interleaving.

The residual Pauli phase is $i^{q(s)}$ for a mod-four quadratic with even cross coefficients. On paths which pass the endpoint conditions it is real, as every valid propagated Pauli is Hermitian and the final Pauli is $Z$-only. One may explicitly add the affine condition $q\bmod2=0$. On this condition $q/2\bmod2$ is a Boolean quadratic: the high bit of the sum of Boolean affine terms mod four is the sum of their individual high bits plus the pairwise products of their low bits, and already-even cross terms merely contribute an ordinary quadratic. A fixed constant phase obeys the same calculation. Hence the exact mean bias is
\[
             \mathbb E[(-1)^{Q(s)}\mathbf1[D s=e]]
 \tag{1}
\]
for a computable Boolean quadratic $Q$ and affine endpoint. This is a normal form; it is not an assertion that a general causal process is deterministically easy.

## 2. The two-layer additive theorem

Take $x$ to be uniform on $\mathbb F_2^n$ and put $y_j=b_j h_j(x)$ for arbitrary binary affine forms $h_j$, with the $b_j$ independent and fair. Given any quadratic $q(x,y)$ and affine endpoint $B x+C y=e$, approximate
\[
          \mathbb E_{x,b}\big[(-1)^{q(x,y)}\,
                                      \mathbf1[B x+C y=e]\big]
 \tag{2}
\]
to additive tolerance $\epsilon$. It suffices to use deterministic time
\[
         \operatorname{poly}(\text{input bit length},\log(1/\epsilon))\,
              O\!\left(\epsilon^{-\log 4/\log(8/7)}\right).
 \tag{3}
\]
This includes signed actual two-use paths in §1 for which some initial common bits have constant activation and every remaining activation depends only on those initial bits. Constant-zero initial bits can be omitted, leaving the first layer uniform. Arbitrary relative order of the two occurrences is allowed.

Fourier-expand the endpoint indicator exactly as
\[
 \mathbf1[Bx+Cy=e]=\mathbb E_z(-1)^{z\cdot(Bx+Cy+e)}
\]
over independent fair $z$. Let $P(x,u)$ be the resulting quadratic in $x$ and $u=(y,z)$. At each fixed $x$, the $z$ bits are always active and the $y$ bits with $h_j(x)=1$ are fair; the other $y$ bits are zero. Let $M$ be the alternating polar matrix of $P$ in the $u$ bits, which is independent of $x$. If the active set is $J$, the magnitude of the inner sign average is at most $2^{-\operatorname{rank}M[J,J]/2}$. Indeed squaring the average and shifting one copy by a uniform translation gives zero from translations outside the polar radical, and magnitude at most their complementary proportion $2^{-\operatorname{rank}}$.

## 3. Rank growth by one or two activation tests

At a node restrict $x$ to a nonempty affine domain $V$, with mass $m_V=2^{\dim V-n}$. Put in $A$ all always-active $z$ bits and the $y$ bits whose forms are identically one on $V$; discard the identically-zero ones at this node. The unresolved node's contribution has absolute value at most
\[
                        m_V\,2^{-R/2},\qquad
                   R=\operatorname{rank}M[A,A],
\tag{4}
\]
since adjoining active variables cannot lower the rank of a principal polar submatrix.

If an unknown bit $j$ would increase rank when adjoined, split $V$ on $h_j$. The one branch has mass half and rank goes up by at least two, because the matrices are alternating. If no singleton increases rank, look for two unknowns $j,k$ that together increase rank and whose simultaneous activation is feasible on $V$. Split on both forms. The branch where both are active has mass at least one quarter and raises rank at least two. Other branches cannot lower rank, so the sum of (4) over children in either kind of split is at most $7/8$ of the parent's bound.

If no such singleton or pair exists, **no feasible active set can increase the rank**. For each unknown $j$, the absence of singleton growth says its column into $A$ is in the image of $M[A,A]$. To see this, if not, the column pairs nontrivially with the radical of $M[A,A]$, giving a new two-dimensional alternating block in a basis making that radical explicit. Solve $M[A,A]t_j=M[A,j]$. Changing $u_A$ to $u'_A+\sum_j t_j y_j$ removes all mixed polar entries between $A$ and the unknowns. On the unknowns the residual alternating matrix has off-diagonal entries $M_{jk}+t_j^\top M[A,A]t_k$. A nonzero entry for a feasible simultaneous pair would grow the rank by two, contrary to the stopping condition. Thus every feasible subset has zero residual polar. This argument also works if $A$ is empty or the original named endpoint has redundant rows.

## 4. No-rank-growth leaves become affine implications

The linear change above preserves the product of uniform bits at every fixed feasible active set. After it, for any $x\in V$, the sign average factors as
\[
 \left(\mathbb E_{u'_A}(-1)^{P_A(x,u'_A)}\right)
 \prod_{j\ {\rm unknown}}
           \mathbf1[h_j(x)=0\ \text{or}\ \lambda_j(x)=0],
\tag{5}
\]
where $\lambda_j$ are affine forms and $P_A$ is the residual quadratic on the known variables. Terms involving two unknowns can be dropped because their residual cross coefficient is zero whenever they can both be active. The contribution of an individual active unknown is the mean of $(-1)^{\lambda_j(x)y_j}$, which proves (5).

Now if the violating pair $h_j=\lambda_j=1$ of an implication is feasible on $V$, split on both forms and discard that branch, whose true contribution is zero. Its mass was at least one quarter. If the whole node violates the clause, close it with value zero without another branch. The already computed $P_A$ and individual forms remain valid after restricting further; $R$ in (4) stays fixed for this implication phase. Repeat. If no violating pair is feasible, the implications are identically satisfied; the contribution is exactly the mass times one uniform Boolean quadratic Gauss average over the free coordinates of $V$ and $u'_A$. It is computable by binary elimination: a nonzero mixed term $a b$ can be summed over $a,b$, leaving the multiplier $2(-1)^{\ell_a\ell_b}$ in the unnormalized sum, with at most quadratic new phase. An affine residual is immediate. All arithmetic is dyadic.

Stop any branch after $D$ nontrivial splits of either kind and sum just the exactly closed nodes. At every earlier split the total potential (4) over unfinished children is multiplied by at most $7/8$ (at most $3/4$ for the implication phase). Thus the difference between this signed sum and (2) is at most $(7/8)^D$ by the triangle inequality. Choose the least $D$ with $7^D\le\epsilon\,8^D$. The branch factor is at most four, all local tests are Gaussian elimination or polynomially many rank calculations, and this gives (3). No positivity of the signed contribution is assumed.

A solution for arbitrarily many causal layers would require new control: after hidden generated bits become the inputs of the next layer, conditional affine events need not have the uniform half/quarter masses used above. This result also does not apply to four-use static BQP via the *two*-use normal form. It makes precise a deterministic additive bridge for a restriction, not a general classical simulation.

For related exact quadratic contraction, see [Classical simulation of quantum circuits by half Gauss sums](https://arxiv.org/abs/1812.00224). The result here uses Gauss elimination inside a rank-sensitive additive recursion for a nonuniform gated distribution, not Gaussian evaluation alone.

Run `python3 verify_factor_two_use_quadratic_additive.py` for exact interleaving and contracted-polar replay checks.
