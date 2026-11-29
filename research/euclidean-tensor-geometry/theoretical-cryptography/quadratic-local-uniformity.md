# Exact uniformity of local quadratic forward laws: support pruning and a complexity frontier

Let \(F=\mathbb F_q\) be a given finite field. Let \(N\in F^{n\times n}\) and \(C\in F^{r\times n}\) be completely supplied matrices. Draw independent uniform \(X,Y\in F^n\) and \(Z\in F^r\). We study the **forward** law of
\[
        U_i=X_iY_i+(N^{\mathsf T}X)_i+(C^{\mathsf T}Z)_i,\qquad 1\le i\le n.       \tag{1}
\]
Each scalar coordinate has one private product, in addition to a linear term. The input to the decision problem consists of the displayed matrices and the field representation, not observations of \(U\). We compare its exact law to the specified uniform product \(F^n\).

**Theorem.**

1. There is a deterministic bit-polynomial test for exact uniformity whenever \(q\ge n\). More generally its only large-field condition is on the number of distinct projective coordinate forms on a computable surviving subspace. The threshold of \(q\) such forms cannot be increased to \(q+1\) for that test.
2. For every **fixed** \(F\), exact uniformity of (1) is coNP-complete. Hardness persists under the simultaneous promises that every set of at most \(\lfloor n/128\rfloor\) coordinates is **exactly** uniform and
   \[
           \max_{u\in F^n}\left|q^n\Pr[U=u]-1\right|\le q^{-n/128}.        \tag{2}
   \]
   In particular, checking all such marginals would not determine full exact uniformity.
