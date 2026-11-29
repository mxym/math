# Optimal exact matrix seeds beyond chain rings

Let \(F=\mathbb F_q\), let \(R\) be a finite-dimensional associative unital \(F\)-algebra, and let \(C\) be a finite-dimensional left \(R\)-module with its compatible \(F\)-linear structure. Given a **supplied** vector \(v=(v_1,\ldots,v_n)\in C^n\), put
\[
               J(v)=\sum_{j=1}^n Rv_j\ \le C .
\]
Call an ensemble of \(k\times n\) matrices \(A\) over \(R\) exact if, for every fixed \(v\), \(Av\) is uniform on \(J(v)^k\). This matches the one-vector output law of independent uniform entries. The seed may be arbitrarily nonuniform and the condition is not joint across different choices of \(v\).

**Theorem A (all finite algebras at sufficient height).** Put \(d=\dim_F R\) and \(j_n=\max_{v\in C^n}\dim_F J(v)\). Whenever \(k\ge nd\), the minimum entropy is \(k j_n\log q\), and the minimum support size is \(q^{k j_n}\). A single uniform \(F\)-linear matrix ensemble attains both. This applies to noncommutative algebras as well. More generally the method requires only a common linear map that is injective on each multiplication-dual image, not on the whole coefficient dual.

**Theorem B (non-chain square-zero rings).** Suppose
\[
 R=F\oplus F^s,\qquad (a,b)(x,y)=(ax,ay+xb),\quad s\ge1,\qquad C=R.
\]
For \(s\ge2\) the maximal ideal is not principal. Write an entropy as \(D\log q\), and compare its support size to \(q^D\). Set \(t=\min(s,n,k)\) and \(t_0=\min(s,k)\).
* For all \(k,n,s\), the minimum entropy exponent and the logarithm base \(q\) of the minimum support lie between
\[
 \max\{k(s+1),(t_0+1)n\}
          \quad\hbox{and}\quad t\max(k,n)+\max(ks,n).                 \tag{1}
\]
  The upper exponent is the exact optimum if the scalar residue matrix and all radical digits, taken as one stack, are required to be independent.
* If \(n\ge ks\), the optimum without any independence requirement is \((t_0+1)n\).
* If \(k\ge n\), the optimum is \(k(s+1)\) in each of these regimes: \(k\ge2n\); \(s\le2\); or \(s\ge n-1\). These optima are attained by uniform \(F\)-linear ensembles. Correlation between the grade matrices is needed for the savings compared with the independent-grade optimum when \(t>1\).

This does not settle all the remaining aspect ratios for square-zero rings, and concerns exact generation of an abstract forward output law only.

## 1. Field ingredient and the multiplication dual

Let \(K=\mathbb F_{q^k}\). For a positive integer \(h\le k\), write
\[
             f_{\mathbf a}(z)=\sum_{i=0}^{h-1} a_i z^{q^i},
                              \qquad \mathbf a\in K^h .
\]
At any \(h\) specified \(F\)-linearly independent points of \(K\), the evaluation map is a \(K\)-linear isomorphism. Indeed a nonzero polynomial of ordinary degree at most \(q^{h-1}\) cannot vanish on their entire \(F\)-span of size \(q^h\). Evaluation at any smaller independent set is onto by extension to \(h\) points. This is the usual Moore-matrix argument for field rank codes.

For Theorem A the lower bound is the entropy of \(Av\) at a supplied vector maximizing \(\dim_F J(v)\), since that output is a deterministic image of the sampled matrix. For the upper bound choose an \(F\)-linear embedding
\[
        B:(R^\vee)^n\longrightarrow K,\qquad R^\vee=\operatorname{Hom}_F(R,F),
\]
possible under \(k\ge nd\). Use a basis \(r_\ell\) of \(R\), with dual basis \(\chi_\ell\), and identify \(k\) entries over \(F\) with one element of \(K\) through a fixed basis. Regard the \(j\)-th column of \(A\) as an element of \(K\otimes_F R\) and set it to
\[
       A_{:j}=\sum_{\ell=1}^d f_{\mathbf a}\big(B(e_j\otimes\chi_\ell)\big)\otimes r_\ell ,
                   \qquad \mathbf a\ \text{uniform in }K^{j_n}.          \tag{2}
\]
Here \(e_j\otimes\chi_\ell\) designates the element supported at component \(j\) of the domain of \(B\). If \(j_n=0\), use \(A=0\); otherwise \(1\le j_n\le nd\le k\).

