# A ternary cubic moment test from 36 exterior histograms

Author: Zhang, Yongxian.

## Statement

In PG(6,3), take a hypothetical 118-cap with a 46-point section H at infinity of one of the seven marked types in the table below. The numbers refer to the zero-based groups in mxym/math 5b5421cf4e198aa8faf39171ecad2d2df6d49f89, with 24 indexed presentations in all. Write the 72 other points as (x,1). In the indicated coordinates require:

1. Each 19-cut of H has three companions of size 43. For each 18-cut of H with normal p nonzero on a, its three companions have sizes at most 43.
2. In **one common choice of origin**, Σx=a and the exterior form Q_X(p)=Σ(p·x)² is either zero or −Q_H(p) over F₃, where Q_H(p)=Σ_{z∈H}(p·z)² using projective representatives.

These are assumptions, not claims that all caps have such a section or origin. Both form alternatives work for **every row** of this table. No hypothesis on the number d of doubled sites is needed.

| Group | Chart 0 mask, a index | Presentations | a, b | Four actual W basis rows of R | Cubic space covered before W | Final rank |
|---:|---|---:|---|---|---:|---:|
| 0 | 21201328, 55 | 8 | 010120, 122000 | 000001 000110 012122 101002 | 31 | 36 |
| 1 | 575668885, 178 | 8 | 102010, 102020 | 000001 000101 010101 101002 | 31 | 36 |
| 6 | 311430466, 229 | 2 | 111000, 120100 | 000001 000012 012111 102202 | 31 | 36 |
| 7 | 880840756, 34 | 1 | 001210, 010220 | 000001 011101 101210 102122 | 30 | 37 |
| 8 | 880840756, 64 | 1 | 010220, 001210 | 000001 011101 101210 102122 | 31 | 36 |
| 12 | 4836499489, 292 | 2 | 120100, 122000 | 000001 000010 012112 101212 | 30 | 37 |
| 13 | 5371273249, 301 | 2 | 120200, 121000 | 000001 000010 011212 102112 | 31 | 36 |

Let μ(y) count projected exterior labels Rx=y in Y=F₃⁴. Put f=1−μ, of mass nine. Then:

* **All projected moments through degree three vanish:** Σ_y μ(y)m(y)=0 in F₃ for every reduced monomial m of total degree ≤3. Equivalently the same is true for f, since the sum of any such monomial over Y vanishes. This gives all 31 rows, including the constant. Groups 7 and 12 need a contribution from W for this conclusion; their 36 rows alone cover only 30 dimensions of this space.
* Let g_h(r) be one third of the signed mass of f in h·y=r. For every nonzero h, the three entries are integers, sum to three and are **all congruent to each other modulo three**. Equivalently, the three exterior layer counts in this direction are all congruent modulo nine. In particular no ordered permutation of 0,1,2 is possible for g.
* The included matrices give five further independent checks on μ beyond degree three, or six in groups 7 and 12. They lie in the evaluation space of degree at most four. These checks are necessary; they are not an exclusion of any full marked type.

## Coordinates, phases and the exact rows

The unchanged groups.json supplies transport matrices. The verifier reconstructs all 24 sections with common.py (the two-coordinate entries of the marked identifier are the Hill deletion mask and index of a in the normalized projective list). It checks invertibility, equality of the projective sections, equality on the actual vector a, and both cut lists under pullback. The transformation of the affine points is x↦Mx, so it preserves the stated form alternatives relative to the transported H. It rechecks in each representative that Q_H(p)=(p·a)²+(p·b)², and that the eight 19-cut normals W span the rows of R, with kernel spanned by a,b.

For a true 18-cut one has Q_H(p)=46−18=1 modulo three. If it is nonzero on a, orient p by p·a=1. Then p·b=0. There are 36 such oriented normals V₁. For the exterior counts n_j in residues 0,1,2 respectively,

    Σ n_j = 72,    n₁−n₂ ≡ 1,    n₁+n₂ ≡ Q_X(p)   (mod 3 for the last two).

Each is at most 25. Consequently, for the same phases in every representative,

| Form | Q_X(p) | (n₀,n₁,n₂) | Fourier value |
|---|---:|---|---|
| 0 | 0 | (24,23,25) | ω²−ω |
| −Q_H | 2 | (25,24,23) | 1−ω² |

Here ω is a primitive cube root of unity. The V₁ orientation is not re-normalized to a leading 1 after imposing p·a=1. Each actual W row has counts 24,24,24 by assumption, hence g=1,1,1 and oriented difference zero. The eight quotient normals include the four coordinate covectors.

Let S be the linear section of R obtained by setting the two recorded coordinate positions to zero. Write x=S(y)+ia+jb. The 36 oriented normals are p=p₀+Rᵀs, with p₀ killing S and taking values 1,0 on a,b. Thus p·x=i+s·y. Write Z_y for the sum of ω^i over this fibre. Each row gives

    Σ_y ω^(s·y) Z_y = c,

with the corresponding constant c in the table. The list of physical p, corresponding s and every sign may be checked directly in certificate.json. No phase-independent translation of different fibres is made.

## Integral elimination

