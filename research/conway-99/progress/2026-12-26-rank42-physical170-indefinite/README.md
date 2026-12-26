# At physical price 170 the four-dimensional frame defect is indefinite

Zhang, Yongxian

Assume the selected no-Fano rank-42 determinant-49 N333=412, (M,S)=(0,1) physical station face. At E=tr K=170 the [exact-rank theorem](https://github.com/mxym/math/commit/1cd23a808cd7bdc2e28196001a74a7c43f9d652b) proves rank_R K=4. We show **K is not positive semidefinite**: it has at least one positive and at least one negative eigenvalue, despite its nonnegative diagonal. In particular F=QQᵀ must have a true −4-space eigenvalue strictly between 49 and 63, and another outside the closed interval, on this subcase. No entire E=170 or C=170 face is excluded here.

Take a saturated integral basis H of the image of K, G=HᵀH, and write K=HLHᵀ with integral symmetric L, by the [primitive-basis argument](https://github.com/mxym/math/commit/587a3c7630e0891268ab0cbca1b90d3e18138ab1). Modulo seven H has an integral left inverse after reduction, and K≡ΦΦᵀ has rank two. Hence the 4×4 L has modular rank two and det L is a nonzero multiple of 49 (Smith normal form). The product of the four nonzero real eigenvalues of K is det L·det G.

Here is a strict physical improvement on the ordinary four-dimensional determinant floor. Let a be the least squared length in the lattice with basis H, and select a shortest vector q. It is primitive; orthogonal projection along q gives a ternary lattice, with Gram determinant det G/a. The [actual short-field results](../2026-12-25-rank42-n412-global-022-angular-frame/) say a≥22, 24 is absent, and two distinct unoriented fields of square 22 have absolute product at most 9. Fields have even square by neutrality. Lift any nonzero projected vector to h with |h·q|≤a/2 by subtracting integral multiples of q. If a=22 and h²=22 this gives projected square at least 22−9²/22=403/22, since q,h are independent. If a=22 and h²≥26, the floor is instead 26−11²/22=41/2, which is larger. If a≥26 then the projected square is at least 3a/4. The ternary determinant bound below proves
```
 det G ≥ min(22·(403/22)³/2, 26·(3·26/4)³/2)
       = 65450827/968 > 67614.
```
If K were positive semidefinite, L would be positive definite and det L≥49. But the arithmetic-geometric mean applied to the four positive eigenvalues gives
```
 49·22·(403/22)³/2 ≤ det L·det G ≤ (170/4)⁴,
```
which is false (left >3,313,110; right <3,262,540). Positive trace rules out negative semidefiniteness as well. On the real −4 space K=(F−56I)²−49I, giving the stated F eigenvalue interpretation.

**Elementary ternary determinant lemma.** Any ternary Euclidean lattice of minimum squared length m has Gram determinant ≥m³/2. Choose a basis minimizing the sum of its squared lengths, and sort its diagonal Gram entries a≤b≤c. Write f,e,d for products of pairs 12,13,23. One-vector basis replacements give 2|f|,2|e|≤a and 2|d|≤b. If fed≥0, the three absolute normalized products x=|f|/√(ab), y=|e|/√(ac), z=|d|/√(bc) lie in [0,1/2]. The normalized determinant 1−x²−y²−z²+2xyz is separately concave, and its minimum over the cube is at least 1/2 by the eight endpoints.

If fed<0, orient f,e positive and d negative. Replacing v₃ by v₃−v₁+v₂ shows f+e+|d|≤(a+b)/2. For A=a/b, u=2f/a, v=2e/a, w=2|d|/b we have u,v,w≤1 and A(u+v)+w≤1+A. For an upper bound on four times the normalized determinant deficit, replace c by b in all denominators; this gives A(u²+v²)+w²+Auvw. If u+v≤1 the expression is at most 1+A. Otherwise write t=u+v−1; then uv≥t and w≤1−At. At fixed sum the expression increases with w and decreases with uv, giving at most A(1+t²)+(1−At)²+At(1−At)=1+A−At+At²≤2. In all cases det≥abc/2≥m³/2.

Run `python -I -B verify.py` for the exact numerical comparisons; the proof itself is analytic.

Independent exact standard-library replay: PASS.