Fix \(v\). An \(F\)-linear functional \(\chi:C\to F\) applied to the combined \(K\otimes_F C\) output in (2) gives
\[
       f_{\mathbf a}\big(B(T_v(\chi))\big),\qquad
        T_v(\chi)=\big(r\longmapsto\chi(r v_j)\big)_{j=1}^n .            \tag{3}
\]
This follows by expanding in the dual basis and using \(F\)-linearity of \(f_{\mathbf a}\). In particular the multiplication order in (3) is the left-module order. The kernel of \(T_v\) is exactly the annihilator of \(J(v)\). Take any basis of \(J(v)^\vee\) and extend its elements to functionals on \(C\). Their \(B(T_v(\chi))\) are linearly independent because \(B\) is injective. The field ingredient then gives uniform independent evaluation values in \(K\) at those points. They are coordinates of the output in \(K\otimes_F J(v)\), so that output is uniform, proving exactness. The entropy lower bound forces the encoding (2) to be injective on its seed (indeed one of its output maps has full seed entropy). Its support is therefore the claimed size. In this universal height regime the theorem is an existence result conditional on \(j_n\); no claim is made about the complexity of computing \(j_n\) for an arbitrary supplied algebra and module.

### The exact compression criterion for this construction

A general linear map \(B:(R^\vee)^n\to K\) in (2) works if and only if
\[
                  \ker B\ \cap\ T_v(C^\vee)=\{0\}
                             \quad\text{for every }v.                   \tag{3a}
\]
Sufficiency uses (3) exactly as before. For necessity, a nonzero \(T_v(\chi)\) in the kernel makes the projected output (3) deterministically zero for a nonzero functional on \(J(v)\), contradicting uniformity. If (3a) holds, then \(j_n\le k\) automatically, so the same coefficient count is valid. In particular one may replace \(d\) in the sufficient height by \(\dim_F(R/\operatorname{Ann}_R C)\), as functions \(r\mapsto\chi(rv_j)\) factor through this quotient. This is an exact criterion for the common-dual-map interpolation construction, not a necessary condition for all seed ensembles.

For example, for the square-zero regular module in Theorem B, the union \(\bigcup_v T_v(C^\vee)\) is explicitly
\[
       \{(c,D): c\in F^n,\ D\in F^{s\times n},\ \operatorname{rank}D\le1\}.
\]
Indeed, for a functional with radical coefficients \(u\in F^s\) and scalar coefficient \(\alpha\), equation (4) gives \(D=u x^{\mathsf T}\) and \(c_j=\alpha x_j+u^{\mathsf T}b_{:j}\). Conversely any nonzero rank-one \(D\) fixes a factorization with \(u\ne0\), and the \(b_{:j}\) can independently realize every \(c_j\); for \(D=0\) use \(x=0\) and still \(u\ne0\). Thus (3a) in this example requires
\[
                              k\ \ge\ n+\max(s,n).
\]
To see the lower bound, the \(F^n\) summand must be injected, and modulo its image the map on \(D\) must kill no rank-one matrix. Any fixed-coordinate single-row or single-column linear subspace consists entirely of rank-at-most-one matrices; quotient injectivity on it costs \(\max(s,n)\) dimensions. This is sufficient as well: embed \(F^s,F^n\) linearly in \(F_{q^{\max(s,n)}}\) and multiply. The induced linear map on matrices is nonzero at every nonzero rank-one tensor. Use this map in a direct-sum complement to the \(F^n\) injection. In contrast, Theorem B below can use full grade structure to attain the optimal seed even at heights below this threshold.