Use pairs (u,v) for u+vω. At π=1−ω, reduction is u+v modulo three, so Z_y reduces to μ(y). On the augmented rows use previous-row subtraction, negation, and division of an entire divisible row by π. Division is legitimate exactly when every entry has u+v divisible by three, and yields ((2u−v)/3,(u+v)/3). This includes both right-hand sides. Indeed both initially equal c times the coefficient in column y=0, and this relation persists at each step. They therefore reduce to zero in the final system, since both c are divisible by π.

For each group the trace records s, p, pivot, list of elementary operations, and the resulting full augmented row. check.py checks every divisibility, multiplies the quotient back by π, rechecks the right-hand sides and triangular pivots, and recovers the displayed 36×81 matrix modulo π. The fields matrix and odd use one string per row, with columns in lexicographic order on Y. The first 36 rows have rank 36.

Write C(0),C(1),C(2)=0,1,−1. Each h in the projected W gives the extra integer row

    B_h(y) = [C(h·y) − Σ_i C(h_i) C(y_i)] / 3.

Its pairing with μ vanishes even over the integers: the first term sums to zero from its W histogram and each coordinate does so from a basis W histogram. The numerator is divisible by three at every site. The monomial field specifies, for each of the 31 exponent words, coefficients expressing that evaluation vector as a combination of the 36 reduced rows followed by these eight B rows. The verification uses direct multiplication of these vectors, not just dimension equality.

## From the cubic moments to all directions

Each indicator of h·y=r is quadratic modulo three, so each g_h(r) is integral. Write L(h)=Σ_y f(y)C(h·y)/3 modulo three; this is g_h(1)−g_h(2). For all t,u in F₃ one has

    C(t+u)−C(t)−C(u) ≡ 3(C(t)² C(u)+C(t) C(u)²)  (mod 9).

Indeed both sides are zero unless t=u≠0; they are −3 and 6 for t=u=1, and 3 and −6 for t=u=2. Apply this with t=h·y and u=k·y. The two mixed cubic moments vanish modulo three, so L(h+k)=L(h)+L(k). Thus L is linear over F₃. It is zero on the W basis, hence everywhere. Since each triple sums to three, all its entries agree modulo three. Another consequence is that for independent h,k the net f mass of h·y=r, k·y=t is independent of r,t modulo three: multiply the two quadratic indicator polynomials; only the degree-four term can contribute.

## Independent scalar derivation

The function scalar in check.py reconstructs the same row space by two ordinary ternary eliminations, without lifting Fourier rows. For every integer z,

    C(z mod 3) ≡ z³,        1_{3∤z} ≡ 2z²−z⁴   (mod 9).

Use z=C(i)+Σ C(s_j)C(y_j). For k=3 or 4 sum the appropriate polynomial on the 72 points and subtract its known constant value from the histogram (n₁−n₂ or n₁+n₂). Reduce powers of the centered s variables using s_j³=s_j. All coefficients of the difference are divisible by three. For k=3, modulo three the polynomial before subtracting the constant is Σ(i+s·y), constant because Σx=a and Ra=0. For k=4 it reduces to Σ(i+s·y)²=Q_X(p₀+Rᵀs), constant **for every s** by either form assumption, since a,b lie in ker R. The formal reduced coefficients vanish modulo three by interpolation on the whole grid.

Divide by three and reduce modulo three. Up to an overall sign the degree-k part is the pairing of μ with

    L_k(s,y) = Σ_{|α|=k, α_j≤2} [k!/(3∏ α_j!)] s^α y^α.

For these multi-indices the coefficients are integers. Lower terms are allowed as entirely free polynomials in s of degree <k. On the actual 36 frequencies, eliminating their coefficients gives necessary checks on μ. For k=3, supplement them with the W rows (directly checked to equal L₃(h,·) modulo three) and the independently known moments of degree ≤2. These latter moments follow from the total 72, Ra=0 and Q_X on the row space of R, using polarization. This gives dimension 31. Adding k=4 gives exactly the same subspace as the augmented Fourier procedure, by rank comparison of each space and their sum.

## Controls, scope and reproduction

A final extra block marked dual=[0,1] uses group 0 only. It requires a **separate** assumption that all the 18-cuts with p·a=0, p·b=1 also have exterior histogram (24,24,24), and is recorded for Q_X=0 only. Its Fourier equations use the j coordinate in place of i and have zero right-hand side. The joint rank with V₁ then reaches 41. This extra assumption is not used above.

The optional regression reads previous group-0 projections: d3.log is the terminal table of 1be1f24, d5.log is full.log of 354151f, and d6.log is full.log of 4d5446f. The moment gate and the all-directions congruence each reject all 312 listed three-double cases and all 72 listed five-double cases. Each leaves the same 144 out of 16,220 six-double records. For those 144 we test every one of the 64 coarse orientations of 4d5446f, without assuming that a map exchanging a,b preserves the V₁ test. Nine rows give four surviving maps each; the 36 retained records are controls, not actual lifts. Imposing also the separate V₀ test leaves none. Common translations do not affect this test on μ: a translate of a degree-four row differs by terms of degree at most three, already tested. This does not claim that a translation preserves the prescribed unreduced exterior form or phases. No earlier physical search is needed for the moment theorem.

Using Python 3.10+ with assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B certify.py > rebuilt && cmp rebuilt certificate.json
    python3 -B check.py > checked && cmp checked checked.log
    python3 -B regression.py > controls && cmp controls regression.log
