# Mixed-precision ambiguity in shifted polynomial tables

[Bostan–Gaudry–Schost, *Linear Recurrences with Polynomial Coefficients and Application to Integer Factorization* (2007)](https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf) give two distinct interfaces. Theorem 5 takes sample values, not the polynomial's coefficients; its fast shifted-evaluation bound assumes that a product of differences and step factors is a unit and that its inverse is supplied. The bit estimate uses an effective-ring and multitape model, not an identification of ring operations with bit steps. Theorem 11, in contrast, asserts an **unconditional deterministic bit-cost** upper bound $O(M_{\rm int}(N^{1/4}\log N))$ with $O(N^{1/4}\log N)$ bits of space for complete prime factorization of every positive integer $N$. There is no unit promise on $N$ itself: §5 accounts for the unit tests and both outcomes. The bound is not an expectation over integers or random tapes and is not polynomial in binary input length.

This note studies information in a given evaluation table, without changing the source runtime or any factoring step. Uniqueness of the requested values need not imply uniqueness of the formal coefficients or the cost of a fast evaluation method.

## 1. Exact determination for a single progression

Let $R$ be a commutative ring with identity, $a,h\in R$, and $d\ge0$. Consider a formal polynomial of degree at most $d$ given only through its values at $a,a+h,\ldots,a+dh$. Write
$$
    P_j(X)=\prod_{i=0}^{j-1}(X-a-ih),\qquad
    \delta_j=h^j j!,\qquad 0\le j\le d .
$$
The empty product is one. The $P_j$ are a monic triangular basis, and $P_j(a+ih)=\binom{i}{j}\delta_j$. The matrix $(\binom{i}{j})_{0\le i,j\le d}$ is lower unitriangular over $R$. Thus for any attainable input table, differences of compatible coefficient vectors in this basis are exactly $\prod_{j=0}^d\operatorname{Ann}_R(\delta_j)$, where $\operatorname{Ann}_R(z)=\{r:rz=0\}$. This uses no division and applies even when some nodes coincide in $R$.

Consequently the possible values at $a+t$ form a translate of the exact ideal
$$
                 I(t)=\sum_{j=0}^d
                        P_j(a+t)\operatorname{Ann}_R(\delta_j).
\tag{1}
$$
For $R=\mathbb Z/N\mathbb Z$ and $d\ge1$ this simplifies to
$$
                         I(t)=0\quad\Longleftrightarrow\quad t\in hR .
\tag{2}
$$
For necessity the $j=1$ term requires $t\operatorname{Ann}_R(h)=0$. The double annihilator of the ideal $hR$ is the ideal itself, as follows directly from the divisors of $N$ defining $hR$ and $\operatorname{Ann}_R(h)$. Conversely if $t=kh$ for an integer $k$ modulo $N$, then $P_j(a+t)=\delta_j\binom{k}{j}$ with integer $\binom{k}{j}$ even for negative $k$. Every term of (1) vanishes. The criterion also determines an entire shifted table of the original stride since all its target offsets belong to the same coset of $hR$; constant polynomials are a separate trivial case.

For the $\mathbb Z/N\mathbb Z$ specialization in Theorem 11, the shift substeps have unit stride. There, uniqueness of the shifted **values** does not require invertible factorials or cross-differences: (2) permits all shifts. This does not establish Theorem 5's fast bit bound without its assumptions. The source already gives a division-free adjacent-block case in §3 Remark 2. Unit stride does not ensure arbitrary shifts over a general effective ring: over $\mathbb F_4$ in characteristic two, $X(X-1)$ vanishes at the three samples $0,1,2$ but not at a point outside its prime field.

For $R=\mathbb Z/p^E\mathbb Z$ and $d\ge1$, suppose integer lifts satisfy $h\ne0$ and $v=v_p(t)<a_h=v_p(h)$. Each $t-ih$ then has valuation $v$, so by (1) the output ambiguity is $p^bR$ with
$$
 b=\min\!\left\{E,\ 
       \min_{1\le j\le d}\big[jv+(E-ja_h-v_p(j!))_+\big]\right\}.
\tag{3}
$$
Thus precisely $p^{E-b}$ values are possible. The minimand decreases strictly up to the last index with $ja_h+v_p(j!)<E$, and is nondecreasing on the indices with $ja_h+v_p(j!)\ge E$; checking the two sides of the crossing suffices (or the last index if there is no crossing by degree $d$). The cap covers lifts with valuation at or above $E$. Aligned shifts are already covered by (2).

## 2. Mixed-precision evaluation tables

Let $p$ be a specified prime and $x_1,\ldots,x_n$ distinct integer points, with precisions $0\le e_i\le E$. Consider the finite image of all formal polynomials of degree at most $d$ over $\mathbb Z/p^E\mathbb Z$ under simultaneous evaluation at $x_i$ modulo $p^{e_i}$. Coinciding point residues need not be removed; zero precision records nothing. Set $w_i=E-e_i$.

Choose unused nodes successively by minimizing $w_i+\sum_{\text{previous }x_\nu}v_p(x_i-x_\nu)$; at step $j$ call the chosen minimum $\eta_j$. For $q=\min(n,d+1)$, the log base $p$ of the image size is
$$
                         \sum_{j=0}^{q-1}(E-\eta_j)_+ .
