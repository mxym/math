# Accounting for the other Schmidt directions in a conditional product test

**Yongxian Zhang** · AI-assisted research draft. We keep the signed weight difference in the [conditional cubic estimate](conditional-cubic.md) and estimate the two orientations together. The resulting charge on other rows can be summed exactly over the deleted directions.

## 1. Notation and result

In Schmidt bases let $\psi=\sum_i\sqrt{u_i}|ii\rangle$ be a unit vector, $P=I-\psi\psi^*$ and $Y=PWP$ with $W$ block positive. Padding by zero rows or columns is allowed. Define
$$
 d_j^2=\sum_{a,l\ne j}|Y_{ja,lj}|^2,\qquad
 Q_{ji}=\sum_{l\ne i,j}\left(|Y_{ij,jl}|^2+|Y_{ji,lj}|^2\right),\qquad
 N_i=\sum_{j\ne i}u_j Q_{ji}.
$$
The two indices in the first sum each avoid $j$. For fixed $j$, the two sums inside $Q_{ji}$ are the squared entries in one column and one row, respectively, of the matrix defining $d_j$, excluding the intersection. Hermiticity was used for the column. Thus
$$
 \sum_i N_i\le 2\sum_j u_j d_j^2 .\tag{1}
$$

Fix $i$ with $0<h=u_i<1$. Use the [reciprocal scale decomposition](hyperplane-sharp.md#2-compression-to-the-hyperplane), with this index placed first. On the remaining local spaces the normalized Schmidt vector is $e=\sum_{j\ne i}\sqrt{v_j}|jj\rangle$ with $v_j=u_j/(1-h)$. Put $P_e=I-ee^*$, $Z'=P_e ZP_e$ and write $E,F$ for the two cross blocks into the spaces spanned by $|ia\rangle,|ai\rangle$ respectively, $a\ne i$. Set
$$
 b_0=\mathrm{Tr}\,Z',\quad b=\sum_{a\ne i}Y_{ia,ia},\quad
 a=\sum_{l\ne i}Y_{li,li},\quad L=a+b,\quad w=|b-a|.
$$
Let $m<1$ be any upper bound on the $v_j$ and define
$$
 C=15/7,\qquad u=\min(m,1/2),\qquad
 C_1=C+\frac{u}{1-u},\qquad C_2=\frac{(C-1/2)m}{1-u}.
$$

**Proposition 1.** The conditional cross terms obey
$$
 \boxed{\quad \|EP_e\|_{\rm F}^2+\|FP_e\|_{\rm F}^2
 \le b_0(C_1 L+C_2 w)+\frac{N_i}{1-h} .\quad} \tag{2}
$$
For comparison, treating the weights by their individual maxima in the [previous estimate](second-weight.md#2-scalar-comparison) gives $C b_0(L+2mw)/(1-m)$ with no $N_i$.

## 2. Proof

Write $w_{jl}=Y_{jl,jl}$ for distinct $j,l$ both different from $i$. These numbers are nonnegative by product positivity and equal the corresponding entries of $Z'$. Let
$$
 \delta=\sum_{j\ne l}(v_l-v_j)w_{jl}
$$
on the remaining indices. This is the difference of weighted traces in [the conditional product argument](hyperplane-uniform.md#1-a-conditional-product-estimate). In the sum immediately following (4) of that argument keep both weights for every matrix entry. Applying [the cubic lemma](conditional-cubic.md) before estimating the weights gives
$$
 \sum_{j,l}(1+v_l-v_j)\|EP_e|jl\rangle\|^2\le C b(b_0+\delta).
$$
Indeed the retained expression is precisely the norm of the symmetrized tensors with the factor two in that lemma. For $F$ the weight is $1+v_j-v_l$ and the right side is $C a(b_0-\delta)$.

In bounding the additional cost $(v_j-v_l)\|EP_e|jl\rangle\|^2$, only $j\ne l$ needs consideration, and then $(EP_e)_{a,jl}=Y_{ia,jl}$. Separate the entry with $a=j$. On the remaining entries the [block norm inequality](en/triangular.md#1-local-marginals) gives
$$
 \sum_{a,l\notin\{i,j\}} |Y_{ia,jl}|^2
 \le\left(\sum_{a\notin\{i,j\}} Y_{ia,ia}\right)
     \left(\sum_{l\notin\{i,j\}} Y_{jl,jl}\right)
 \le b\sum_{l\notin\{i,j\}}w_{jl}.
$$
In fact the product of the first space restricted to $i,j$ and the second space avoiding both is entirely in $\psi^\perp$. On this space the restriction of $Y$ is block positive. Using $v_j-v_l\le v_j$ and including the exceptional entries now costs at most $b\sum_{j\ne l}v_j w_{jl}$ plus the column part of $N_i/(1-h)$. Interchanging factors bounds the cost for $F$ by $a\sum_{j\ne l}v_l w_{jl}$ plus the row part.

After adding both estimates, the extra terms besides $C L b_0+N_i/(1-h)$ have coefficients on $w_{jl}$ equal to
$$
 \tfrac12 L(v_j+v_l)+(C-1/2)(b-a)(v_l-v_j)
 \le uL+(C-1/2)mw .
$$
Finally the [two-index product tests](hyperplane-pairs.md#1-a-sum-of-nonnegative-quantities), applied to $Z'$ with trace $b_0$, give
$$
 \sum_{j\ne l}(1-\sqrt{v_j v_l})w_{jl}\le b_0 .
$$
Since $\sqrt{v_j v_l}\le u$, this proves (2), including the zero trace case.

## 3. Use in the full squared norm

Put $\Lambda=P_e+\sqrt h\,ee^*$, $x=\sqrt{(1-h)/h}$, $g=\mathrm{Tr}\,Z+2x\sqrt{ab}$. The contribution of the cross blocks to $\|Y\|_{\rm F}^2$ is
$$
 2(\|E\Lambda\|_{\rm F}^2+\|F\Lambda\|_{\rm F}^2)
 =2h(\|E\|_{\rm F}^2+\|F\|_{\rm F}^2)
    +2(1-h)(\|EP_e\|_{\rm F}^2+\|FP_e\|_{\rm F}^2).
$$
The first sum of norms before its factor $2h$ is at most $L(g+2xd_i)$ by the [determinant estimate](hyperplane-determinant.md#2-keeping-the-off-diagonal-block-in-the-norm-calculation). The second can use the same bound or (2). With any mixture using (2) with coefficient $\theta$, the cost involving the other directions is exactly $2\theta N_i$. The bound (1) then makes it possible to pay for all the costs using the diagonal columns in the [coupled remainder inequality](coupled-remainder.md#2-two-estimates-on-a-common-error).