## 2. Field projections and lower bounds for the square-zero model

We use one other standard rank-code fact. For \(a\times b\) field matrices and \(1\le u\le\min(a,b)\), there is a uniform linear ensemble of entropy exponent \(u\max(a,b)\) whose image on every specified \(u\)-dimensional domain subspace is uniform over all linear maps there. The ordinary trace-pairing dual of that ensemble has no nonzero matrix of rank at most \(u\). For \(a\ge b\), take the \(b\) column vectors to be the \(F\)-coordinate representations of \(f_{\mathbf a}(g_j)\) in \(F_{q^a}\), for \(h=u\) and independent \(g_j\), and use the preceding interpolation fact. A matrix character of rank at most \(u\) pulls back from such a subspace projection (factor the matrix as \(LV^{\mathsf T}\) with \(V\) of at most \(u\) independent columns), which proves the dual exclusion. Conversely absence of such characters ensures surjectivity of those projections. When \(a<b\), transpose the construction and apply this same exclusion. The minimum exponent holds even for nonuniform ensembles: when \(a\ge b\) use the projection on \(u\) columns; when \(b\ge a\), all nontrivial characters of any specified \(u\)-row block have rank at most \(u\), so that block is uniform and has entropy exponent \(ub\). When \(u=\min(a,b)\) the construction is simply the full matrix space and also gives exact projection on **all** domain subspaces.

For the square-zero ring write \(A=A_0+\sum_{\ell=1}^s \varepsilon_\ell A_\ell\) in field matrices, with \(\varepsilon_\ell\) the radical basis. Split \(v\) as \(x\in F^n\) and \(b_\ell\in F^n\) in the same grades. If \(x=0\), the output is radical, with coordinates \(A_0 b_\ell\). Its generated ideal is the \(F\)-linear span of the radical entries of \(v\). If \(x\ne0\), some \(v_j\) is a unit and \(J(v)=R\); the output coordinates are
\[
              A_0 x,\qquad A_0 b_\ell+A_\ell x\quad(1\le\ell\le s).      \tag{4}
\]
Testing a unit vector already forces entropy exponent at least \(k(s+1)\).

To get the other lower bound, fix a \(k\times s\) matrix \(U\) of rank \(t_0\), and let \(W\) be its column span. For any matrix \(L_0\in F^{k\times n}\) whose columns lie in \(W\), choose \(b_1,\ldots,b_s\) so that \(L_0=\sum_\ell U_{:\ell} b_\ell^{\mathsf T}\). In the additive character of \(Av\), take row-wise radical linear functionals given by the rows of \(U\), with scalar-residue functional zero. The resulting matrix character has frequency
\[
                \big(L_0,\ U_{:1}x^{\mathsf T},\ldots,
                                   U_{:s}x^{\mathsf T}\big).           \tag{5}
\]
As \(x\) and \(L_0\) vary independently this is a linear frequency subspace of dimension \((t_0+1)n\), because \(U\ne0\). Fix any nontrivial additive character of \(F\) to identify these \(F\)-linear frequencies with additive characters. Every nonzero frequency in (5) is nontrivial on the full uniform matrix space; its associated output character is therefore nontrivial on \(J(v)^k\), since the full matrix space maps onto that group. Exactness forces its mean to vanish. Thus the dual projection of the coefficient matrix on all frequencies in (5) is uniform by Fourier inversion, which gives entropy exponent \((t_0+1)n\). An entropy lower bound is also a log-support lower bound.

