# Local norm incompatibility eliminates the entire cubic-transfer residual

Zhang, Yongxian

On the selected determinant-49, no-Fano rank-42 N333=412, (M,S)=(0,1), E=C212, u=35, one-extra-station, real seven-mode face, it is impossible that the actual transfer B has rank three. Together with the [whole inertia result](https://github.com/mxym/math/commit/9b382455230627bd33ffb797745927639b919e5c), its rank must therefore be **4,5,6 or 7**, with L of inertia (2,5) and determinant −33614. This says neither that these possibilities are realized nor that the graph is impossible.

## 1. Cubic and four-dimensional kernel

Use the notation of the linked result and its predecessor: G is the positive Gram in the primitive native seven-plane Λ=W∩Z^99, with D=det G≥191804860. B is integral, G-self-adjoint, B²−49I=LG. Suppose rank B=3, leaving a primitive four-dimensional integral kernel with basis U and Gram J=UᵀGU/7. This J is even positive, of minimum at least four, and distinct square-four axes have absolute product at most one. Also det J≥80 and 7 det J divides |e₃|, by the [zero-kernel characteristic minor theorem](https://github.com/mxym/math/commit/6d0509ef8f07de342ae64ffed45e791cb8574a7b). The signed determinant of an even four-dimensional Gram is 0 or 1 modulo four.

There are two absolute transfer roots >7, five <7; σ, the sum of squares of the five small ones, is <32 from the predecessor's product bound at σ=32. Thus the nonzero cubic factor Q=x³−hx²+e₂x−e₃ has |e₃|<(555/2)√32<1603. Enumerate each multiple of seven in that interval. Use h=14b−303 (19≤b≤25), e₂=(h²−555)/2, e₃ odd, 49 | 1+h+e₂+e₃, the D floor and the signed determinant identity V=−(−49)⁴Q(7)Q(−7)=33614 D as before. Keep the two outside roots by integer shifted sign variations and require the real Newton moment Gram positive semidefinite. After enforcing the divisibility and parity of det J above, the nine remaining (h,e₃,det J) are:
```
(-37,-1155,165); (-9,735,105); (-9,931,133); (-9,1127,161);
(5,-1211,173); (5,-1015,145); (5,-819,117); (5,-623,89); (5,651,93).
```

## 2. All genuine short kernel Grams

For any of these determinants choose projected-shortest, size-reduced integral basis of J, with squared orthogonal lengths b_i and size coefficients ≤1/2, hence b_(i+1)≥3 b_i/4. In dimension four Hermite gives determinant ≥minimum⁴/4, so minimum six is impossible; b₁=4. Then 4(3/4)³ b₂³≤173 gives b₂<4.7; the lifted second vector has even square ≤b₂+1<6 and hence four. Its product with the first is ≤1 in magnitude. Thus 15/4≤b₂≤4, and (4 b₂)(3/4)b₃²≤173 gives b₃²≤692/45<16. The third lift has even square ≤b₃+(b₁+b₂)/4<6 and again equals four. All three mutual products lie in {−1,0,1}; their Gram determinant is ≥50 (direct enumeration over 27 triples). So b₄≤173/50 and the fourth lift has squared norm ≤b₄+(b₁+b₂+b₃)/4<7, hence four or six. A square-four fourth basis vector has all products bounded by one; a square-six vector has all products bounded by three by testing its sum and difference with square-four basis vectors.

The checker exhausts precisely 3³(3³+7³)=9990 matrices in this containing box, verifies all vectors of norm at most four via the inverse-Gram bound, and tests every pair of shortest vectors. Of these, 264 labelled matrices survive. In all cases the four unoriented shortest vectors make an integral basis; canonical signed permutations yield just the one Gram below:
```
J = [[ 4,-1,-1,-1],
     [-1, 4,-1,-1],
     [-1,-1, 4, 1],
     [-1,-1, 1, 4]],  det J=165.
```
Its only cubic from the preceding screen is Q=(x+15)(x²+22x+77), D=236642560. This one does pass the real-root and ordinary determinant tests; the contradiction is genuinely further arithmetic.

## 3. The norm of the rational simple eigenline

Let w be a primitive integral graph vector spanning the −15 line, and N=wᵀw its positive squared norm in graph coordinates. The physical integer symmetric matrix K commutes with the integer symmetric transfer Δ; K vanishes off W, equals B²−49I there in native coordinates, and the action of Δ there is B. Consequently
```
K Δ (Δ²+22Δ+77I) = 73920 wwᵀ/N,
73920 = 176·15·28 = 165·64·7.
```
Indeed the scalar on w is (225−49)(−15)(−28), and all other modes are killed. The gcd of all products w_i w_j is one, so N divides 73920. Saturation identifies w with a primitive native coefficient vector v in Λ; it stays nonzero modulo seven. Bv=−15v≡−v mod seven, while B annihilates the radical of G at seven. Hence v has nonzero class in the anisotropic native binary quotient and N=vᵀGv is nonzero modulo seven. N is even.

The rational symmetric form T=L⁻¹ in native coefficient coordinates is unimodular integral over Z_p at each odd prime p≠7, since det L=−2·7⁵. It is B-self-adjoint: GB=BᵀG implies BG⁻¹=G⁻¹Bᵀ, and L=(B²−49I)G⁻¹ then gives BL=LBᵀ. Also G=T(B²−49I), so
```
      UᵀTU = −J/7,                   vᵀTv = N/176.
```
In particular 11 divides N since the second value is 11-integral.

## 4. The same norm must have opposite two-exponent parities

Work at p=3 and then 5. The polynomials x(x+15) and x²+22x+77 have unit resultant at either p, since the latter takes the values 77 and −28 at 0 and −15. Bézout over Z_p therefore splits off, orthogonally for T, the unimodular rank-five summand ker(B(B+15I)) containing exactly the zero and −15 rational eigenspaces. The squared Gram of its primitive zero eigensublattice is −J/7. Choose a principal ternary Gram J₃ of determinant t prime to p: take t=50 at 3 and t=54 at 5 (the four principal three-minors are 50,50,54,54). Splitting off this ternary unimodular summand leaves a *unimodular binary plane*. In it a primitive generator u for the remaining zero-kernel direction has square
```
c=−165/(7t)
```
by the determinant quotient, taking the discarded basis vector minus its integral ternary projection. Primitivity follows also by splitting the primitive kernel U by its ternary direct summand. The primitive orthogonal line in the binary plane is exactly the −15 line v.

Complete u to a local basis (u,z), giving T-matrix [[c,b],[b,d]]. Here v_p(c)=1, so b is a unit because the binary plane is unimodular. Its determinant cd−b² is congruent to −b² mod p. The orthogonal line is generated by b u−c z (primitive since b is a unit), of square c(cd−b²). Thus the quotient of vᵀTv by c is a unit times a unit square with reduction congruent to minus a square. In particular v_p(N/176)=v_p(c)=1, and
```
            7t N/(176·165) = −(N/176)/c
```
is a nonzero square modulo p. Coupled with the norm divisor and 11|N, 7∤N this forces N=165·2^i with 1≤i≤6. At 3 the coefficient 7·50/176 is 1 mod 3, so i must be **even**. At 5 the coefficient 7·54/176 is 3 mod 5, and 2 and 3 are both nonsquares, so i must be **odd**. Contradiction. Only the cubic case is excluded here.

Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py` (NumPy, no optimizer or floating arithmetic).