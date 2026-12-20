# Coupling mixed rows and the height budget of a diagonalizable tensor

This note tests the [prime score](PrimeTensor.md) against [OpenAI's simultaneous adelic comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L242). We use its [tensor rules](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L130-L207). All logarithms are natural. This is a research draft.

There is an obstruction to the proposed direct contradiction. The same tensor can contain genuine common divisors, all row incidences and higher intersections, yet its total loss is bounded by a determinant quantity already covered by its real norm. We give an explicit bound for an entire class, at every scale. The conclusion concerns using the height estimate on this class, with no claim about all applications of simultaneous comparison.

## 1. One tensor including the overlaps

Let $U_i=N-x_i$ be any list of $r\ge2$ positive complementary rows, for example all the mixed rows of a component. Take a family $\mathcal K$ of subsets of $\{1,\ldots,r\}$ containing the empty set and every singleton, closed under taking subsets. It may contain all pairs, only pairs sharing a prime, or higher intersections. Write
$$
 d_\varnothing=1,\qquad d_A=\operatorname{lcm}_{i\in A} U_i,\qquad
 m=|\mathcal K|.
$$
Give three distinct sites the same basis indexed by $\mathcal K$. Form the single tensor
$$
 C=\sum_{\substack{A,B\in\mathcal K\\A\cup B\in\mathcal K}}
          \gcd(d_A,d_B)\ [A,B,A\cup B].                               \tag{1}
$$
With singletons only this has the common unit of the three-leg test in PrimeTensor, with different weights for different rows. With pairs, the two orders of the inputs $\{i\},\{j\}$ land at the *same* output $\{i,j\}$, with coefficient
$$
 \gcd(U_i,U_j)=\gcd(U_i,|x_i-x_j|).
$$
For pairwise coprime labels in the monomial equations, this coefficient is exactly $\prod_j x_j^{\min(A_{ij},A_{\ell j})}$ for the pair of rows $i,\ell$, where $A_{ij}$ denotes the exponent matrix. Neither sorting prime factors nor taking the product of all rows alone records this interaction.

To allow $b\ge2$ inputs, put $J=\bigcup_{l=1}^b A_l$. Include one entry for each $J\in\mathcal K$ reached this way, with input indices $A_1,\ldots,A_b$, output index $J$, and coefficient
$$
            \frac{\prod_{l=1}^b d_{A_l}}{d_J}.                       \tag{2}
$$
This is integral, including when inputs repeat. Formula (1) is its $b=2$ case. Choosing all subsets of size at most two gives $1+r+\binom r2$ coordinates on each leg.

There is an exact description of (2). For $A,T\in\mathcal K$, set
$$
 E_{T,A}=d_A\,\mathbf 1_{A\subseteq T}.
$$
Order the subsets by inclusion, smaller ones first. Then $\det E=\prod_A d_A$. The product of the columns indexed by the $A_l$, taken entry by entry, is zero if $J\notin\mathcal K$. Otherwise it is (2) times the column indexed by $J$. In coordinates the tensor is
$$
 C_b=\left((E^{\mathsf T})^{\otimes b}\otimes E^{-1}\right)
             D_{b+1}(m),\qquad
 D_d(m)=\sum_{i=1}^m e_i^{\otimes d}.                               \tag{3}
$$
In particular the shared entries do not prevent diagonalization over the rationals.

## 2. A bound valid after arbitrary invertible changes on the legs

**Theorem 7.** Place $d\ge2$ legs at distinct points of mean width $w>0$. Let $T$ be integral over a number field $K$ and suppose
$$
 T=(G_1\otimes\cdots\otimes G_d)D_d(m),\quad
 G_j\in\mathrm{GL}_m(K),\qquad \gamma=\prod_{j=1}^d\det G_j .
$$
One can enlarge $K$ to contain the chosen decomposition. For every scale $\lambda>0$,
$$
 \begin{aligned}
 H(T)&=w\log m,\\
 \sum_p\mathbb E[H(T)-P_\lambda(T)]
 &\le \frac{\lambda}{m[K:\mathbb Q]}
               \log|\operatorname{Norm}_{K/\mathbb Q}\gamma|\\
 &\le \lambda\left(h_\infty(T)-\tfrac12\log m\right).
 \end{aligned}                                                       \tag{4}
$$
The loss at a supported place $v\mid p$ is at most $-(\lambda/m)\log|\gamma|_v$. In particular $\gamma$ is integral even if the individual changes of coordinates have denominators. This is a determinant estimate for the diagonal orbit. For comparison, the preprint gives a [determinant lower bound using symmetries](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9331-L9355). Here a direct triangular argument suffices.

**Proof.** Geometric invariance gives the first equality. At a finite place multiply each of $G_1,\ldots,G_{d-1}$ on the left by a local integral isometry to make it upper triangular. Use a lower triangular result on the last leg. Indeed in the first column one may pivot on an entry of largest absolute value and clear the other entries by integral row operations. Continue on the smaller square. For lower triangular form start with the last column. All these operations and their inverses are integral, so they preserve the functional. The determinants of the operations are units.

In the resulting tensor every nonzero entry obeys
$$
      i_j\le i_d\quad(1\le j<d).
$$
In fact an entry coming from summand $a$ requires $i_j\le a\le i_d$. On the diagonal only $a=i_1=\cdots=i_d$ occurs. Write the diagonal entries as $\tau_1,\ldots,\tau_m$. They are nonzero and locally integral, and $|\prod_i \tau_i|_v=|\gamma|_v$.

Take the $n$th tensor power and project every leg to strings of the same prescribed type $(n_1,\ldots,n_m)$ with $\sum n_i=n$. Each retained string has the same sum of indices. Comparing each of the first $d-1$ strings coordinatewise to the last shows they must all coincide. This gives a diagonal of size $\binom{n}{n_1,\ldots,n_m}$ with constant coefficient $\prod_i\tau_i^{n_i}$. Integral monotonicity and the direct sum rule imply
$$
 \exp(nP_\lambda(T)/w)\ge
 \binom{n}{n_1,\ldots,n_m}\prod_i|\tau_i|_v^{\lambda n_i/w}.
$$
Summing over at most $(n+1)^m$ types and taking $n$th roots gives
$$
 P_\lambda(T)\ge w\log\left(\sum_i|\tau_i|_v^{\lambda/w}\right)
          \ge w\log m+\frac{\lambda}{m}\log|\gamma|_v.               \tag{5}
$$
Here $n$ tends to infinity for each particular tensor, with no uniform convergence assumption in $m$. Summing by the prescribed law on places and the product formula proves the first inequality of (4).

At each archimedean embedding $\sigma$ perform the same triangularizations by unitary row operations. They preserve the Frobenius norm. The diagonal entries alone give
$$
 \|\sigma T\|_{\rm F}^2\ge\sum_i|\tau_i|^2
                      \ge m|\sigma\gamma|^{2/m}.
$$
Average the logarithms over embeddings to prove the last inequality. $\square$

## 3. Consequence for the coupled rows

In (3), $\gamma=(\prod_A d_A)^{b-1}$. Thus for every $\lambda>0$,
$$
 \frac1\lambda\sum_p\mathbb E[H(C_b)-P_\lambda(C_b)]
 \le\frac{b-1}{m}\sum_{A\in\mathcal K}\log d_A
 \le h_\infty(C_b)-\tfrac12\log m.                                   \tag{6}
$$
When $d_A$ is expressed on the coprime labels, its exponent at label $x_j$ is $\max_{i\in A} A_{ij}$. The upper bound already accounts for all their overlaps. The diagonal entry with equal inputs $A$ in (2) is $d_A^{b-1}$, which directly proves the last inequality in this case.

Taking more interaction terms, changing the placement, increasing the number of legs, or changing the bases while keeping the tensor integral leaves (4) in force. The same conclusion holds for tensor products with all corresponding legs grouped at the same distinct sites. For all these constructions, the normalized loss stays at least $\tfrac12\log m$ below the permitted height. No step uses primality. This rules out a direct violation of the global budget via this family alone. It does not remove the possibility of exploiting extra local inequalities or additional arithmetic structure.

## 4. An incidence tensor with legs of different dimensions

Here is a second attempt in a different format. Let $r,s\ge2$ and choose nonzero integral weights $a_{ij}$ for all cells of an $r\times s$ table. Put
$$
             R(a)=\sum_{i=1}^r\sum_{j=1}^s
                         a_{ij}\,e_i\otimes f_j\otimes g_{ij}.       \tag{7}
$$
The three legs at distinct sites $A,B,C$ index the input row, the possible factor, and the incidence. For the applications take $a_{ij}=x_j^{A_{ij}}$ with every zero exponent giving a 1, or $a_{ij}=\gcd(U_i,U_j)$ on a square table. Its three flattening ranks are $r,s,rs$, so invertible changes cannot put it into (3).

**Proposition 8.** Write $u=|A-C|,v=|B-C|$. For (7) with nonzero rational integer entries on the indicated support,
$$
 \begin{aligned}
 H(R(a))&=u\log r+v\log s,\\
 \frac1\lambda\sum_p\mathbb E[H(R(a))-P_\lambda(R(a))]
 &\le \frac1{rs}\sum_{i,j}\log |a_{ij}|
 \le h_\infty(R(a))-\tfrac12\log(rs).
 \end{aligned}                                                       \tag{8}
$$
For the exponent table, $\sum_{ij}\log |a_{ij}|=\sum_i\log U_i$ by closure. This does not use the primality of the labels.

**Proof.** The all-ones version $R(1)$ is a product of two wires ending at $C$, so all the functionals have the indicated value on it. The geometric value is unchanged by the diagonal scaling at $C$.

Fix a local functional and $n$. Split $R(1)^{\otimes n}$ by the joint counts $n_{ij}$ of cells in each word. A type block is an integral projection on $C$. There are at most $(n+1)^{rs}$ blocks, so by the ordinary sum bound some block has local value at least
$$
 nH(R(1))-wrs\log(n+1),\qquad w=W(\{A,B,C\}).
$$
All row and column permutations of this block have exactly the same value by permuting $A,B$ and the matching coordinates on $C$. We do not require the original weights to have any such symmetry. In $R(a)^{\otimes n}$ the corresponding block is multiplied by $\prod_{ij}a_{\sigma(i),\tau(j)}^{n_{ij}}$. The average of its negative log absolute value over independent uniform permutations is
$$
                 \frac n{rs}\sum_{ij}-\log |a_{ij}|_p .
$$
Choose permutations with cost no larger than that average. Projecting the weighted tensor onto this block, then dividing by $n$ and taking the limit, proves the local bound. Sum over the primes and use the quadratic mean inequality for the norm. $\square$

The same argument works with any finite support on which integral permutations act transitively, provided a leg identifies the term and the unweighted tensor has the same local and geometric value. With a known nonzero loss on the unweighted tensor, one must add that loss. In particular this does not treat arbitrary tensors having many summands that cannot be distinguished by any one leg.

## 5. Implication for the proposed score

Neither (6) nor (8) forces $S\ge1/2$. Both upper bounds hold throughout the larger class of integer models, including the prime components at 1928 and 6142 and the [composite-label family](CoprimeModels.md). The [prime-score theorem](PrimeTensor.md) gives $S<1/16$ on the former. In particular a proposed all-height deduction using just the assumptions common to these examples is false. The height inequalities in this note have a uniform margin even at arbitrarily large heights. An additional lower bound on losses exploiting arithmetic constraints could still rule out specific signatures. The examples at small centers do not refute an eventual exclusion theorem.
