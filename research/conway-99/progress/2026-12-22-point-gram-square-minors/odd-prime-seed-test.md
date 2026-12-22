# An odd-prime rejection test at a 43-dimensional partial Gram matrix

Zhang, Yongxian.

Let Q=27I−9A+J for an SRG(99,14,1,2), with even Seidel rank over F7 r. Use the [full-minor lattice argument](README.md): the rational column space has rank 44; its primitive integer lattice L has determinant 9·7^r, and its projector is P=Q/63. For every odd prime ell other than 3 and 7, L⊗Z_ell is unimodular of square determinant. Scale its bilinear form by the unit 63, still with square determinant (44 is even). The projected coordinate vectors Pe_i are integral in this local lattice, and their Gram on any index set I is exactly Q[I,I] in this scaled form.

Let |I|=43 and G=Q[I,I] be nonsingular. If ell has exact exponent one in det G, then G mod ell has rank 42, since valuation one gives 42 unit Smith factors and one with valuation one. The 43 generating vectors are linearly independent modulo ell: otherwise a change of their column basis in GL_43(Z_ell) puts the last one in ell·L, and factors of ell can be taken from both its Gram row and its column, forcing ell²|det G. Thus their mod-ell span W in the 44-dimensional nondegenerate space has dimension 43, with one-dimensional radical R=W⊥.

Pick a nonzero r0 in R. Choose v with (v,r0)=1, subtract ((v,v)/2)r0 to make v isotropic. Then span(r0,v) is a hyperbolic plane of determinant −1, orthogonal to a nondegenerate 42-space isometric to W/R. Since the 44-space has square determinant, the determinant class d of W/R must be −1 up to a square in F_ell. Equivalently, for any nonzero principal minor d of size 42 of G modulo ell,
```
                       (−d / ell) = +1 .
```
A failure excludes the seed immediately without enumerating far zeros or using Hasse–Minkowski.

**Three literal sample obstructions.** Use the six seed labels 0–5 from the square-screening program and its common pivot set I=(0,…,39,41,42,43). In each row take the 42-minor on I excluding index 43. The third column is (det G)/ell reduced modulo ell; it is nonzero, certifying valuation one (det G ≡0 mod ell in all rows). Last column is (−d)^((ell−1)/2) mod ell, computed by integer powering:
```
 seed  ell     detG/ell mod ell    d mod ell    Euler
    1    13                   6            6        12
    1   103                  67           68       102
    2   103                  94           18       102
    2 146291             146188        31748    146290
    5   127                 122           30       126
    5 878159             528015       464041    878158
```
Only the first obstruction per seed is needed, so the small primes 13,103,127 suffice. For exact reproduction with the public square-screening verifier imported as v:
```
I = list(range(40)) + [41,42,43]
for seed, ell in [(1,13), (2,103), (5,127)]:
    ne=v.skeleton(v.getgs((3,1,2)), v.examples[seed])
    G=[[27*(i==j)+1-9*((ne[i]>>j)&1) for j in I] for i in I]
    piv=v.bareiss_diag(G)
    det,d=piv[-1],piv[-2] % ell
    assert det % ell == 0 and det//ell % ell != 0 and d
    assert pow(-d, (ell-1)//2, ell) == ell-1
```
This addresses three specified 45-site near templates, not all rank-42 completions.