# A degree-two moment gap for local-square isolation

The [local-square isolation theorem at 7b622856](https://github.com/mxym/math/blob/7b62285603a3f20bca7e72161212894a645638a2/research/euclidean-tensor-geometry/theoretical-cryptography/local-square-window-isolation.md) proves that a polynomial-size family of explicit residue tables has exactly one integer survivor on almost every balanced two-prime input. This note analyzes one precise encoding of **those tables**. It is not the multiplication-gate encoding of two factors.

In this encoding, the order-one (degree-two) sum-of-squares moment relaxation admits essentially every integer in the window as a deterministic value of the sum bits. The full moment matrix can be higher rank, even when the sum-bit submatrix is rank one. This is an exact rational Gram construction, not a numerical SDP experiment.

## 1. The integer model and the moment model

Let \(N\) be a positive integer, \(A=\lceil2\sqrt N\rceil\), \(U=\lfloor3\sqrt N\rfloor\). Let \(\mathcal Q\) be a nonempty finite collection of moduli \(Q\ge2\) and \(R_Q\subseteq\{0,\ldots,Q-1\}\) a nonempty allowed list for each modulus. In the application,
\[
               R_Q=\{r:r^2-4N\text{ is a square modulo }Q\}.
\]
For an ordered list of bits \(\mathbf x=(x_0,\ldots,x_{k-1})\), write
\(\operatorname{bin}(\mathbf x)=\sum_{i=0}^{k-1}2^i x_i\).

Represent \(s=A+\operatorname{bin}(\mathbf z)\) and impose \(s+\operatorname{bin}(\mathbf z')=U\). Use the least number of bits encoding the full interval \(0,\ldots,U-A\) for both lists. Each row has one selector \(y_{Q,r}\) per allowed residue, with \(\sum_r y_{Q,r}=1\) and the pairwise exclusions \(y_{Q,r}y_{Q,r'}=0\) for \(r\ne r'\). Write \(V_Q=\lfloor U/Q\rfloor\). Represent the local quotient \(t_Q\) and its slack \(w_Q\) by binary lists, both using the **least** number of bits encoding \(0,\ldots,V_Q\). Impose
\[
        s=\sum_{r\in R_Q}r y_{Q,r}+Q t_Q,\qquad t_Q+w_Q=V_Q.       \tag{1}
\]
All bit variables, including the selectors, satisfy \(x^2-x=0\). This encodes exactly the permitted integers in \([A,U]\): at an integral solution the equations give the required residues; conversely the least representative \(r=s\bmod Q\) has \(0\le r\le s\) for any \(s\ge0\), so the required quotient lies in \(0,\ldots,V_Q\).

A degree-\(2d\) moment solution is a linear functional \(L\) on polynomials of degree at most \(2d\), with \(L(1)=1\), \(L(f^2)\ge0\) for all \(\deg f\le d\), and \(L(g f)=0\) for every defining equality \(g=0\) and every monomial multiplier fitting in degree \(2d\). At \(d=1\), this is a positive-semidefinite moment matrix indexed by \(1\) and all individual bits. In particular, *all* affine equations in (1) are multiplied by *all* affine test polynomials. No additional degree-two inequalities for products of unrelated bit literals are being imposed. The standard linear bounds \(0\le x\le1\), if included, at this order require just \(0\le L(x)\le1\) and our examples meet them.

## 2. The exact one-row calculation

Let \(k\ge2\), \(W=2^{k-1}\), \(S=W-1\). For one binary list of length \(k\), the system consisting of the Boolean equalities and the affine equation \(\operatorname{bin}(\mathbf x)=\tau\) has a degree-two moment solution exactly for
\[
                        \tau\in[0,S]\ \cup\ [W,W+S].              \tag{2}
\]
The statement includes nonintegral \(\tau\); it is about moments, not integer assignments.

To see why, use Gram vectors \(v_i=a_i e+w_i\), where \(e\) is the unit vector for the constant 1 and \(w_i\perp e\). Boolean diagonals give \(a_i=L(x_i)\in[0,1]\) and \(\|w_i\|^2=a_i(1-a_i)\). The affine equation times every affine test is equivalent to \(\sum_i2^i v_i=\tau e\). Put \(T=\sum_{i<k-1}2^i a_i\). The lower bits have total weight \(S\), and Cauchy--Schwarz gives
\[
        \left\|\sum_{i<k-1}2^i w_i\right\|^2\le T(S-T).
\]
The weighted high-bit orthogonal component must have square norm
\((\tau-T)(W-\tau+T)\). The difference between the right side of the first bound and this last quantity is
\[
                   (S+W-2\tau)T-\tau(W-\tau).                  \tag{3}
\]
For \(S<\tau<W\) it is negative at both \(T=0\) and \(T=S\), hence throughout \([0,S]\), giving infeasibility. Outside \([0,S+W]\), expectations alone give infeasibility.

For \(0\le\tau\le S\), put
\[
 T=\frac{\tau(W-\tau)}{S+W-2\tau},\qquad a=T/S,\qquad b=(\tau-T)/W.
\]
The denominator is positive, \(0\le T\le\tau\le S\), and (3) vanishes. Take all lower-bit vectors equal to \(a e+u\), with \(u\perp e\) and \(\|u\|^2=a(1-a)\). Take the high-bit vector \(b e-(S/W)u\). The vanishing of (3) gives its required squared orthogonal length \(b(1-b)\); the weighted vector sum is \(\tau e\). For \(W\le\tau\le W+S\), apply the construction to \(W+S-\tau\) and complement each bit vector \(v\) to \(e-v\). Gram entries are rational for rational \(\tau\), since all components in the \(u\)-direction are rational multiples and its squared norm is rational. This proves (2). For \(k=1\) the only feasible targets are 0 and 1, also the two degenerate intervals in (2).

## 3. Simultaneous false moments for the square tables

Put \(Q_{\max}=\max\mathcal Q\). Assume \(A\ge Q_{\max}-1\), \(U-A\ge Q_{\max}\), and \(V_Q\ge2\) for every row. For all but at most
\[
                           Q_{\max}+2\sum_{Q\in\mathcal Q}(Q+1) \tag{4}
\]
of the integers \(s_0\in[A,U]\), there is a rational degree-two moment solution with **every sum bit deterministic**, encoding exactly \(s_0\).

Choose an arbitrary single \(r_Q\in R_Q\) in each row and fix its selector to 1 and the others to 0. Discard at most \(Q_{\max}\) integers at the upper edge so that \(s_0\le U-Q_{\max}\). The targets
\[
                    \tau_Q=(s_0-r_Q)/Q,\qquad V_Q-\tau_Q
\]
for the quotient and slack lie in \([0,V_Q]\): the lower bound uses \(s_0\ge A\ge Q-1\), and the upper bound uses \((U-Q)/Q\le V_Q\). The least bit length in the encoding has \(V_Q\le W+S\). Equation (2) can now fail for one of those two targets only when \(s_0\) lies in one of two open intervals of length \(Q\). Discarding those for every row accounts for (4).

For any remaining \(s_0\), set the sum and window-slack bits to their corresponding fixed 0/1 vectors, and put the residual directions \(u\) of the quotient and slack constructions in mutually orthogonal spaces, sharing only \(e\) between every block. Each affine equality is exactly zero as a vector, so all its permitted multiples vanish as moments. The diagonals obey Boolean equations, and the fixed one-hot selectors obey pairwise exclusion. The resulting Gram matrix is positive semidefinite, with rational entries. This is the promised certificate. Its sum-bit block, including the constant 1, has rank one, irrespective of whether \(s_0\) is a valid residue-table survivor.

For the pinned local-square theorem, \(L\) is the input bit length, the number of rows is at most \(L^{32}\), and \(Q\le L^{128}\). Thus the right side of (4) is polynomial in \(L\), whereas \(U-A\) grows on the scale \(\sqrt N\). Its hypotheses hold for sufficiently large \(N\). In the unique-survivor cases (distinct odd balanced primes outside the theorem's exceptional set), all but at most one of the pseudomoment values in this construction are false. The same conclusion holds if one restricts \(s\) to even integers: use the least even endpoint at least \(A\) and the greatest even endpoint at most \(U\), and scale the two window bit lists by 2. The construction fixes the valid sum/slack bits before handling the row relaxations, and half the window still has exponential size. This does not require computing the true survivor or any prime factors.

Bit accounting: there are \(O(L+\sum_Q (|R_Q|+L))\) bits, and row exclusions are at most \(\sum_Q |R_Q|^2\); both are polynomial in \(L\) for the pinned family. The rational Gram entries have polynomial bit length by the displayed formulas (in fact \(O(L)\) bits per entry for this construction). The negative result is therefore not about numerical precision or an expansion to an exponential SDP. It uses only the specified local tables and their stated width.

## 4. What higher-order checks or rank-one readout do say

If the **entire** degree-one-indexed moment matrix has rank one, its Boolean diagonals force every bit mean to be 0 or 1: \(L(x^2)=L(x)^2=L(x)\). The affine and exclusion equalities then hold at that assignment, whose \(s\) is checked by the original table memberships. The proof of Section 3 shows why a rank-one sum-bit submatrix is not sufficient. There is no guarantee here that a relaxation will produce a fully rank-one feasible matrix.

For a **single affine binary list pinned to a scalar** \(\tau\), degree four is already exact. In degree four all pair-literal products, such as \(x_i x_j\) and \((1-x_i)(1-x_j)\) for distinct bits, have nonnegative moments: in this truncation their squares reduce to the same products by the Boolean ideal. If \(\tau<W\), multiply the pinned affine equality by the high bit. The contribution \((W-\tau)L(x_{\rm high})\) and all contributions of the lower-bit products are nonnegative, so \(L(x_{\rm high})=0\). If \(\tau>S\), multiply the negative of that equality by \(1-x_{\rm high}\); in terms of lower-bit complements the contribution \((\tau-S)L(1-x_{\rm high})\) and all others are nonnegative, so \(L(x_{\rm high})=1\). In the open middle gap these contradict each other. Otherwise one bit is forced. Positivity of the degree-two moment matrix implies that a bit of mean 0 or 1 can be replaced by that constant in all first- and second-moment tests, by Cauchy--Schwarz on its centered square. Repeat the two tests on the lower bits. Induction proves that \(\tau\) must be an integer in the binary range. Consequently the false solutions in Section 3, which hold both \(s\) and the selectors deterministic, cannot be extended to degree four while preserving their lower moments.

For the **actual row-table model**, fixed \(s=s_0\) is already testable at **degree four even without fixed selectors**. The key additional property is that every row lists canonical residues \(0\le r<Q\); the candidate quotient targets for that row all differ by less than 1.

In detail, write \(s_0=Qk+r_0\) with \(0\le r_0<Q\), and let \(t_Q\) have \(b\) bits. Then \(0\le k\le V_Q\), so its binary expansion fits. With \(s\) fixed, (1) makes \(t_Q\) equal as a moment-tested affine expression to \(\sum_r (s_0-r)y_{Q,r}/Q\). Proceed from the highest quotient bit to the lowest. After fixing earlier bits to those of \(k\), let \(k'\) be its still-unread suffix and \(t'\) the corresponding expression of the remaining bits. The expression for \(t'\) is now \(\sum_r (k'+(r_0-r)/Q)y_{Q,r}\). Every listed target lies strictly between \(k'-1\) and \(k'+1\). Let \(W\) be the current high-bit weight and \(x\) its bit. If \(k'\le W-1\), all the targets are strictly below \(W\). Testing with \(x\), positivity of both \(L(x_i x)\) and \(L(y_{Q,r}x)\) shows that \(WL(x)\) cannot be positive: the former bounds \(L(t'x)\) from below by \(WL(x)\), and the latter bounds it above by a fixed multiple of \(L(x)\) strictly smaller than \(W\). Thus \(L(x)=0\). If \(k'\ge W\), all those targets are strictly above \(W-1\). Testing with \(1-x\), and using nonnegative complements, gives \(L(1-x)=0\), since the lower-bit weights sum to \(W-1\). As above, a forced bit can be replaced by its constant in the remaining affine tests. Induction gives \(t_Q=k\) as an affine moment identity. Hence, for \(R=\sum_r r y_{Q,r}\),
\[
        0=L((R-r_0)^2)=\sum_r(r-r_0)^2 L(y_{Q,r}).
\]
The equality on the right uses one-hot exclusion and Boolean diagonals. Since the selector means are nonnegative and sum to 1, this requires \(r_0\) in the row. Repeat across rows. The exact degree-four conclusion with fixed \(s\) uses the canonical range assumption, not just arbitrary affine equality with integer coefficients.

There is a small quantitative version for an **exactly feasible** degree-four moment functional, without assuming \(s\) fixed. If a specified integer \(s_0\) in the window fails some row, then
\[
             L((s-s_0)^2)^{1/2}\ \ge\
                   \left(\prod_{i=0}^{b-1}(1+Q\,2^i)\right)^{-1}
             \quad\text{for that row}.                          \tag{5}
\]
To prove this, write \(k_i\) for the suffix of \(k\) through bit \(i\), and write \(k^{(j)}\in\{0,1\}\) for its digit at position \(j\). While descending the bits, use the affine error expression
\[
 E_i=s-s_0-Q\sum_{j>i}2^j(x_j-k^{(j)}),\qquad
 Q\,t'_i=Q\,k_i+\sum_r(r_0-r)y_{Q,r}+E_i.
\]
All identities here are used only in allowed moment tests. The same two high-bit tests yield \(L(\text{wrong bit})\le |L(E_i\,\text{wrong bit})|\): the earlier strict margin, after multiplying by \(Q\), is at least 1 because all involved scalar numerators are integers. The wrong-bit literal is \(x_i\) if \(k^{(i)}=0\) and \(1-x_i\) otherwise. By Cauchy--Schwarz and its Boolean square equality, its moment norm is at most \(\sqrt{L(E_i^2)}\). Applying the triangle inequality in this moment seminorm to \(E_{i-1}=E_i-Q2^i(x_i-k^{(i)})\) bounds the growth by \(1+Q2^i\). After the last step, the row equality gives \(E_{-1}=R-r_0\) in this seminorm. Its square moment is at least 1 if the row omits \(r_0\), by the selector variance formula just proved. Combining the bounds yields (5). The product in (5) has \(O(b\log(Q+1)+b^2)=\operatorname{poly}(L)\) bits for this panel. This is a sufficient readout check on moments already known to satisfy the constraints exactly, not a guarantee of a small variance in an unpinned SDP or of numerical exactness.

**No unpinned global exactness or selection is proved at degree four or eight.** Lower-order infeasibility after pinning an explicitly chosen guess does not explain how to produce that guess efficiently.

## 5. Exact checks and scope

A small illustration, **not the full asymptotic modulus panel**, uses \(N=17201\), window \([263,393]\), and \(Q=(16,9,25,49,121)\). Direct square tables have the unique survivor 270. Pin \(s_0=272\); choose residues \((14,0,20,25,28)\). The quotient targets are \((129/8,272/9,252/25,247/49,244/121)\) and the \(V_Q\) are \((24,43,15,8,3)\). Both targets in every row, including the slack target, are in (2). These data and the rational formulas of Section 2 specify the full Gram matrix. It has size 144 and rank 11. Exact Schur elimination checks positive semidefiniteness; the 2,304 affine multiple tests and 1,635 selector exclusions all vanish. Three further synthetic tests with the same panel are \((N,s_{\rm valid},s_0)=(17819,276,278),(16799,264,266),(17869,274,280)\); take \(r_Q=s_{\rm valid}\bmod Q\) for those checks. Their matrices also have rank 11, and all 6,944 affine multiple tests and 4,633 exclusions pass. The scalar Gram formula and its excluded-gap inequality were additionally checked on 61,140 exact rational targets for binary lengths 1 through 9 and denominators \(2,3,4,5,7,9,13,17\). The integer margin used by the degree-four proof was checked on 113,483 cases throughout \(2\le Q\le65\), \(0\le s_0\le400\), for every quotient bit in the binary representation of \(0,\ldots,\lfloor400/Q\rfloor\).

The local arithmetic model is the pinned isolation result; Hittmeir's [*Integer factorization as subset-sum problem*, §5](https://arxiv.org/abs/2205.10074v2) is prior for grouping local residue choices via a different integer representation. We use the usual degree convention for moment relaxations, as in [Lasserre's original hierarchy](https://doi.org/10.1137/S1052623400366802). The increment here is the exact binary affine calculation, simultaneous degree-two gap for this specific explicit-table encoding with sharp quotient bounds, and the precisely limited pinned higher-order checks. Different gate encodings, extra constraints and higher-order unpinned relaxations are not covered. No hardness of unrestricted sum-of-squares methods or any factoring algorithm is claimed.
