# The exact ternary form of the 77-point Hoffman complement

Zhang, Yongxian

Take any physical Hoffman 22-coclique C in a station-rank-38 Conway candidate. Let B be the 22 by 77 incidence matrix whose columns are the C-neighbours of each outside vertex. Write d=dim over F₃ of ker(Bᵀ). Let L be the lattice of all **integral real −4 eigenvectors vanishing on C**, identified with their coordinates on the 77 outside vertices. Then L has rational dimension 22. Its ordinary Gram form reduced modulo 3 has nondegenerate quotient of dimension **1+2d**, with ordinary determinant class **2(−1)^d** modulo 3.

In particular, if the design has full ternary rank, every element of L has squared norm congruent to **0 or 2, never 1**. Its norm is zero modulo 3 precisely when its 77 coordinates reduce to Bᵀa for coefficients a on C with sum zero modulo 3. If at least eleven different points of C occur as singleton intersections with (not necessarily native) Hoffman 22-cocliques, full ternary rank is automatic. For an original-native C this applies whenever at least 21 Fano axes are selected. These are statements about actual integer fields, not about arbitrary vectors in the real eigenspace reduced without taking an integral basis.

### The projected integral lattice

Write O for the other 77 stations and A_O for their adjacency. Every column of B has size four, each row has size fourteen, and each two distinct rows meet twice. In particular its columns are a 2-(22,4,2) block design, with no repeated column (two outside stations could not have four common neighbours). The projector onto the ambient real −4 space is P=(27I−9A+J)/63. Its restriction to C is (27I+J)/63, nonsingular, with inverse (7/3)(I−J/49). Taking the Schur complement gives the orthogonal projector onto the fields vanishing on C, in outside coordinates:

    21P₀ = 9I + J − 3A_O − BᵀB.                                  (1)

Indeed the row P[x,C] P[C,C]⁻¹ for an outside station x is 1/21−1_{N(x)∩C}/3. The rational dimension is 44−22=22. The [ambient −4 determinant](../2026-12-20-fano-rank7-linkage.md) has square class one; det P[C,C]=27²¹·49/63²² has class three. Thus the determinant of the rational space spanned by L also has class three.

Let X be an integral basis matrix with columns spanning L and H=XᵀX. This is a primitive sublattice of Z^77 (the kernel of integral linear equations), so X has an integral left inverse. Consequently P₀=X H⁻¹ Xᵀ and 21H⁻¹ is integral, by (1). Every local Smith exponent of H at 3 is zero or one, and the number r of exponents one equals rk₃(21P₀). Indeed left-inverting X shows this rank equals rk₃(21H⁻¹), and diagonal Smith form computes the latter from the exponents. Thus the nondegenerate dimension of H modulo 3 is 22−r. The image of 21P₀ mod 3 is exactly the radical in outside coordinates: every column pairs to zero mod 3 with L, and the dimensions agree.

### The design code

For c in the kernel of Bᵀ over F₃, denote by u,v the counts of entries +1,−1. Each four-block has composition (0,0), (1,1), (2,2), (3,0) or (0,3) among these signs. Through one designated + point call the numbers of blocks of the last applicable kinds (1,1),(2,2),(3,0) respectively x,y,z. They are determined by

    x+y+z=14,     y+2z=2(u−1),     x+2y=2v.

In particular 3y=2(u+2v−15). Apply the swapped equations at a negative point and count both colours in (2,2)-blocks: (u−v)(u+v−15)=0 when both are present. If u=v, then z=4, forcing 3 to divide u, and y≥0 forces u≥5. The exact possible necessary signed sizes of a nonzero word are (6,6),(9,9),(6,9),(9,6),(15,0),(0,15); the small checker uses the incidence equations and integer divisibility, not existence of these words. Every word consequently has weight at least 12, its entries sum to zero, and its squared norm is zero modulo 3. Polarization shows that the whole code is self-orthogonal.