3. For every fixed \(F\), one exact probability \(\Pr[U=0]\) is \(\#\mathrm P\)-hard to compute, by a one-call polynomial-time reduction, under the same promises.

These are forward law statements. There is no unknown input, inversion task, or claim about approximate distinction, cryptographic hardness, or a concrete system.

## 1. A nonnegative Fourier description

For \(a\in F^n\) let \(\operatorname{supp}a=\{i:a_i\ne0\}\) and \(\operatorname{wt}(a)=|\operatorname{supp}a|\). Fix any nontrivial additive character \(\psi:F\to\mathbb C\). The characters \(u\mapsto\psi(a^{\mathsf T}u)\) exhaust the dual of \(F^n\), including when \(q\) is not prime. First average \(\psi(a^{\mathsf T}U)\) over \(Y\). It vanishes unless \(X_i=0\) for every \(i\in\operatorname{supp}a\), an event of probability \(q^{-\operatorname{wt}(a)}\). Conditional on this event the remaining \(X_i\) and all of \(Z\) are uniform and independent. Their linear characters have mean zero unless \((Na)_i=0\) at every position outside \(\operatorname{supp}a\), and \(Ca=0\). Thus
\[
 \widehat{\mathcal L(U)}(a)=q^{-\operatorname{wt}(a)}
              \mathbf 1\{Ca=0,\ \operatorname{supp}(Na)\subseteq\operatorname{supp}a\}.       \tag{3}
\]
Let \(\mathcal W\) be the set of **nonzero** vectors passing the two linear-support conditions. Exact uniformity is equivalent to \(\mathcal W=\varnothing\). Every set of at most \(k\) coordinates is uniform exactly when \(\mathcal W\) contains no vector of weight at most \(k\). By inversion and nonnegativity of (3),
\[
 \max_u\left|q^n\Pr[U=u]-1\right|
     =q^n\Pr[U=0]-1=\sum_{a\in\mathcal W}q^{-\operatorname{wt}(a)}.          \tag{4}
\]
Indeed the triangle inequality gives the upper bound at every \(u\), and all phases equal one at the prescribed \(u=0\). The certificate for nonuniformity is one vector \(a\in\mathcal W\), checkable by field arithmetic.

## 2. Support pruning and the sharp projective obstruction

Start with \(V=\ker C\). Whenever the coordinate functional \(a\mapsto a_i\) is identically zero on the current \(V\), intersect \(V\) with the kernel of \(a\mapsto(Na)_i\). Do this simultaneously for all such \(i\) and repeat to a fixed subspace \(V_*\). Every witness in \(\mathcal W\) survives every step. The procedure takes at most \(n\) strict dimension decreases, with each step implementable by Gaussian elimination. If \(V_*=0\), the law is uniform.

If \(V_*\ne0\), call a coordinate active when its functional on \(V_*\) is not identically zero. On inactive coordinates the \(N\)-functional vanishes throughout \(V_*\) by the fixed-point property. A vector nonzero on all active coordinates is therefore a witness. If there are at most \(q\) distinct active kernels (equivalently at most \(q\) distinct one-dimensional directions of nonzero coordinate functionals), such a vector exists. To see this, if \(d=\dim V_*\ge1\), the union of \(s\le q\) proper linear hyperplanes has size at most
\[
                   1+s(q^{d-1}-1) < q^d.
\]
They were all counted with the common origin only once. The two sufficient claims are now exact tests. Counting distinct projective forms is also polynomial: represent on a computed basis of \(V_*\) and normalize the first nonzero entry. Standard field arithmetic and elimination are polynomial in the bit size of explicit matrices and an effective field representation (e.g. a supplied irreducible polynomial over the prime field). There is no enumeration of the field for this test.

The limitation is sharp. Use \(n=q+1\), with coordinate indices \(t\in F\) and \(\infty\). Specify \(\ker C\) as the two-dimensional subspace
\[
      a_t=u+tv\quad(t\in F),\qquad a_\infty=v\qquad(u,v\in F).
\]
On it set \((Na)_t=v\) for \(t\in F\) and \((Na)_\infty=u\); these forms extend to the ambient space, e.g. by extracting \(u=a_0,v=a_\infty\). All \(q+1\) coordinate kernels are distinct and active, so pruning stops at the nonzero subspace. But for \(v\ne0\), choose \(t=-u/v\), where \(a_t=0\) and \((Na)_t\ne0\). For \(v=0,u\ne0\), the same happens at \(\infty\). There are no witnesses. This is a counterexample to treating a nonzero pruned subspace as a certificate by itself; it is not a lower bound on all other tests at \(q+1\).

## 3. A projective Boolean compilation for the support condition

For the fixed field \(F\), start from a given Boolean circuit with AND and NOT gates and a designated accepting output; the count of accepting input assignments is the reference counting problem. Use a homogenizing scalar \(w\) and one scalar variable for every wire, totaling \(D\) field variables. The normalized meaning of a Boolean value will be the wire variable divided by \(w\). First make \(D\) copies of the individual variables as the first \(D\) coordinates of \(a\), and set the corresponding coordinates of \(Na\) to zero.

One further coordinate may impose any constraint
\[
                  \ell=0\quad\Longrightarrow\quad b=0                      \tag{5}
\]
for two homogeneous linear forms \(\ell,b\) of the \(D\) variables: impose \(a_i=\ell\) by a linear equation in \(C\) and set the \(i\)-th row of \(N\) to \(b\) on the first \(D\) columns, zero on all others. Equation (3) now requires precisely (5) at this position. Also allow pure linear equations among the first \(D\) variables by rows of \(C\). All unused entries of \(N\) are zero. Every listed constraint is realized exactly.

* For each wire \(x\), impose \(w=0\Rightarrow x=0\). Thus any nonzero witness must have \(w\ne0\), since every extra coordinate of \(a\) is prescribed by a form in the first \(D\).
* For each wire \(x\) and each \(\alpha\in F\setminus\{0,1\}\), impose \(x-\alpha w=0\Rightarrow w=0\). Now each \(x/w\) is zero or one whenever \(w\ne0\). Since the field is fixed, this adds only a constant number of constraints per wire. In \(F_2\) none are needed.
* For an AND gate \(z=x\land y\) impose \(x=0\Rightarrow z=0\) and \(x-w=0\Rightarrow z-y=0\). These are the two cases for the first input.
* For a NOT gate \(z=\neg x\) impose \(z=w-x\), a pure linear equation. Impose \(x_{\rm out}=w\) for acceptance.

This works in every characteristic. Every accepting input assignment produces exactly \(q-1\) witnesses, one for each nonzero value of \(w\), and every witness is obtained this way. The internal Boolean wires are uniquely determined by the accepting input, and all additional coordinates are determined by these variables. Consequently \(\mathcal W\) is in bijection modulo common nonzero scalar multiplication with the accepting assignments. This proves coNP-hardness by the complement of circuit satisfiability, even before the promises. The total number of coordinates used so far, \(n_0\), is \(O_q(D)\).

## 4. Preserving hard exactness with uniform large marginals and relative error

We may append arbitrary field-linear coordinates of the first \(D\) variables with zero \(N\)-rows. This imposes no new support conditions on nonzero witnesses but gives freedom to increase every nonzero support. We use a deterministic, polynomial-time constructible linear injection from \(F^D\) into \(F^{L_0}\) with \(L_0=O(D)\) and minimum nonzero weight at least \(L_0/32\). Here is a construction with explicitly sufficient constants.

Choose \(s\ge1\) least with \(q^s\ge2D\), and \(K=\lceil D/s\rceil\). Viewing the zero-padded \(D\) field symbols as \(K\) elements of \(F_{q^s}\), evaluate the resulting polynomial of degree below \(K\) at \(2K\) distinct extension-field points. There are enough since \(2K\le2D\). A nonzero polynomial has at least \(K+1\) nonzero evaluations. For each evaluation use an inner \(F\)-linear injection from \(F^s\) to \(F^\ell\), \(\ell=4s\), of minimum nonzero weight \(d_{\rm in}=\lfloor\ell/16\rfloor+1\) or larger. This inner code can be constructed greedily by extending a current span of dimension \(j<s\): exclude the Hamming balls of radius \(d_{\rm in}-1\) about all words of that span. A vector outside the union extends the minimum weight property (scaling by a nonzero field element does not change the weight). A ball of radius \(\lfloor\ell/16\rfloor\) has size at most
\[
 \left(\tfrac32\right)^\ell (2(q-1))^{\ell/16}<q^{3\ell/4}.
\]
For the first inequality weight the binomial sum by \((2(q-1))^{-i}\) and divide by its smallest weight on the included indices. The strict inequality uses \(3/2<2^{5/8}\le q^{5/8}\) and \(2(q-1)\le q^2\). Therefore \(q^j\) such balls cannot cover \(F^\ell\), since \(j\le s-1\) and \(s=\ell/4\). A deterministic exhaustive scan to find each extension is polynomial in \(D\) for fixed \(q\), because \(q^s=O_q(D)\) and \(q^\ell=O_q(D^4)\). The extension field can likewise be constructed by enumerating monic degree-\(s\) polynomials and testing irreducibility by Frobenius powers and gcd; factoring the small integer \(s\) or testing all lower Frobenius orders here costs polynomial time. The concatenation is linear, of length \(L_0=2K\ell=O(D)\) and minimum nonzero weight at least \((K+1)d_{\rm in}>L_0/32\).

Append enough copies of these encoding coordinates to have an appended length \(L\) satisfying \(L\ge n_0\) and \(L\ge128 D\), choosing the smallest sufficient number of copies. The new length \(n=n_0+L=O_q(D)\). Every nonzero witness in (3) now has weight at least \(L/32\ge n/64\), and there are at most \(q^D\) witnesses. The marginal promise follows from (3). Since \(D\le n/128\), (4) gives
\[
              q^n\Pr[U=0]-1 \ \le\ q^{D-n/64}\ \le\ q^{-n/128}.
\]
This proves both promises for every circuit, satisfiable or not, and preserves the same correspondence of witnesses. In particular the promised distinction is *exact* uniformity versus deviation that can be exponentially small in the number of outputs.

## 5. One exact forward point yields the accepting count

Take the padded instance of length \(n\) just constructed. For the counting reduction repeat **every** coordinate form defining \(a\), and its associated form defining \(Na\), \(R=D+1\) times (order the coordinates so the \(D\) free variables still have designated representatives). This makes the new length \(n'=Rn\), preserves the witness bijection, and multiplies each nonzero witness weight by \(R\). The pure linear equations among the \(D\) variables are unchanged. The lower relative weight \(n'/64\) and the bound \(D\le n'/128\) continue to hold, so the same promises apply.

Let \(B=q^R\) and let \(c_j\) be the number of witnesses in the pre-repetition instance of weight \(j\). The integer obtained from the prescribed exact probability by (4) is
\[
       B^n\left(q^{n'}\Pr[U=0]-1\right)
                       =\sum_{j=1}^n c_j B^{n-j}.                        \tag{6}
\]
Every \(c_j\le q^D<B\). Hence the base-\(B\) digits give all \(c_j\) without carries. Their sum divided by \(q-1\) is the number of accepting assignments. Both the compiled matrices and the relevant integers have polynomial bit size: the exact point probability has denominator dividing \(q^{2n'+r'}\), with \(r'\) the number of rows in the new \(C\). This proves the one-call counting statement using only exact rational arithmetic after the call.

## Sources and scope

- The character calculation in (3) is elementary orthogonality. The repository's [quadratic independence note](quadratic-forward-independence.md) treats **two grouped outputs**, has hardness with a vector block and one scalar, and gives a large-field polynomial test for two scalars. The new statements concern the joint product of arbitrarily many **scalar individually uniform** outputs, with one local product in each, including the fixed-fraction and pointwise promises. The sharp projective pruning counterexample is for the exact present specialization, not the rank-of-pencil argument for two outputs.
- The Boolean compilation uses the usual circuit satisfiability and accepting-assignment count; see [Valiant, The Complexity of Enumeration and Reliability Problems](https://doi.org/10.1137/0208032) for the classical counting framework. The outer padding code uses ordinary polynomial evaluation (the [Reed–Solomon construction](https://doi.org/10.1137/0108018)); the inner code and its size estimate were proved above. We do not claim new Boolean hardness or a new coding construction independently.
- Nothing here makes the approximate problem hard: the hard alternatives meet (2). The exact point query in (6) is a completely prescribed forward probability and is not a sample-based estimation, decoding, or inversion claim. The large-field algorithm concerns exact uniformity, not exact point probabilities in large fields.

Run the adjacent standard-library Python checker for finite checks of the Fourier count, characteristic-specific gate compilation, the sharp fixed point example, code padding, and the integer digit extraction. The proofs above, not these finite cases, establish the uniform and complexity claims.
