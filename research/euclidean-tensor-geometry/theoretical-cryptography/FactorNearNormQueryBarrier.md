# A deterministic basis-query barrier for approximately normed tensors

Small output dimension, uniformly almost preserved product norm, and inexpensive exact individual basis entries do not suffice for polynomial-time contraction if the evaluator sees the tensor only through queries to those entries. This is a lower bound on a specified information model, not a language-class oracle separation or a bound on algorithms given a useful structural description.

## The query model and theorem

Let \(F:(\mathbb R^2)^n\to\mathbb R^{2n+1}\) be an unknown real multilinear map. The promised squared norm of \(F\) is within \(\epsilon\) of one on **every** product of unit real pairs, where \(0<\epsilon\le1/4\). A query specifies a Boolean string \(x\in\{0,1\}^n\) and returns the **entire exact output vector** at the corresponding basis pairs \(e_{x_i}\). The target pairs for decision are fixed and known:
\[
                       a_i=b_i=1/\sqrt2\quad(1\le i\le n).
\]
The final accepting effect is also fixed: the squared first coordinate divided by the total squared norm. For promised target probability at least \(2/3\) or at most \(1/3\), every correct deterministic algorithm must make more than \(\lfloor\epsilon^2\,2^n\rfloor\) distinct queries on some promised input.

In particular a fixed or inverse-polynomial norm tolerance gives an exponential information requirement, even when arbitrary computation between queries is allowed. For any proposed polynomial-query algorithm, both inputs in the contradiction can individually have polynomial-length coefficient rules and exact polynomial-time subsequent coefficient queries. Such rules are not given to the algorithm in this model.

## 1. An explicit exactly normed witness of linear dimension

At each site apply the real orthogonal change of coordinates
\[
          u_i=(a_i+b_i)/\sqrt2,\qquad v_i=(a_i-b_i)/\sqrt2.
\]
Put
\[
   \alpha=\prod_i u_i,\qquad
   \beta_i=v_i\prod_{j<i}u_j\prod_{j>i}(u_j+\mathrm i v_j).
\]
Use the real and imaginary parts of \(\beta_i\) for \(i<n\), and the real \(\beta_n\), as \(2n-1\) coordinates. The first coordinate is \(\alpha\); a last spare coordinate is zero. Write the resulting real tensor as \(F^{(0)}=(\alpha,\beta,0)\). Every coordinate is multilinear in the input pairs, and the telescoping identity
\[
 |\alpha|^2+\sum_i|\beta_i|^2
 =\prod_i u_i^2+\sum_i v_i^2\prod_{j<i}u_j^2\prod_{j>i}(u_j^2+v_j^2)
 =\prod_i(a_i^2+b_i^2)
\tag{1}
\]
can be seen by splitting according to the first site selecting \(v_i^2\). At the fixed target the vector is exactly the first unit vector, so its accepted probability is one. Every Boolean basis coefficient of \(\alpha\) is the same number \(2^{-n/2}\).

## 2. Move the unqueried coefficient mass without spoiling near-normalization

Run the deterministic evaluator on \(F^{(0)}\). Suppose it queries the distinct set \(S\) of size \(q\le\epsilon^2\,2^n\) before returning. Partition the first-coordinate polynomial according to this set:
\[
 \alpha_S(a,b)=2^{-n/2}\sum_{x\in S}\prod_i
                \begin{cases}a_i&x_i=0,\\ b_i&x_i=1,\end{cases}
 \qquad \alpha_{\bar S}=\alpha-\alpha_S .
\]
Define \(F^{(1)}=(\alpha_S,\beta,\alpha_{\bar S})\). At **every queried basis point** it equals \(F^{(0)}\) exactly, including all the rejecting coordinates. Thus the adaptively chosen transcript, and consequently the deterministic result, are identical.

To check the norm promise uniformly, write \(N=2^n\) and \(s=q/N\); the tensor product of the input pairs, as a vector \(X\) in \(\mathbb R^N\), has norm one on the promised torus. The two scalar forms \(\alpha_S,\alpha_{\bar S}\) have orthogonal coefficient vectors of norms \(\sqrt{s}\), \(\sqrt{1-s}\). If both are nonzero, Cauchy–Schwarz on those two unit directions and \(2|xy|\le x^2+y^2\) give
\[
       |2\alpha_S(X)\alpha_{\bar S}(X)|\le\sqrt{s(1-s)}\le\epsilon;
\]
the empty cases give zero. By (1) this is exactly the absolute change in squared norm caused by splitting \(\alpha\). In fact the argument bounds the cross term on *all* unit vectors \(X\), not just on real product vectors.

At the fixed balanced input \(X\) is the uniform vector, hence \(F^{(1)}\) has accepting coordinate \(s\), final rejecting coordinate \(1-s\), and all other coordinates zero. Its accepted probability equals
\[
                \frac{s^2}{s^2+(1-s)^2}<1/3
                \qquad(s\le1/16).
\]
Both maps therefore satisfy the promise, but the result must differ. This proves the query lower bound. Taking \(\epsilon=1/\operatorname{poly}(n)\), or even tolerances \(2^{-o(n)}\), gives exponential lower bounds in this information model.

If \(q\) is polynomial then the second map has a polynomial-length rule: store the list \(S\), use its membership test on a basis query, and compute the original \(\beta_i\)'s by products of known values in \(\mathbb Q(\mathrm i,\sqrt2)\). The field elements have polynomial bit size. The construction gives no lower bound on evaluating a tensor **with** this rule in hand; indeed these particular examples are easy if the list is supplied. The contradiction quantifies over every deterministic adaptive query strategy, not over randomized ones. It uses near-normalization: \(\epsilon=0\) is not claimed, and no lower bound for fixed output dimension four follows from this family.

## 3. Linear-query extension

More generally, allow an exact evaluation of the linear extension of \(F\) on a supplied vector of \(\mathbb R^N\). On the base transcript, let \(L\) be the span of the supplied vectors, and let \(w\) be the uniform unit coefficient vector of \(\alpha\). Split \(\alpha\) using the orthogonal decomposition \(w=P_Lw+(I-P_L)w\) instead of coordinate restriction. If \(\|P_Lw\|\le\epsilon\), the same proof applies: the two tensors agree on all transcript vectors, the cross term has the same upper bound with \(s=\|P_Lw\|^2\), and the target probabilities still differ. In particular any queries each supported on at most \(K\) Boolean coefficients need total support budget exceeding \(\lfloor\epsilon^2 N\rfloor\), and therefore need more than \(\lfloor\epsilon^2 N\rfloor/K\) queries. It says nothing against a direct exact query at the target or a sufficiently useful dense aggregate.

## Relevance to the compilation question

[Seeded sketches](FactorSeededPauliSketch.md) give arbitrary BQP circuits an approximately normed polynomial-dimensional parameter tensor with cheap exact basis entries and a genuine decision gap. This lower bound shows why those properties alone do not justify reading only polynomially many entries; any positive result has to use the actual circuit/seed structure or a different access model. It does not show that the special seeded circuit tensors have hard query contraction. In comparison, [the quaternion theorem](FactorQuaternionNormedTensor.md) uses exact normalization and **four** real output dimensions to recover the whole tensor from only radius-two entries.

Run `python3 verify_factor_near_norm_query_barrier.py` without `-O` for exact examples of the norm telescoping, every queried basis equality, and the normalized gap. These examples are separate from the universal proof.
