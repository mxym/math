# Any small negacyclic forward tree forces a short cyclic generator

A particular coefficient ordering can have small interface because of a common low-degree rational description. Here we give a necessary algebraic condition for **every possible coordinate tree**, without assuming a particular ordering. A low-width quotient must have a single short generator of its entire known noiseless image, including every active CRT factor. This determines the exponential rarity of *any* sublinear-width tree in the fixed-field uniform public design.

All matrices and the ring image concern a supplied forward map and its possible representations. There is no hidden code, secret or decoding problem, and no claim about arbitrary forward algorithms, actual cryptographic tasks, or the ease of finding an optimal tree.

## 1. Result

Let \(n\ge2\) be dyadic, \(F=\mathbb F_q\) have odd characteristic, \(R=F[X]/(X^n+1)\), and let \(A=(a_1,\ldots,a_\ell)\in R^\ell\) be supplied. Give \(R^\ell\) its \(\ell n\) scalar power-basis coordinates and let \(C=RA\) be the noiseless image. Neither a unit coefficient nor injectivity of \(x\mapsto Ax\) is assumed. Let \(H\) be any onto \(F\)-linear map with kernel \(C\). On a coordinate cut \(E\) use
\[
 \lambda_H(E)=\operatorname{rank}H_E+
                  \operatorname{rank}H_{\bar E}-\operatorname{rank}H .
\]
Let \(w\) be the minimum maximum cut dimension over subcubic trees with all scalar coordinates as labeled leaves. This is the interface measure for the exact universal forward tensor with arbitrary supplied scalar factors, as in the [general forward contraction result](https://github.com/mxym/math/blob/e4e4d632cb994029e9b9c755232d2e779cfc2363/research/euclidean-tensor-geometry/theoretical-cryptography/optimal-forward-convolution-tree.md).

Write \(f=\operatorname{ord}_{2n}(q)\) for the common irreducible factor degree and \(m=n/f\). If \(C\ne0\), there is a vector \(P\in C\) with \(RP=C\) and
\[
       \mathrm{wt}(P)\le m\left(1+\left\lfloor 3\ell m w\right\rfloor\right).
                                                                       \tag{1}
\]
Here weight is the total number of nonzero scalar coefficients across the \(\ell\) blocks. In fact all elements of \(C\) are generated over \(R\) by words of weight at most \(1+\lfloor3\ell m w\rfloor\). The narrower assertion that at least one nonzero short word exists would not suffice: such a word could miss most CRT components and not be a cyclic generator.

For any fixed odd \(q\), fixed \(\ell\ge2\), and arbitrary \(W=W_n\ge0\) with \(W=o(n)\), independent uniform \(a_i\) satisfy the exact exponential rate
\[
             \Pr[w\le W]=q^{-(\ell-1)n+o(n)}.                          \tag{2}
\]
More quantitatively, the logarithmic correction in the upper bound is at most \(O_{q,\ell}((W+1)\log(en/(W+1)))\). The rate holds including draws with a noninjective map. For \(W\ge1\) it also holds if each \(a_i\) is conditioned to be a unit. Thus allowing arbitrary coordinate trees does not make a logarithmic-width representation a nonnegligible part of this public design.

This extends the [fixed-order common-degree criterion](https://github.com/mxym/math/blob/579f0e401ad79822200b65288cea39807f427051/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-common-polynomial-degree.md) in a different direction: the certificate in (1) is a statement about **weight**, not a claim that low width forces a short degree in the original order. It also sharpens the rarity scale, rather than simply reasserting the [earlier linear-width high-probability result](https://github.com/mxym/math/blob/74d69708f45fc7cf464ad627bb8460ba46b02c47/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-fully-split-tree-width.md).

## 2. A tree gives almost the whole kernel from short supported vectors

Let \(N=\ell n\) and fix a tree achieving width \(w\). For an integer \(t\ge1\), split the tree into connected pieces with at most \(t\) original leaves, by recursively cutting a balanced edge of a piece whenever it has more than \(t\) leaves. Balance uses weights one on original leaves, zero on other vertices. The usual centroid argument on a subcubic tree gives a cut with between one third and two thirds of the piece weight on either side. If \(t<N\), each terminal piece comes from a parent of more than \(t\) leaves and has more than \(t/3\); hence the number \(K\) of pieces is less than \(3N/t\). If \(t\ge N\), take the single original piece. Let \(E_1,\ldots,E_K\) be their leaf sets.

The sum of ranks of the pieces, starting with one piece, can rise by at most \(w\) per split. Indeed the increase is the dimension of the intersection of the spans of the two new column sets, each contained in the span of the corresponding side of the global edge cut. Consequently
\[
  \sum_{j=1}^K\operatorname{rank}H_{E_j}
                -\operatorname{rank}H\ \le\ (K-1)w.                 \tag{3}
\]
Let \(C_j\) be the subcode of \(C\) supported inside \(E_j\). Its dimension is \(|E_j|-\operatorname{rank}H_{E_j}\); the \(C_j\)'s sum directly. Thus their joint span has codimension at most \((K-1)w\) in \(C\). This truncation is the elementary rank version of the shortened-subcode approach in [Kashyap's minimal tree realizations](https://arxiv.org/abs/0711.1383). The following cyclic-module amplification is the additional step; a general linear code need not have it.

## 3. The simple-factor gap upgrades “almost all” to all

Because all roots of \(X^n+1\) have exact order \(2n\) and the polynomial is separable, \(R\) is a product of \(m\) fields, all of \(F\)-dimension \(f\). The nonzero local projections of \(C=RA\) are one-dimensional over these fields, and every proper \(R\)-submodule of \(C\) has \(F\)-codimension at least \(f\). Take
\(t=1+\lfloor 3Nw/f\rfloor\).
If the tree was split, (3) gives the direct sum of the \(C_j\)'s codimension strictly less than \(f\), since \(t>3Nw/f\). Otherwise that sum already equals \(C\). Its \(R\)-span must therefore be the entire \(C\). Every vector in a \(C_j\) has weight at most \(t\), proving the generation assertion.

For each active factor one can choose a vector of weight at most \(t\) with nonzero local projection. At most \(m\) such vectors cover all the active factors. There is one \(F\)-linear combination of them that is nonzero on every active factor: for each factor the bad combinations form a proper \(F\)-linear subspace, of size at most a \(1/q\) fraction. The union is not whole because \(m<q\). To recall this arithmetic fact, in the fully split case \(2n\mid q-1\), hence \(m=n<q\); otherwise repeated squaring gives \(2(n/f)\le q+1\), as in [§4 of the uniform-tree-width note](https://github.com/mxym/math/blob/74d69708f45fc7cf464ad627bb8460ba46b02c47/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-fully-split-tree-width.md#4-the-nonsplit-two-row-case). The chosen combination has weight at most \(mt\), and its local nonzeros mean it generates \(C\) as a cyclic module. This proves (1), including the case when some CRT factors of the original public tuple are zero. When \(C=0\) the zero vector is the only generator and causes no exception in the count.

## 4. Count the entire uniform-design subclass

At fixed \(q\) the number \(m\) is bounded as \(n\) grows: the valuation formula for \(q^{2^k}-1\) shows \(f\) is at least a fixed positive multiple of \(n\). For \(w\le W\), (1) therefore bounds the generating-vector weight by \(s=O_{q,\ell}(W+1)\). For a fixed generated cyclic module \(C=RP\), the number of tuples \(A\in R^\ell\) generating \(C\) is
\[
           \prod_{\text{active factors}}(q^f-1)\ \le\ q^n.
\]
Indeed each active local tuple can be any nonzero scalar multiple of the fixed local generator and each inactive tuple must be zero. Thus counting all short candidate generators, without needing unique representations, gives
\[
          \Pr[w\le W]
              \le q^{-(\ell-1)n}
                       \sum_{j=0}^{\min(s,N)}\binom Nj(q-1)^j.       \tag{4}
\]
The logarithm of the Hamming ball sum is \(O_{q,\ell}((W+1)\log(en/(W+1)))=o(n)\) in the stated range.

For a matching lower exponent, take the known image \(C=R(1,0,\ldots,0)\). Its quotient has a matrix with only distinct identity or zero columns, so all cut dimensions are zero. There are \(|R^\times|\) public tuples generating this \(C\), and \(|R^\times|/q^n=(1-q^{-f})^m=1-o(1)\). This gives the lower bound for every \(W\ge0\). If all coefficients must be units, take instead \(C=R(1,\ldots,1)\); a row generator of \(C\) has \(\ell\) identical copies of each coordinate column, whose grouped tree has width at most one. Matroid duality preserves the cut dimension, so the quotient has the same width bound. Its \(|R^\times|\) generators all have unit coordinates, and conditioning on this event of probability \(1-o(1)\) cannot change the upper exponential rate. This proves (2). No estimate is implied for non-tree methods.
