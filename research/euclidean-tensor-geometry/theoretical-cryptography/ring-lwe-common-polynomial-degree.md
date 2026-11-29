# A simultaneous polynomial criterion for negacyclic forward contraction

Some completely dense negacyclic maps have a constant-size forward interface. The reason need not be sparse support or complete CRT splitting. A common short rational description has an **exact** meaning: it is equivalent to small cuts in the tree that groups the supplied variables by power-basis position. The resulting class of uniform public designs has an exact size, even when none of the individual rows is a unit.

This is an evaluation of a fully specified forward law. The input is the known public linear map, independent finite rational scalar tables, and a known target. No recovery of an unknown parameter, cryptographic solver, deployed parameter set, or search-to-decision statement is considered. The theorem does not characterize arbitrary polynomial evaluation algorithms or arbitrary tree layouts.

## 1. Main result

Let \(n\ge2\) be a power of two, \(F=\mathbb F_q\) have odd characteristic, \(f=X^n+1\), and \(R=F[X]/(f)\). Fix \(\ell\ge2\). Let \(A=(a_1,\ldots,a_\ell)\in R^\ell\) be fully supplied and have no simultaneous zero component in the CRT product of \(R\); equivalently, \(x\mapsto Ax\) is injective. This allows each individual \(a_i\) to be a nonunit. Put \(C=RA\subseteq R^\ell\), \(N=\ell n\), and let \(H:F^N\to F^{N-n}\) be any onto quotient with kernel \(C\) in power-basis coordinates. This is the known forward quotient by the noiseless image of \(\ell\) public ring rows, and does not impose any assumption that a cryptographic error law is such a finite rational table. For comparison, the [original Ring-LWE formulation of Lyubashevsky–Peikert–Regev](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) uses a canonical-embedding error law; (1)–(3) do not transfer or replace that error model.