For any Hoffman endpoint E meeting C only at p, the integer equation B·1_{E outside C}=4(1−e_p) and B·1=14·1 show that e_p lies in im B over F₃. The design kernel therefore vanishes on all such pins. Eleven pins leave at most eleven possible nonzero coordinates, so the kernel is zero. In the native case [each Fano axis supplies two such endpoints, one for each of its two C pins](../2026-12-31-rank38-native-fano-global-prices/); no point can be in more than four selected supports, by the [four-through-a-point bound](../2027-01-01-fano-four-at-a-point-26-total/). Thus 21 axes suffice.

### Rank and determinant

Modulo three, (1) equals Bᵀ(J−I)B since every column has size four. The form J−I on 22 coordinates has radical the constant line, and its nondegenerate quotient has ordinary determinant class two: a 21-coordinate principal minor has determinant 20. The code ker Bᵀ lies in the sum-zero space, is orthogonal to itself, and does not contain the constant vector since every block has size four. Its image in that 21-dimensional quotient is therefore totally isotropic of dimension d. The orthogonal complement of this image, modulo the image, has dimension r=21−2d and determinant class 2(−1)^d: split off d hyperbolic planes, each of ordinary determinant −1. This form is also the nondegenerate quotient of Bᵀ(J−I)B, since im B is the ordinary orthogonal complement of ker Bᵀ. In the full-rank case its image in outside coordinates is exactly {Bᵀa: Σa=0}.

For clarity, this nondegenerate determinant also gives the determinant of the remaining (22−r)-dimensional form on L, not just its rank. Choose r outside points on which 21P₀ has an invertible principal block mod 3 and use the vectors P₀e_x. Append 22−r integral elements of L spanning a nondegenerate quotient mod 3. In the Gram scaled by 21 the leading block has the just-computed determinant class. Its cross terms are 21 times integer coordinates, so after eliminating it and dividing the lower block by 3 the cross correction vanishes mod 3. The lower block then reduces to seven times the ordinary integral Gram, the same form mod 3. This full 22-dimensional determinant has rational class three (scaling in even dimension does not change class), valuation 22−r, and square unit part. The product of the two modular unit determinants is therefore a square; over F₃ the classes coincide. In dimension one at d=0 this proves the claimed nonsquare norm class.

### Immediate physical rules at full ternary rank

* Every genuine ordinary 016, 022 or 028 field meets C; more generally the same holds for every charge-zero field of norm congruent to one modulo three. Here meeting C means having a nonzero coordinate there, not a nonzero signed total.
* If two integer −4 fields f,g have identical signed restriction to C, then ||f||²+||g||²−2f·g cannot be congruent to one. For ordinary-016 pairs this forbids products congruent to two (in particular +2, −1, −4). For a Fano/ordinary pair it forbids products congruent to one.
* No absolute-two Fano pair can share a station on C when each member supplies its singleton endpoints there. Orient both members positive at that station and use the two positive Hoffman ends. According to the [physical incidence table](../2026-12-31-fano-venn-cubic-native/) with [heavy four-contact](../2026-12-31-fano-four-no-cheap-edge/), the two positive ends intersect in 10,5,9 points for red, blue, strong contacts respectively (the visible common-support contribution is 1,1,2). To see the signs explicitly, let s_g and z_g be the support and blind indicators of the other axis g. From A s_g=2·1+2s_g−2z_g and A f=−4f one gets f·z_g=3 f·s_g. In the red case all three blind contacts thus have positive sign; in blue and strong the two are split equally, as are the support contacts. See also the [unsigned intersections](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). Their difference lies in L and has norm 24,34,26, respectively. The middle norm is impossible. In fact the Gram of all same-pin differences, even at different pins, has rank at most one mod 3. Red differences have norm zero and hence pair to zero with all the others. At any three-root pin the possible patterns are therefore three red, or one red and two strong: two red imply the third red by subtraction, and a strong triangle is already excluded.

    python3 -IB verify.py

The script checks the projector arithmetic, the needed pivot determinant, and all possible signed sizes from the design equations. No graph realization, local search cache, or unattested code classification serves as input.