For an upper bound, sample \(A_0\) from the field rank ensemble of exponent \(t\max(k,n)\). The \(x=0\) outputs in (4) are then uniform on the correct radical span: take a basis of the input vectors \(b_\ell\), of rank at most \(\min(s,n)\), and use the field projection. If that dimension exceeds \(t\), \(t=k\) and the residue ensemble is the full matrix space, which works as well. Independently sample the vertical stack of \(A_1,\ldots,A_s\) as a \(ks\times n\) rank-one exact ensemble, using exponent \(\max(ks,n)\). For every nonzero \(x\), this gives all \(A_\ell x\) jointly uniform, even after conditioning on \(A_0\); their translations in (4) remain uniform. The first output \(A_0x\) is itself uniform. Thus the combined ensemble is exact.

This is optimal among independent residue/stack ensembles: for all \(x=0\) the ensemble must have exact field rank-\(t\) projections on \(A_0\) (choose the \(t\) basis vectors among the \(b_\ell\)), which gives its entropy lower bound. For \(x\ne0\) and all \(b_\ell=0\), the stack alone must have exact rank-one projections. Add the entropy bounds using independence; the same uniform construction also meets the support bound. For \(n\ge ks\) we have \(n\ge k,\ t=t_0\), and the upper bound equals \((t_0+1)n\), proving the exact wide case.

## 3. Seed reuse for tall matrices

Assume \(k\ge n\) and again use \(K=\mathbb F_{q^k}\) to represent the output rows. A grade matrix is specified by an \(F\)-linear map \(F^n\to K\), and (4) applies verbatim. In each construction the uniform seed consists of exactly \(s+1\) elements of \(K\); exactness on a unit vector makes that exponent optimal and also ensures that the seed-to-matrix map is injective.

### A. All radical dimensions when \(k\ge2n\)

Choose an \(n\)-dimensional subspace \(G\subset K\) for the input and a disjoint \(n\)-dimensional subspace \(H\subset K\), with each identified linearly with \(E=\mathbb F_{q^n}\). Set \(h=\min(s,n)\) and choose independent \(\alpha_1,\ldots,\alpha_{h-1}\) in \(E\). By multiplication in \(E\), define maps \(B_\ell:G\to H\) such that, for every nonzero \(x\in G\), the vectors \(B_\ell x\) are independent; explicitly use the image in \(H\) of \(\alpha_\ell\) times the coordinate of \(x\) in \(E\).

Choose uniform independent coefficients of \(f_{\mathbf a}\) with \(h\) terms and choose further independent scalars \(d_\ell\in K\) for \(\ell=h,\ldots,s\). Use
\[
     A_0(x)=f_{\mathbf a}(x),\qquad
     A_\ell(x)=
     \begin{cases}
        f_{\mathbf a}(B_\ell x), & \ell<h,\\
        d_\ell x,&\ell\ge h .
     \end{cases}                                                       \tag{6}
\]
For \(x=0\) in (4), the list \(b_\ell\) has rank at most \(h\); its image has the right joint law by field evaluation at an independent basis. For \(x\ne0\), the \(h\) points
\[
                         x,\ B_\ell x+b_\ell\quad(\ell<h)
\]
are independent: modulo \(G\) the last \(h-1\) points are independent, and \(x\ne0\). Their \(f_{\mathbf a}\)-values give the first output and the first \(h-1\) radical outputs in (4), hence are jointly uniform. All other radical outputs are uniform independent conditional on \(f_{\mathbf a}\) by the free \(d_\ell\). This proves exactness with the optimum seed. In the case \(s=1\) there are no \(B_\ell\), so the same proof needs only \(k\ge n\).

### B. \(s=2\) at every \(k\ge n\)