\tag{4}
$$
Indeed, embed the output coordinate in $\mathbb Z/p^E\mathbb Z$ by multiplying by $p^{w_i}$. Use the Newton products on the chosen nodes as a monic triangular basis of the domain. Each evaluation column $j$, with its row weights, is divisible by $p^{\eta_j}$ over $\mathbb Z_{(p)}$, by minimality and its zeros at previously chosen nodes. Divide by this power before reducing modulo $p^E$. The first $q$ reordered rows of the divided matrix are lower triangular with unit diagonal. Thus those $q$ columns extend to an invertible change of row coordinates and the image can be taken diagonal with exponents $\min(E,\eta_j)$. If $d+1>n$, the remaining Newton products contain all $n$ nodes and contribute zero. The count is independent of tie-breaking. If the same integer point is listed twice, its weaker precision is already prescribed by the stronger one.

For a conditional table divide the size of the combined image by the size of the source image. The projection is a surjective homomorphism, so each **attainable** source vector gives the same number of compatible target vectors. The conditional set is a translate of the target image of the source kernel. It need not be a product of coordinate sets.

### Separated blocks

Suppose the points are blocks $A_c=\{b_c+ih_c:0\le i<L_c\}$, with constant weight $w_c$ per block. Assume that for some $r\ge0$, $v_p(b_c-b_{c'})=r$ for all different blocks and that $a_c=v_p(h_c)>r$ with $h_c\ne0$. If $s_j$ are the increasing order statistics of the multiset
$$
       \biguplus_c \left\{
              w_c+(a_c-r)i+v_p(i!):\ 0\le i<L_c
                     \right\},
$$
then a choice of the Newton ordering gives
$$
                                  \eta_j=rj+s_j .
\tag{5}
$$
After selecting the first $i_c$ consecutive nodes in block $c$, its next node minimizes the within-block product valuation: for any larger index $k$, $\prod_{\ell<i_c}(k-\ell)=i_c!\binom{k}{i_c}$. All cross-block distances have valuation $r$. With $j$ selections so far, the minimum candidate cost in that block is $rj+w_c+(a_c-r)i_c+v_p(i_c!)$. Each block's sequence is increasing. Selecting the lowest available next term preserves these prefixes and realizes (5), including unequal block lengths, stride valuations and precisions.

For two full-length grids $L_1=L_2=d+1$, common stride valuation $a_h>r$ and full precision in both, (5) reduces to
$$
          \eta_j=rj+(a_h-r)\lfloor j/2\rfloor
                                      +v_p(\lfloor j/2\rfloor!).
\tag{6}
$$
For source precision $E$ and target precision $\ell$ instead use weights $0,E-\ell$. Subtract the full-precision source log-image count from (4) and write the difference as $C(\ell)$. This determines the whole Smith type of the full-precision target ambiguity submodule $A\subseteq(\mathbb Z/p^E\mathbb Z)^{L_2}$, not only its order. The $\ell$-precision ambiguity is exactly $A$ reduced modulo $p^\ell$. Diagonalize $A$ using an invertible ambient-coordinate change and denote its exponents by $\gamma_i\in[0,E]$, including $E$ for a zero coordinate. The coordinate change preserves reduction at every $\ell$, so
$$
    C(\ell)=\sum_i(\ell-\gamma_i)_+,\qquad
    C(\ell+1)-C(\ell)=\#\{i:\gamma_i\le\ell\}.
\tag{7}
$$
Thus unequal precision reveals information that the single full-precision cardinality does not determine.

The unweighted method is due to [Bhargava (1997)](https://doi.org/10.1515/crll.1997.490.101); ordinary residue-block merges are explicit in [Gulati–Chakrabarti–Mittal, §§3–4](https://arxiv.org/abs/2011.10978). The calculation here is a weighted refinement for different labelled precisions and a conditional image, not a claim of novelty for unweighted polynomial-function counts.

## 3. Fixed examples and limits

* Over $\mathbb Z/8\mathbb Z$, let $d=2$, source nodes $0,2,4$ and target nodes $1,3,5$. Each single target coordinate of a source-zero polynomial can take all eight values, by (3). The whole target tuple has only eight possibilities: its ambiguity is cyclic, generated by $(7,3,7)$. The source-kernel basis contributions on the target are $4(1,3,5)=(4,4,4)$ and the values $(7,3,7)$ of $X(X-2)$. The former is four times the latter. Independent per-coordinate counting would give $8^3$.
* Over $\mathbb Z/81\mathbb Z$, use $d=4$, source $0,3,6,9,12$ and target $1,4,7,10,13$. Formulas (4)–(5) give $C(0),\ldots,C(4)=0,1,3,5,7$. Thus the full-precision ambiguity has two nonzero cyclic components of orders $3^4,3^3$, although all five target positions appear in the table.

Fixed finite tests independently tabulated 96 mixed-precision fixtures covering 2,257,720 small coefficient assignments, checked 384 separated-block valuation profiles, and replayed the full 177,147 coefficient differences in the specified $81$-toy source fibre. All parameters and rings were declared in advance. These are algebraic properties of a given table interface. No modified factorization method, algorithmic bit improvement, use of an unknown modulus decomposition, or empirical runtime claim is made.
