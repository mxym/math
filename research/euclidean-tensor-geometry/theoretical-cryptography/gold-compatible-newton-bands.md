# Newton bands for Gold-compatible spaces and the first three exponent offsets

For every odd dimension and every Gold exponent, a short interval contains all the possible intermediate coefficients of the image subspace polynomial. This gives an exact classification at the larger dimensions relative to the exponent, and an absolute exclusion above two thirds of the ambient dimension. The same method, completed by small exact determinant identities, classifies all dimensions for the first three exponent offsets (up to Frobenius reversal).

These are statements about abstract finite-field subspaces and Walsh zeros. They do not construct a deployed transformation or decide the Big APN problem.

## 1. Results

Let \(n\ge3\) be odd, \(K=\mathbb F_{2^n}\), \(1\le i<n\), \(\gcd(i,n)=1\), and \(k=\min(i,n-i)\). Let
\[
   F_i(x)=x^{2^i+1},\qquad \pi_i(x)=x^{-(2^i+1)}
\]
with value zero at zero. The map \(\pi_i\) is a permutation: any common divisor of \(2^i+1\) and \(2^n-1\) divides \(2^{\gcd(2i,n)}-1=1\). Say that \(U\) is compatible if \(U\) and \(\pi_i(U)\) are both binary linear spaces. This is the inverse orientation of [Chase and Lisoněk, Definition 3.2 and Problem 3.7](https://arxiv.org/abs/2110.15582): their compatible space is \(W=\pi_i(U)\), since their negative inverse power maps \(W\) to \(U\). Replacing \(i=n-k\) by \(k\) just applies an invertible Frobenius to \(W\) and leaves compatibility unchanged.

Write \(r=\dim U\) and use offset \(k\) to form \(W=\pi_k(U)\). For a compatible pair with \(r\ge1\), the monic subspace polynomial of \(W\) has support
\[
     P_W(X)=X^{2^r}+d_0X+\sum_{\lceil r/2\rceil\le j\le k,\ j<r}
                                 d_j X^{2^j},\qquad d_0\ne0 .    \tag{1}
\]
In particular:

* If \(r>2k\), the compatible spaces are precisely the scalar copies of \(\mathbb F_{2^r}\) when \(r\mid n\), and there are none otherwise.
* If \(r=2k\) and \(k\ge2\), there are none.
* If \(n\ge5\), no **proper** compatible space has \(r\ge2n/3\). Additionally there is no proper **odd** compatible dimension \(r\ge n-k\).
* If \(k\le3\), every compatible space of dimension \(r\ge3\) is a scalar subfield. Thus the answer to Problem 3.7 is negative for every exponent with \(\min(i,n-i)\le3\), building on the [two-dimensional classification](gold-ortho-rank-two-walsh-spaces.md) and the [cube classification](gold-cube-full-walsh-thickness.md). For arbitrary \(k\), other intermediate dimensions are not classified here.

A Walsh-zero space of \(F_i\) means an \(n\)-dimensional linear subspace of \(K^2\) containing only Walsh zeros and the origin; its thickness is the dimension \(r\) of its second projection. For every \(k\) and any \(r\ge3\) with \(r\mid n\), each scalar copy of \(\mathbb F_{2^r}\) used as that projection has exactly \(2^r\) lifts to Walsh-zero spaces. Therefore in every classified range \(r\ge3\) the total count is
\[
                     t_{n,i}(r)=2^r\frac{2^n-1}{2^r-1}\mathbf1_{r\mid n}, \tag{2}
\]
where counts in the exclusion ranges are zero. In particular \(t_{n,i}(n)=2^n\) for all odd \(n\) and all admissible exponents. Combined with \(t(0)=1\), \(t(1)=2^n-1\) and \(t(2)=2(2^n-1)\mathbf1_{3\mid n}\) from the previous results, (2) gives the full spectrum when \(k\le3\).

## 2. Reciprocal Newton sums

For \(r\ge1\) the normalized reciprocal polynomial of \(W\) is
\[
   \prod_{w\in W\setminus0}(1+X/w)
       =P_W(X)/(d_0X)=1+\sum_{j=1}^r e_j X^{2^j-1},
                \qquad e_r=1/d_0 .
\]
Subspace polynomials are linearized: this follows inductively on the dimension by adjoining one coset and using \(P_{V+\langle a\rangle}(X)=P_V(X)^2+P_V(a)P_V(X)\). Since \(W=\pi_k(U)\), its inverse roots \(1/w\) are the \((2^k+1)\)-st powers of the nonzero elements of \(U\). Let
\[
              p_j=\sum_{x\in U\setminus0} x^{(2^k+1)(2^j-1)} .
\]
The Newton identity at each odd index \(2^j-1\) gives
\[
              e_j=p_j+\sum_{1\le\ell<j} e_\ell\,p_{j-\ell}^{\,2^\ell}.  \tag{3}
\]
Indeed the only other possible nonzero elementary index is \(2^\ell-1\), and its partner is the power \(2^j-2^\ell=2^\ell(2^{j-\ell}-1)\). Signs are immaterial in characteristic two.

If the binary weight of a positive exponent \(v\) (or a positive congruent exponent modulo \(2^n-1\)) is less than \(r\), then \(\sum_{x\in U}x^v=0\). In binary coordinates on \(U\), the power is a product of at most that many Frobenius-linear forms, so no monomial after making the variables Boolean can use all \(r\) coordinates. Every other monomial sums to zero. The zero input contributes zero also in the original power. For \(j\le k\) the weight of \((2^k+1)(2^j-1)\) is \(2j\), from disjoint intervals. For \(j>k\) write the exponent as
\[
                    2^{j+k}+(2^j-1-2^k).
\]
Its weight is \(j\), since the second summand has exactly the lower \(j\) bits except bit \(k\). Thus for \(j<r\), only \(\lceil r/2\rceil\le j\le k\) can give a nonzero \(p_j\). From (3) induction first gives \(e_\ell=0\) for \(\ell<\lceil r/2\rceil\). For \(j<r\) the two lower indices in a cross term cannot both be at least \(\lceil r/2\rceil\), so \(e_j=p_j\), proving (1).

For \(r>2k\) there are no intermediate coefficients. With any nonzero root \(a\), the roots of \(X^{2^r}+d_0X\) are then exactly \(a\mathbb F_{2^r}\), so \(r\mid n\). The multiplicative power permutation and its inverse both send each scalar subfield to one, giving the classification of \(U\). If \(r=2k\), (1) allows only indices \(0,k,2k\), so its root set in the algebraic closure is stable under \(\mathbb F_{2^k}\)-scalars. Since all roots lie in \(K\) and there is a nonzero root, this requires \(k\mid n\), impossible for \(k\ge2\) under \(\gcd(k,n)=1\).

When \(r<n\) and \(r\ge n-k\), we have \(r>k\). In \(p_r\) the top bit \(2^{r+k}\) may be replaced by \(2^u\), \(u=r+k-n<k\). Adding this bit to \(2^r-1-2^k\) carries through exactly the run from position \(u\) to \(k-1\); the new positive exponent has binary weight \(2r-n<r\). Hence \(p_r=0\). If \(r\) is odd, both indices of a cross term in (3) again cannot reach \(\lceil r/2\rceil\), so \(e_r=0\), a contradiction.

## 3. The absolute dimension bound, including its boundary

Suppose \(r<n\) and set \(s=n-r\), \(l=\lceil r/2\rceil\). Let \(Q\) be the monic linearized subspace polynomial of \(P_W(K)\), a space of dimension \(s\). Its composition with \(P_W\) is monic of degree \(2^n\) and vanishes at every point of \(K\), so
\[
                           Q(P_W(X))=X^{2^n}+X .                 \tag{4}
\]
If \(s<l\), the coefficient of \(X^{2^s}\) on the left is exactly \(d_0^{2^s}\ne0\), since all other indices in (1) are strictly larger than \(s\) and the top term of \(Q\) has index \(s\). But \(0<s<n\), contradicting (4). This proves nonexistence for \(r>2n/3\).

At equality \(n=3l,r=2l,s=l\). Here \(l\) is odd and, for \(n\ge5\), is at least three. Comparing the indices \(1,\ldots,l-1\) in (4) makes all the nonconstant lower coefficients of \(Q\) vanish, since the only source is \(d_0\ne0\). Thus \(Q(Y)=Y^{2^l}+b_0Y\) with \(b_0\ne0\). Comparing the indices \(l+1,\ldots,2l-1\) now makes \(d_j=0\) in that range: the shifted index \(j-l\) is absent in (1). Therefore \(P_W\) has only indices \(0,l,2l\). Its roots in \(K\) form a two-dimensional plane over \(A=\mathbb F_{2^l}\) in the cubic extension \(K/A\). The preimage \(U\) is then also an \(A\)-plane: \(U\) is binary linear, and the power permutation and its inverse both preserve the scalar group \(A^\times\).

Scale \(U\) to have an \(A\)-basis \(1,a\) with \(a\notin A\); the corresponding image is still an \(A\)-hyperplane. By the nondegenerate trace pairing there is \(\gamma\in K^\times\) such that this hyperplane is \(\{z:\operatorname{Tr}_{K/A}(\gamma z)=0\}\). We can replace the exponent offset by its Frobenius reverse \(n-k\), which only transforms the image by Frobenius and preserves its being such a hyperplane. Choose the version \(k'=j+l b\) for which \(1\le j\le(l-1)/2\); this is possible since \(\gcd(k,l)=1\). Write \(q=2^l\), \(d=2^j\), \(a_t=a^{q^t}\), and \(\gamma_t=\gamma^{q^t}\), \(t\in\mathbb Z/3\mathbb Z\). Since \(a+x\in U\setminus0\) for all \(x\in A\), trace zero gives
\[
                   \sum_{t=0}^2\frac{\gamma_t}
                         {(x+a_t)(x+a_{t+b})^d}=0
                               \quad\text{for every }x\in A .    \tag{5}
\]
The three \(a_t\) are distinct and none is in \(A\). Over \(K\), multiplying by \(\prod_t (X+a_t)^{d+1}\) gives a polynomial of degree at most \(2(d+1)<q\) (also when \(l=3\)). By (5) it must vanish identically. But at each pole \(a_t\), exactly one rational summand has order at least \(d\ge2\), and the others have order at most one there. Its coefficient is nonzero. This contradiction rules out the boundary.

## 4. Completing offsets two and three

Offset one for odd \(n\) already follows from (1) in ranks at least three, and was independently handled in the cube note. Offset two leaves only \(r=3\) as an unclassified rank at least three. Offset three leaves \(r=3,4,5\). The following exact small coefficient checks suffice, uniformly in the ambient field.

Write the normalized reciprocal polynomial of the **source** as \(Q_U(T)=1+A T+B T^3+C T^7+D T^{15}+E T^{31}\), truncated after its degree \(2^r-1\). Its top coefficient is nonzero. With \(M=2^k+1\), the image reciprocal polynomial is
\[
      Q_W(Z)=\operatorname{Norm}_{K(Z)[T]/(T^M-Z)} Q_U(T).        \tag{6}
\]
After adjoining an \(M\)-th root \(T\) of \(Z\) and all \(M\)-th roots of unity, multiply \(Q_U(\omega T)\) over all \(\omega\). Each factor \(1+T/u\) becomes \(1+Z/u^M\) in this norm, exactly as required. Equivalently use the determinant of multiplication by \(Q_U(T)\) in the basis \(1,T,\ldots,T^{M-1}\). For a fully explicit coefficient rule, for every row \(v=0,\ldots,M-1\) choose an exponent \(a_v\in\{0,1,3,\ldots,2^r-1\}\). Keep the choices for which all \((v+a_v)\bmod M\) are different. Its contribution is the product of the chosen coefficients at degree \(\sum_v\lfloor(v+a_v)/M\rfloor\) in \(Z\); add these contributions modulo two. This rule is just the determinant in characteristic two and computes each table entry below. An even number of contributions to the same monomial cancels. Substitutions on a row of the table are conclusions from earlier rows of the same block.

| \(k,r\) | Forbidden \(Z\)-degree | Substitution before taking coefficient | Its coefficient |
|---|---:|---|---|
| \(2,3\) | 4 | none | \(B^2C^2\) |
| | 2 | \(B=0\) | \(A^3 C\) |
| \(3,3\) | 4 | none | \(A C^5+B^5C^3\) |
| | 5 | none | \(A^3C^6+A B^3 C^5+B C^6\) |
| \(3,4\) | 12 | none | \(B D^7\) |
| | 2 | \(B=0\) | \(A^3D\) |
| | 4 | \(A=B=0\) | \(C^3D\) |
| | 5 | \(A=B=C=0\) | \(D^3\) |
| \(3,5\) | 24 | none | \(D^2 E^6\) |
| | 23 | \(D=0\) | \(C^3 E^6\) |
| | 3 | \(C=D=0\) | \(B^9\) |
| | 1 | \(B=C=D=0\) | \(A^9\) |

Allowed exponents of \(Q_W\) are those in (1), shifted to reciprocal indices \(2^j-1\); in particular degree 3 for \((3,5)\) is forbidden by the Newton band, not just by linearized support. All the other listed degrees are excluded by (1) as well. These equations make \((3,4)\) impossible, and make \(Q_U\) a binomial for \((2,3)\) and \((3,5)\), giving a scalar subfield. For \((3,3)\), the fourth coefficient gives \(A=B^5/C^2\). After substitution the fifth coefficient, divided by \(C^6\), is \(B(z^2+z+1)\), \(z=B^7/C^3\). A root of \(z^2+z+1\) cannot lie in an odd-degree binary field. Therefore \(B=A=0\) and this is again the scalar-subfield case.

## 5. Exact subfield lifts

The usual Walsh-zero condition for \(b\ne0\) is
\[
                    \operatorname{Tr}_{K/\mathbb F_2}(a\,\pi_i^{-1}(b))=0.
                                                               \tag{7}
\]
Indeed the polar form of \(x\mapsto\operatorname{Tr}(b x^{2^i+1})\) has unique nonzero radical vector \(u\) with \(bu^{2^i+1}=1\); the polar condition equivalently says \((bu^{2^i+1})^{2^i-1}=1\). The quadratic takes value \(\operatorname{Tr}(1)=1\) at \(u\). The squared Walsh sum, grouped by translations of the input, has support precisely when \(\operatorname{Tr}(au)=1\), proving (7). The whole horizontal space is allowed after adjoining the origin.

For a subspace with vertical projection \(S\) of dimension \(r\), its horizontal kernel is \(P^\perp\) for an \(r\)-dimensional \(P\subset K\) under the trace pairing. Equation (7) on every element of each affine horizontal fiber forces \(\pi_i^{-1}(S)=P\), by dimensions and bijectivity. Conversely, over this compatible pair the lifts correspond to bilinear maps \(\Psi:S\times P\to\mathbb F_2\) such that \(\Psi(\pi_i(u),u)=0\) for all \(u\in P\). To see this, the fiber over \(b\) is the coset of \(P^\perp\) whose trace functional on \(P\) is \(\Psi(b,\cdot)\). This is the special case here of the general [projected Walsh-space criterion, Theorem 8](https://arxiv.org/html/2611.10269v1).

If \(P=aL\), \(L=\mathbb F_{2^r}\), identify \(P,S\) with \(L\) by their scalar factors. Any transported bilinear map then has a unique representation \(\operatorname{Tr}_{L/\mathbb F_2}(b\,A(t))\) with \(A(t)=\sum_{j=0}^{r-1} c_j t^{2^j}\) an arbitrary linearized map. This identification uses the internal trace on \(L\), not a choice of an ambient complement. Reduce \(i\) modulo \(r\) and, if necessary, use a Frobenius on the first coordinate to take \(1\le h<r/2\) for the induced offset. The condition becomes
\[
             \operatorname{Tr}_{L/\mathbb F_2}
                    \left(\sum_{j=0}^{r-1}c_j t^{2^j-2^h-1}\right)=0
                                  \quad(t\in L^\times).          \tag{8}
\]

Multiplication of exponent residues modulo \(2^r-1\) by 2 is cyclic binary rotation. For \(j=0,h\) the residues \(-2^h\) and \(-1\) lie in one orbit, both of weight \(r-1\). For \(j>h\), the residue has ones in the first \(j\) positions except bit \(h\), of weight \(j-1\). For \(1\le j<h\), it is the complement of the bits in positions \(j,\ldots,h-1\) and position zero, of weight \(r-h+j-1\). Within each of the two ranges these weights are distinct. Equal weight across ranges is possible only at upper index \(r-h+j\). The lower-index pattern has an unbroken run of \(r-h\) ones. In the matching upper pattern the two possible runs have lengths \(h\) and \(r-2h+j-1\), both strictly less than \(r-h\). Thus those orbits do not meet. Finally every string in this discussion is nonconstant and has at most two circular runs of ones. A proper period in odd length \(r\) would repeat it at least three times and create at least three runs, so all the orbits have length \(r\).

Expanding the trace in (8) now gives \(r-1\) mutually independent full exponent orbits. On each full orbit an arbitrary coefficient contributes an injective \(r\)-dimensional family of functions on \(L^\times\), from uniqueness of polynomial coefficients on that multiplicative group. The rank of (8) is therefore \(r(r-1)\), leaving an \(r\)-dimensional space of bilinear maps. Concretely only coefficients \(c_0,c_h\) can survive and they satisfy \(c_h=c_0^{2^{r-h}}\). There are \(2^r\) lifts. There are \((2^n-1)/(2^r-1)\) scalar copies of \(L\), since its nonzero scalar stabilizer is \(L^\times\). This proves (2).

Chase and Lisoněk's Proposition 3.4 already constructs scalar-subfield compatible spaces, and their Proposition 4.3 constructs a family of subfield lifts. Here (1), the absolute and endpoint exclusions, and the small-offset completion give converses on the stated ranges; the exponent-orbit computation exhausts all the lifts on each scalar subfield. The original Problem 3.7 for larger offsets and smaller or intermediate ranks is not claimed solved.