If \(n=1\), one column with independent entries suffices. Otherwise let \(G\subset K\) be an \(n\)-dimensional input space, choose two independent coefficients \(a_0,a_1\) and an independent scalar \(d\) in \(K\), and put
\[
 A_0(x)=a_0x+a_1x^q,\qquad A_1(x)=\omega a_1x^q,\qquad A_2(x)=dx,
                              \quad \operatorname{Tr}_{K/F}(\omega)\ne0 .
\]
Such an \(\omega\) exists because the trace polynomial is not identically zero on \(K\). The radical-only case is exact by interpolation at a basis of at most two points. For \(x\ne0\), if \(A_0(x)=0\), the first radical output in (4) becomes
\[
          a_1x^q\left((b_1/x)^q-b_1/x+\omega\right).
\]
The parenthesis has nonzero trace and so is nonzero. Thus the \(K\)-linear map from \((a_0,a_1)\) to the first two outputs is injective, hence uniform. The free \(d\) supplies the last output even conditional on those coefficients. This uses a trace direction outside the image of \(z\mapsto z^q-z\); no inclusion of \(G\) as a subfield is required.

### C. \(s\ge n-1\) at every \(k\ge n\)

Take the input to be \(E=\mathbb F_{q^n}\) as an \(F\)-vector space, pick a basis \(1,\alpha_1,\ldots,\alpha_{n-1}\) of \(E\), and choose an \(F\)-linear injection \(g:E\to K\). Let \(f:E\to K\) be a uniform \(F\)-linear map, encoded by its \(n\) independent \(K\)-values at a basis, and choose \(\omega\in K\) of degree \(k\) over \(F\). Set
\[
      A_0(x)=f(x),\qquad
      A_\ell(x)=\omega f(\alpha_\ell x)\ (1\le\ell<n),\qquad
      A_\ell(x)=d_\ell g(x)\ (n\le\ell\le s),
\]
with independent free \(d_\ell\). The radical-only case is immediate from uniform \(f\). For \(x\ne0\), the vectors \(x,\alpha_\ell x\) form a basis of \(E\). The first output in (4) is \(f(x)\). Conditional on it, the next \(n-1\) outputs are an affine linear image of the independent uniform values \(f(\alpha_\ell x)\), with coefficient matrix \(\omega I+B'\) for an \((n-1)\times(n-1)\) matrix \(B'\) over \(F\) (write \(b_\ell\) in that basis). Its determinant as a polynomial in \(\omega\) is monic of degree \(n-1<k\), hence nonzero. The remaining radical outputs are independent uniform by \(g(x)\ne0\) and the free \(d_\ell\). The seed count is \(n+(s-n+1)=s+1\), including \(s=n-1\) when no free \(d_\ell\) remain.

## Scope and sources

- The Moore interpolation and field ensemble in §§1–2 are classical rank-code techniques; see [Gabidulin, *Theory of Codes with Maximum Rank Distance*](https://www.mathnet.ru/eng/ppi967) and [Delsarte, *Bilinear Forms over a Finite Field, with Applications to Coding Theory*](https://doi.org/10.1016/0097-3165%2878%2990015-8). [*Valued Rank-Metric Codes*, §2.5](https://backoffice.biblio.ugent.be/download/01J0KKMYD6XEZAKJZ9RF5KNWYZ/01J0KMTZKW87QS8V6MA3Y6PQ5T) treats rank-metric extensions over local principal ideal rings in that section; the square-zero model here with \(s\ge2\) is not a principal ideal ring.
- The repository's [chain-ring seed theorem](chain-module-exact-seed.md) applies to all widths for chain rings and mixed-length modules, using independent residue-code digits. Theorem A instead uses the multiplication **dual of the whole algebra**, not a chain or generating additive character. In Theorem B, pooling the radical digits gives the independent optimum and reuse with the residue is strictly better in the stated tall regimes when \(t>1\).
- The results concern exact output for each specified vector separately, not conditional secret inference, coordinated multiple-vector randomness, any prescribed ring parameters of a scheme, or a cryptographic hardness statement. Constructions use field linear maps and extensions; no assertion about minimal seeds in the unaddressed ranges is implied.

Run the adjacent standard-library Python checker for finite forward rank checks for the tall constructions, the wide stack, and the multiplication dual of a small noncommutative algebra. The exact asymptotic-free statements are proved above.