Define the common polynomial degree
\[
 d(A)=\min_{\substack{P=(P_1,\ldots,P_\ell)\ne0,\ P\bmod f\in RA\\
                             P_i\in F[X],\ \max_i\deg P_i<n}}
                                     \max_i\deg P_i.                    \tag{1}
\]
The vector \(P\bmod f\) is not required to generate \(RA\). Its vanishing on some CRT components is allowed. The minimum exists since \(A\ne0\). If \(a_1\) is a unit, (1) equivalently asks for a nonzero polynomial \(P_1\) and polynomials \(P_i\) of degree at most the bound with \(P_i\equiv P_1(a_i/a_1)\pmod f\). The common denominator \(P_1\) need not be invertible. Let \(E_k\) include the first \(k\) coefficients in *every* block, \(1\le k<n\). For a column cut \(E\) of \(H\), its width is
\(\lambda_H(E)=\operatorname{rank}H_E+\operatorname{rank}H_{\bar E}-\operatorname{rank}H\).
Then
\[
 \max_{1\le k<n}\lambda_H(E_k)=\lambda_H(E_{n/2})=\min(n,2d(A)).          \tag{2}
\]
The grouped coefficient-order tree realizes these cuts, with the additional within-group cuts of size at most \(\ell\). Thus at fixed \(\ell,q\), \(d(A)=O(\log n)\) guarantees a classical polynomial-bit-time exact evaluation of the specified forward probability \(\Pr[HZ=c]\), using the [known forward tree contraction](https://github.com/mxym/math/blob/e4e4d632cb994029e9b9c755232d2e779cfc2363/research/euclidean-tensor-geometry/theoretical-cryptography/optimal-forward-convolution-tree.md). In general the sufficient bit-time bound is \(q^{3\max(\ell,\min(n,2d(A)))}\operatorname{poly}(L)\), with \(L\) the explicit input bit length. One may test the degree criterion by ordinary linear algebra on the given \(C\), intersecting it with the subspace of polynomials supported on degrees at most a proposed \(d\). No extraction of hidden data or assumption of an unknown label is used in this test.

For example \(u=1+X+\cdots+X^{n-1}\) is a unit because \((1-X)u=2\) in \(R\). All entries of the two-row design \(A=(u,Xu)\) are dense in coefficients. Yet \(RA\) contains \((1,X)\) and \(d(A)=1\); hence (2) gives width two. More generally any \(A=u(P_1,\ldots,P_\ell)\) with \(u\) a unit, low-degree polynomials \(P_i\), and no common CRT zero satisfies this criterion, irrespective of density. This differs from the earlier [support-diameter criterion](https://github.com/mxym/math/blob/36f3a8d1b5b0de4406901fc6c42329f7765186e2/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-negacyclic-tree-diameter.md), which permits noncontiguous cyclic orderings and measures a matrix with sparse support.

We can count the exact rare subclass even without requiring a specific row to be a unit. Suppose the \(\ell\) supplied public coefficients are independent uniform \(R\)-elements. Let \(g=\operatorname{ord}_{2n}(q)\) be the common factor degree, \(m=n/g\), and \(Q=q^g\). Define
\[
 b=\sum_{j=1}^{\ell-1}Q^j,\qquad
 C_j=\frac{q^{\ell(j+1)}-1-q(q^{\ell j}-1)}{q-1}\quad(j\ge0),
 \qquad C_j=0\quad(j<0).
\]
For \(0\le D<n/2\) the number of tuples without simultaneous CRT zeros and with \(d(A)\le D\) is exactly
\[
        (Q-1)^m\sum_{e=0}^{m}\binom me b^e C_{D-eg}.                    \tag{3}
\]
In particular their unconditional probability lies between absolute positive constant multiples of \(q^{-(\ell-1)n+\ell D+\ell-1}\), uniformly over odd \(q\), dyadic \(n\), and \(\ell\ge2\). For \(D=O(\log n)\) at fixed \(\ell,q\), the dense but compact positive class is therefore exponentially rare under uniform public rows. With \(D<n/2\), (3) also counts exactly the tuples for which the complete-group cut maximum in (2) is at most \(2D\). This goes beyond a worst-case analogy with low-rank Toeplitz multiplication, and does not imply any lower bound for a method that is not tied to these cuts.

## 2. Bounded-degree polynomial vectors form a line

Write
\[
                 \mathcal M_A=\{P\in F[X]^\ell: P\bmod f\in RA\}.
\]
It is an \(F[X]\)-submodule. Let \(\mathcal M_A^{\le j}\) be its vector space of members of degree at most \(j\), including zero. A nonzero minimal vector \(P\in\mathcal M_A\) of degree \(d=d(A)\) gives at least \(j-d+1\) independent multiples of degree at most \(j\) when \(j\ge d\). If \(j+d<n\), there are no additional directions: for \(V\in\mathcal M_A^{\le j}\) the minors \(P_iV_k-P_kV_i\) vanish modulo \(f\) because both residues are multiples of \(A\); their degrees are less than \(n\), so the minors are zero polynomials. Thus all \(V\)'s lie on the \(F(X)\)-line of \(P\).

For completeness the intersection of that line with \(\mathcal M_A\) is generated over \(F[X]\) by a single polynomial vector of degree \(d\). First divide \(P\) by the monic common polynomial gcd of its entries to get a primitive vector \(P_0\). Its entries have a polynomial Bézout combination equal to one, so the intersection of its rational line with \(F[X]^\ell\) is exactly \(F[X]P_0\). The scalars \(h\in F[X]\) with \(hP_0\in\mathcal M_A\) form a nonzero ideal, generated by some polynomial \(h_0\). The vector \(h_0P_0\) belongs to the module and has degree at most \(d\), hence exactly \(d\) by minimality. Therefore
\[
             \dim_F\mathcal M_A^{\le j}=j+1-d \quad(d\le j<n-d).       \tag{4}
\]
This is the standard uniqueness mechanism in small simultaneous modular approximation, not a new result about solving rational reconstruction. See [Guerrini–Lebreton–Zappatore](https://arxiv.org/abs/2002.08748) for the general simultaneous framework.

## 3. From Hankel pieces to the actual quotient cut

We may normalize the public coefficient vector by a field-linear change of \(\ell\) blocks, solely for computing the complete-group ranks. First, some field-linear combination of the entries of \(A\) is a unit. For each of the \(m\) CRT factors, the vectors of combination coefficients in \(F^\ell\) which vanish on that factor form a proper subspace. Their union has size at most \(m q^{\ell-1}<q^\ell\). To see \(m<q\): in the split case \(2n\mid q-1\) and \(m=n\le(q-1)/2\); in the nonsplit case \(2m\le q+1\) by the repeated-squaring \(2\)-valuation calculation in the [uniform-tree-width note, §4](https://github.com/mxym/math/blob/74d69708f45fc7cf464ad627bb8460ba46b02c47/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-fully-split-tree-width.md#4-the-nonsplit-two-row-case).

Use that combination as the first row of an invertible matrix \(T\) over \(F\). It acts separately at each coefficient position. Its action on *complete* position groups preserves the ranks of both sides of the cut. Also \(d(TA)=d(A)\), since both \(T\) and \(T^{-1}\) preserve degree bounds. Multiplying a whole generating vector by a ring unit preserves \(\mathcal M_A\). Finally the involution \(\bar z=z(X^{-1})\) preserves \(d(A)\): for a witness of degree at most \(j<n\), multiply its conjugate by \(X^j\), a ring unit, to produce a polynomial witness of degree at most \(j\) for \(\bar A\). Apply this involution twice for equality.

Here are the ranks explicitly. A generator matrix for \(C\) as row space is \(G=[M_{a_1}^{\mathsf T}|\cdots|M_{a_\ell}^{\mathsf T}]\), where \(M_a\) multiplies by \(a\) in the power basis. By rank-nullity,
\[
       \lambda_H(E)=\operatorname{rank}G_E+
                         \operatorname{rank}G_{\bar E}-n.              \tag{5}
\]
Since \(M_a^{\mathsf T}=M_{\bar a}\), the preceding block change and an invertible row operation let us use \(G=[I|M_{r_1}|\cdots|M_{r_{\ell-1}}]\) to calculate the complete-group cut dimensions. The tuple \(B=(1,r_1,\ldots,r_{\ell-1})\) has \(d(B)=d(A)\) by the observations above. **This is a rank calculation only:** the finite independent probability tables are kept on the original coordinates, not transformed into another independent family.

Write \(r_i=\sum_{t=0}^{n-1}b_{i,t}X^t\). For \(0\le j\le n-2\), let \(\mathcal H_j\) be the concatenation, over \(i=1,\ldots,\ell-1\), of matrices with entries
\[
    b_{i,1+u+v},\qquad 0\le u\le j,\quad 0\le v\le n-j-2.
\]
Put \(h_j=\operatorname{rank}\mathcal H_j\). At cut \(E_k\) the identity columns contribute \(k\) and leave the rows \(k,\ldots,n-1\) of the multiplication columns indexed \(0,\ldots,k-1\). Reverse their columns: the resulting entries are exactly \(b_{i,1+u+v}\), and the rank is \(h_{n-k-1}\). At the other cut side the identity contributes \(n-k\), leaving rows \(0,\ldots,k-1\) and columns \(k,\ldots,n-1\). Negacyclic wrap gives the negative of the same type of entries after reversing columns, of rank \(h_{k-1}\). Equation (5) thus gives
\[
                            \lambda_H(E_k)=h_{k-1}+h_{n-k-1}.          \tag{6}
\]

For a polynomial \(V\) of degree at most \(j\), the coefficients of \(V r_i\bmod f\) in degrees \(j+1,\ldots,n-1\) cannot have wrapped contributions: every wrapped term would have degree at most \(j-1\). They are precisely the product of the reversed padded coefficient vector of \(V\) with the block of \(\mathcal H_j\). Since the first coordinate of \(B\) is one, the space of such \(V\)'s annihilating all the blocks is isomorphic to \(\mathcal M_B^{\le j}\), mapping \(V\) to \((V,Vr_1\bmod f,\ldots,Vr_{\ell-1}\bmod f)\). Consequently,
\[
                     h_j=j+1-\dim_F \mathcal M_B^{\le j}.
\]
For all \(j\) it follows that \(h_j\le d\): trivially if \(j<d\), and from polynomial multiples if \(j\ge d\). Also \(h_j\le j+1\). Take \(j=n/2-1\). If \(d>j\), the module subspace is zero and \(h_j=n/2\). Otherwise \(j+d<n\) and (4) gives \(h_j=d\). Equation (6) now proves (2), including the centered attainment and every unbalanced upper bound. All group cuts can be realized by a caterpillar on the \(n\) position groups, and each group can then be expanded to its \(\ell\) original scalar leaves via a subcubic subtree. The resulting tree implements the stated evaluation bound.

The scalar finite-Hankel rank counts and their relationship with recurrences are classical; see [Elkies](https://arxiv.org/abs/math/0105007) and [Dwivedi–Grinberg, Theorem 1.1](https://arxiv.org/abs/2109.05415). Neither the elementary recurrence notion nor a classical scalar Hankel count is the novelty claimed here. It is the relation between the simultaneous polynomial degree and this prescribed forward interface, and the CRT-weighted design count below.

## 4. Exact count, including nonunit references

For \(0\le D<n/2\), count pairs \((A,[P])\) where \(A\) has no simultaneous CRT zero, \(P\ne0\) has degree at most \(D\), and \([P]\) means modulo multiplication by \(F^\times\) only, with \(P\in\mathcal M_A\). Let \(T_D\) be the resulting count and \(T_{-1}=0\). Each \(A\) with \(d(A)\le D\) contributes exactly \((q^{D-d(A)+1}-1)/(q-1)\) by (4). Subtracting \(qT_{D-1}\) from \(T_D\) leaves weight one for every such \(A\).

Now fix \(P\), and count its compatible \(A\) locally. On a CRT field of size \(Q\) where \(P\) is nonzero, \(A\) can be any of the \(Q-1\) scalar multiples of \(P\). On a field where \(P=0\), all \(Q^\ell-1\) nonzero \(A\)'s are compatible. By CRT these factors multiply. Factoring out \((Q-1)^m\) leaves one factor \((1+b)\) for each place where all coordinates of \(P\) vanish, and \(1\) elsewhere. Expand their product as a sum over sets of \(e\) prescribed places. At those places \(P_i\) must all be divisible by the product of the \(e\) irreducibles, of degree \(eg\). There are \(q^{\ell(D-eg+1)}-1\) nonzero vectors of degree bound \(D\) satisfying that if \(D\ge eg\), and zero otherwise. Account for \(F^\times\) by dividing by \(q-1\). It follows that the corresponding difference \(T_D-qT_{D-1}\) is exactly (3), with the boundary \(D=eg\) giving \(C_0=(q^\ell-1)/(q-1)\).

To bound (3), the \(e=0\) summand, \((Q-1)^m\ge q^n/2\) and \(C_D\ge q^{\ell D+\ell-1}\) give the lower bound. Indeed \(Q\ge2n+1\), so \(m/Q<1/2\). For the upper bound,
\(C_j\le q^{\ell(j+1)}/(q-1)\) and \(b/Q^\ell\le1/(Q-1)\), hence the sum costs at most
\((1+1/(Q-1))^m\le e^{1/2}\) times \(q^{\ell(D+1)}/(q-1)\). Divide by \(q^{\ell n}\). This completes the distinction between the positive compact model and the unrestricted uniform public design. The existence and efficiency of other algorithms outside this evaluated forward law remain open here.
