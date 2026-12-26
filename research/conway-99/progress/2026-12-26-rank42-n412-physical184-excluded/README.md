# Whole physical price 184 excluded on the 412 station face

Zhang, Yongxian

**Theorem.** On the selected rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) station face, the **physical** frame cost is at least **198**. Hence the true weighted angular inventory is W≥5445−2ab≥3933. The separate radial price C is only known to satisfy C≥170. Neither this selected face nor the graph as a whole is excluded.

Assume E=184. By the [whole physical rank theorem](https://github.com/mxym/math/commit/3c5cfbbb18709f7263adefdf384bc32c076619f7), including C=170 with one nonminimum column, K=HLHᵀ has ordinary rank five; H is an integral basis of its saturated image, on a common container of at most 32 vertices. The positive Gram G=HᵀH and nonsingular symmetric L both have even diagonals, and mod seven rank two. The nondegenerate quotient of each is the binary dot form over F₇. For G this is the actual native residue pairing; for L use L=CCᵀ as Φ=HC, CCᵀ has rank two. Thus det G and det L are divisible by 7³. They are even since their odd-dimensional mod-two reductions are alternating. Put B=(F−56I)|im K as before; B is integral and G-self-adjoint, B²−49I=LG, tr B²=429. Write k for the number of positive eigenvalues of L (equivalently K on its image).

## Five-dimensional determinant inventory, before restricting the signature

The following calculation is deliberately made **without** using the eigenvalues of K or an advance bound on det G. It exhausts all candidate G *in the interval* 0<det G≤3200000. No assumption is made about whether lattices above that interval exist. Its first consequence is the lower bound det G>2390000, valid even if det G were outside the interval. Only after this lower bound and the signature analysis below do we know that the entire physical domain was inside the interval.

Take a successively projected-shortest integral basis and size-reduce its lifts: the squared orthogonal lengths b_i have b_{i+1}≥3b_i/4, the Gram–Schmidt coefficients have absolute value ≤1/2. The shortest length squared a=b₁ is ≥22. By changing signs independently the first products of all the other basis vectors can be nonnegative. Write T for the 3×3 prefix, V for the 4×4 prefix and
```
 T=[[a,f,e],[f,b,d],[e,d,c]],     B₂=ab−f²,     D₃=det T, D₄=det V.
```
For 5×5 determinant bound M=3200000 the completion inequalities are
```
 3¹⁰a⁵≤4¹⁰M,     3⁶ B₂⁴≤4⁶ a³M,     27 D₃³≤64 B₂²M,
 3 D₄²≤4D₃M,     4aD₃≥3B₂²,     4B₂D₄≥3D₃².
```
These are just consecutive partial products of the 3/4 bounds. In general b_j^(6−j)≤(4/3)^((6−j)(5−j)/2)M/(b₁…b_{j−1}), while b₁…b_{j−1}≥22^(j−1)(3/4)^((j−1)(j−2)/2). Thus b₁,…,b₅ are below 36,31,28,31,77. The j-th Gram diagonal is ≤b_j+Σ_{i<j} b_i/4, so all implemented diagonal endpoints cover the true domain.

Use 0≤2f,2e≤a, 2|ad−ef|≤B₂. The fourth column products r=(g,h,j) obey the size reductions
```
 0≤2g≤a,       2|ah−fg|≤B₂,
 2|aB₂j−B₂eg−(ad−fe)(ah−fg)|≤aD₃.
```
Its diagonal l gives D₄=D₃l−rᵀadj(T)r. Already 7 divides every size-three minor, and 49 divides every size-four minor, by modular rank ≤2. All binary principal minors are squares or zero mod seven because the native quotient is the dot plane. These and size reductions give 513 ternary and 1,966 quaternary prefixes (overcoverage permitted).

For a fifth column write its first three products z=(g′,h′,j′) and fourth product k′. The same first three size reductions apply, then with v=adj(T)r,
```
                 2|D₃ k′−vᵀz|≤D₄ .
```
Modulo seven the four products (z,k′) lie in im V: the native residues of the four basis vectors span a subspace of the **anisotropic** dot plane, so the restriction to that subspace is nondegenerate and the fifth vector's pairings are pairings with its orthogonal projection to it. This remains true for prefix rank zero or one. Enumerate all 7^rank(V mod 7) images via pivot columns before the exact integer lifts. Put w=(z,k′). The final diagonal l′ fixes D=D₄l′−wᵀadj(V)w; the last necessary projection inequality is 4D₃D≥3D₄². The full form must have modular rank exactly two, D divisible by 686, and the binary minor restrictions.

At each stage apply only the short-field tests from the [rank-five theorem](https://github.com/mxym/math/commit/3c5cfbbb18709f7263adefdf384bc32c076619f7) to the tested basis combinations in {−1,0,1}^j up to sign: minimum a, absent 024, joint 030/032 cap one, distinct 022 pair products at most five, forbidden absolute 022×026 products 8–11 and 026×026 products 10–13. This gives 756 full labelled forms at exactly 16 different determinants. The smallest and largest in this domain are 2853760 and 3179610. Hence the claimed unconditional lower bound det G>2390000. No floating lattice reducer, optimizer or determinant list is used as an input.

## Trace bound and signature price

Each negative eigenvalue of LG=B²−49I has magnitude at most 49. The positive ones sum to at most 184+49(5−k), so
```
       det G·|det L| ≤ 49^(5−k) ((184+49(5−k))/k)^k .
```
There is at least one positive eigenvalue since the trace is positive. We always have |det L|≥686. We next justify |det L|≥1372 for k=2 or 3.

If |det L|=2·7³, the 7-primary discriminant group is (Z/7Z)³ by rank two mod seven; its 2-primary group is Z/2Z. Over Z₇ split L as U⊥7V with U a unimodular binary unit form, V unimodular ternary. The determinant of U is a square class, so the square class of det V is that of (det L)/7³=±2. The discriminant quadratic on the elementary 7 part is 1/7 times the ternary F₇ form with matrix (1/2)V⁻¹. Since 2 is square mod seven, the determinant character of this form is the sign character of ±2, +1 if det L>0 and −1 if det L<0. The normalized Gauss sum of a diagonal line coefficient a over F₇ (that is, the one-dimensional F₇ quadratic x↦ax²) is i·χ(a): its unscaled value at 1 has modulus √7, conjugate its negative since −1 is nonsquare, and positive imaginary part since sin(2π/7)+sin(4π/7)−sin(π/7)>0. Orthogonal multiplication therefore gives −i when det L>0 and +i when det L<0 for the 7 part. The order-two primary part has q(1)=±1/4, giving normalized Gauss sum exp(±2πi/8).

If k=3, det L>0 and the total Gauss exponent is −2±1 mod 8; it cannot equal the real signature 1. If k=2, det L<0 and it is 2±1, not −1. These contradict [Milgram's formula, Williams Prop. 4](https://math.berkeley.edu/~btw/thesis.pdf#page=15). The quoted local splittings use a unit binary pivot, orthogonal elimination and determinant valuations; no classification of indefinite integral lattices is required.

Now use det G>2390000 in the trace bound. For k=4,5 the lower factor 686 suffices to exclude; for k=2,3 use 1372. For k=1 the same bound excludes |det L|≥1372. Consequently the **only** possibility is one positive, four negative eigenvalues, det L=+686. The trace bound now gives det G≤49⁴·380/686=3193330<3200000. Hence its determinant is one of precisely the preceding sixteen, without any gap above the initial search bound.

## Exact five-root spectrum, from the two determinant factors

Write f(x)=x⁵−h x⁴+p x³−c x²+d x−t for char B. The full trace of F−56I on the 44-space is −44; its 39 complementary roots are ±7, so h+44≡7 mod 14 and h²≤5·429. Also 2p=h²−429. By Maclaurin's means for the squared roots and Cauchy, |c|²≤100(429/5)³, |d|²≤25(429/5)⁴, |t|²≤(429/5)⁵. B mod seven acts as −I on the genuine plane and zero on the three-dimensional radical: for a native-zero radical vector all QᵀH pairings vanish mod seven, thus so does F on it. Hence 7³|t, 49|d and 49|f(−1). The last condition yields c≡−1−h−p mod 49, and c≡0 mod 7. Over F₂ the Pfaffian-square identity for det(I−xGL) in the cited four-dimensional proof applies also to odd rank: char(LG) is x times a square. Therefore char B is (x+1) times a square, yielding p≡c and d≡t mod 2.

Now f(7)f(−7)=det(LG)=686D. Each factor is divisible by 7³. Exhaust all signed divisor pairs XY=686D/7⁶ with X=f(7)/343 and Y=f(−7)/343. In particular
```
 d=49[(X−Y)/2−49−p],    t=343[−(X+Y)/2−7h−c/7].
```
Thus once h,c and the factor pair have been covered, every coefficient is fixed. The checker generates 76,576 integer tuples subject to the listed coefficient bounds and congruences across all sixteen determinants. Since B is G-self-adjoint its roots are real, so the matrix of Newton sums (s_(i+j))_{i,j=0}^4 must be positive semidefinite (it is the real monomial evaluation Gram). **Zero** of the 76,576 pass this single exact necessary condition; the checker uses rational-free symmetric Schur complements over Python integers. This contradicts the last possible real rank and completes the E=184 exclusion. The E and W lower bounds now follow from E≡2 mod 14 and the [physical angular identity](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456).

Run `python -I -B verify.py` (NumPy integer arrays for the five-dimensional Gram search, arbitrary precision integer Newton tests).