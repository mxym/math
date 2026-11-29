# Exact orthogonal maps of open occurrence-two Boolean phase gadgets

An unrestricted positive proof of \(P=BQP\) via [occurrence-two signed gaps](FactorOccurrenceTwoGapSign.md) would need a way to preserve the ordinary decision gap while reducing the degree of variable reuse. Here we characterize the exact local unitary version of such a rewrite. The result extends the [open-port obstruction](FactorOccurrenceTwoOpenPortDisk.md) from selected gates to **every** real orthogonal gate or block.

**Theorem.** Let \(S(b,a)\) be the open tensor of an occurrence-two real Boolean monomial-phase gadget, with \(n\) specified input bits \(a\) and \(n\) specified output bits \(b\), all distinct ports. As in the open-port note, each external bit occurs at most once and each summed internal bit at most twice. Suppose \(S\) is a nonzero scalar times a real orthogonal matrix \(U\). Then, up to an overall sign, \(U\) is a wire permutation with \(I\) or \(H\) on each wire. Conversely all such maps admit these gadgets up to scalar. There is no bound on the size, degree of the monomials, cycles, or internal rank of the gadget.

In particular no entangling real orthogonal gate has such a local implementation, even if the gadget is not built one-to-one from the original primitive gates. This is not an obstruction to preserving just one terminal readout instead of the full block matrix.

## 1. The fixed rotation makes the matrix nonnegative

Use the notation of the [open-port disk theorem](FactorOccurrenceTwoOpenPortDisk.md). Across any one input port, the two slices of \(U\) are orthogonal and have equal positive squared Euclidean norm \(2^{n-1}\): sum the inner products of the distinct columns with all complementary input bits fixed. The same holds for output ports by orthogonality of the rows. Thus there is no separated one-port factor. Its port polynomial is nonzero on \({\cal D}^{2n}\), where \({\cal D}=\{z:|z-1|<\sqrt2\}\).

Write \(c=\cos(\pi/8),\,s=\sin(\pi/8)\) and
\[
             R=\begin{pmatrix}c&s\\-s&c\end{pmatrix}.
\]
In the rotated coordinates,
\[
 R^{\mathsf T}(1,z)^{\mathsf T}
      =(c-sz)(1,w)^{\mathsf T},\qquad
 w=\frac{s+cz}{c-sz}.
\]
This maps \({\cal D}\) bijectively to \(\{w:\Re w>0\}\): the numerator of \(\Re w\) over the denominator \(|c-sz|^2\) is \(sc(1+2\Re z-|z|^2)\). The inverse is \(z=(cw-s)/(sw+c)\), with nonzero denominator on the indicated half-plane. The only zero of \(c-sz\) is the real right endpoint of \({\cal D}\). Consequently if
\[
              A=(R^{\otimes n})^{\mathsf T} U R^{\otimes n},
 \qquad
              F_A(u,v)=\sum_{a,b}A(b,a)\prod_j u_j^{a_j}\prod_k v_k^{b_k},
\]
then \(F_A\) is nonzero on the product of \(2n\) open right half-planes. This is an ordinary multiaffine operator symbol in the sense of the [stability-preserver framework of Borcea and Brändén](https://arxiv.org/abs/0809.0401); the next argument derives the required orthogonal classification directly.

On the strictly positive real point set, this real polynomial has constant sign. Given any chosen monomial, send each included variable to a common large positive number \(L\), each excluded variable to \(1/L\), and divide by \(L\) raised to the degree of the chosen monomial. Its coefficient is the limit, because every other monomial loses at least one power. After possibly multiplying the entire matrix by \(-1\), all entries of \(A\) are therefore nonnegative. Nonnegative orthogonal columns have disjoint supports; since there are as many unit columns as coordinates, each has exactly one positive entry, equal to one. Thus \(A\) is a permutation matrix, with permutation \(\sigma\) of the Boolean cube.

## 2. Stability forces a cube automorphism

Fix an input bit position \(j\) and all other input bits, and let the two selected inputs be \(a_0,a_1\) with bit \(j\) equal to \(0,1\), respectively. For every input variable other than \(u_j\), set it to \(L\) if the prescribed bit is one and to \(1/L\) if it is zero, and divide by the fixed power of \(L\) counting those ones. Then as \(L\to\infty\) the polynomial in \(u_j\) tends coefficientwise to
\[
                v^{\sigma(a_0)} + u_j\, v^{\sigma(a_1)} .
\]
Suppose that the two outputs differ in at least two positions. Put \(q=e^{i\pi/3}\). Select two of those positions. At a selected position put \(v_k=q\) if \(\sigma(a_0)_k=1\) and \(v_k=\bar q\) if \(\sigma(a_0)_k=0\). Set every other \(v_k=1\). All these values have positive real part, and the ratio \(v^{\sigma(a_0)}/v^{\sigma(a_1)}\) is \(q^2\). The limiting affine polynomial in \(u_j\) has a simple root \(u_j=-q^2=\bar q\) strictly in the right half-plane. For finite sufficiently large \(L\), the linear coefficient is nonzero and the root converges to this value, so it also lies in the same open half-plane. This contradicts stability. Hence \(\sigma\) sends each cube edge to a cube edge. Bijectivity then preserves all graph distances (the induced injective map on edges of the same finite graph is surjective).

For clarity, translate \(\sigma(0)\) to zero using fixed output bit flips. The images of the unit vectors then permute the coordinates. The weight of a vector and its distances to each unit vector recover each coordinate, proving that these fixed flips and the coordinate permutation determine the entire map. Undoing \(R^{\otimes n}\) leaves the coordinate permutation unchanged and takes each single-bit swap to \(RXR^{\mathsf T}=H\). Conversely a sign matrix \(K=\sqrt2\,H\) is one quadratic monomial, and two in series give \(2I\) with one summed variable of occurrence two; disjoint wires and reordering realize the whole stated class.

## 3. Stability of the adjacency extraction under column error

The cube step has a quantitative version not depending on \(n\). Let \(B\) be any matrix whose polynomial symbol \(F_B\) as defined above is right-half-plane zero-free, without any orthogonality assumption. If \(B\) is within \(1/8\) of a permutation \(P_\sigma\) in the induced column-\(\ell_1\) norm (maximum absolute column sum of the difference), then \(\sigma\) is a cube automorphism.

Indeed, after the same specialization and limit, the coefficients of \(1,u_j\) are sums from the columns \(a_0,a_1\) of \(B\), respectively. At the selected output values all output monomials have modulus one, so each of these coefficients is within \(\delta=1/8\) of its earlier value, which has modulus one. The perturbed linear coefficient has modulus at least \(1-\delta\). The root differs from the earlier \(\bar q\) by at most \(2\delta/(1-\delta)=2/7<1/2\), smaller than the real part of \(\bar q\). Finite \(L\) again gives an actual zero. This assertion uses the stated column norm; it is not a dimension-independent bound from operator norm alone.

## Scope

All conclusions concern exact or specified norm close full-boundary maps in an explicit local phase syntax, with the same input and output basis. They do not exclude arbitrary phase gadgets, a global change of representation, conditional decoding, or a nonlocal rewrite preserving only one accepting event. In particular they do not prove any class separation or a general BQP simulation. The basis rotation and restricting to two complementary columns expose why the same disk excludes even non-diagonal entangling gates.

Run the companion verifier in ordinary Python mode for exact conjugation, cube enumeration, and half-plane witness checks.
