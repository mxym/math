# Four-point planes of a Hill 20-cut and their oriented line data

Author: Zhang, Yongxian.

Let D be a twenty-point section of a Hill 56-cap by a projective four-space. There are **195 planes containing four points of D**. Each point of D belongs to exactly **39** of those planes. Thus if a prescribed point is missing, exactly **156** of the planes retain all four points. The count holds in both the Delta and Gamma charts. The only external geometric inputs are the Hill section sizes eleven and twenty, also checked in mxym/math 14a30cede291bdf2dcfcb09add56c846210115fe, and the elementary plane cap maximum four.

## 1. The secant counts

Each solid of D has section size j among 2,5,8. Indeed the four parent sections through it have total 56+3j; one has size 20 and each other has size eleven or twenty. For the 121 solids of the four-space, the three moments counting solids, their points and their unordered pairs are

    121,    20·40,    binom(20,2)·13.

Solving for the size counts gives (10,36,75) in increasing order. For solids containing any one specified selected point, count the same moments for the **remaining** j−1 points in those solids. They are

    40,    19·13,    binom(19,2)·4.

The last factor is four because the three selected points span a plane. The corresponding counts are (1,9,30), independently of the point.

Write f for the indicator of the forty signed representatives of D in F₃⁵. Its unnormalized Fourier transform at zero is 40; at either sign of a normal with section size j it is 3j−20. For an exterior projective point x let c_x be its number of secants to D. With ordinary convolution, f*f equals 40 at zero, 1 at each selected signed vector, and 2c_x at either signed representative of x. The value 1 at a selected vector is the diagonal contribution of its negative; any other representation would give a collinearity. At an exterior vector each secant gives exactly the two orders of the corresponding signed pair.

Since each pair contributes two exterior points, Σ c_x=380. By Parseval,

    40² + 40 + 8 Σ c_x²
      = (40⁴+2(10·14⁴+36·5⁴+75·4⁴))/243 = 14,040.

Thus Σ c_x²=1,550. Two different secants through an exterior point have disjoint endpoints and determine a four-point plane. Conversely in such a plane there are three ways to pair its four points into secants; the lines of each pair meet at an exterior point. With **ordered** secants each plane is counted six times, giving

    (1,550−380)/6 = 195.

For a selected point with representative a, Fourier inversion and the two preceding section distributions give

    (f*f*f)(a)
      = [40³ + (−14)³(3·1−10) + (−5)³(3·9−36) + 4³(3·30−75)]/243
      = 351.

Indeed each projective normal contributes a factor 2 if it vanishes at a and −1 otherwise when summed over both signs. In the convolution at a, the chosen signed vectors ±a contribute 40+1. The other 38 terms in the outer sum are twice the secant counts at the **two exterior points on each of the nineteen secants through a**. These points are all different. Their c-sum is therefore (351−41)/2=155. Subtract one for each of the 38 given secants at those points. Each plane through a with four selected points contributes exactly three incidences left over, since one chooses the partner of a and the remaining two points form the other secant. Hence

    (155−38)/3 = 39.

## 2. Candidate count, not a search

Consider the setup of fb1afff9236a47059ee66ce36e47f3b4b8bc12ca. A solid J of width k=9 or 10 meets the chosen hyperplane in a four-point plane T contained in D. In its chart with the four directions of T at full support, translate the exterior labels of J to the six signed units for k=10, or five of them for k=9. There are three possible missing axes, and reversing the transverse generator exchanges the signs. This uses the **same** coordinate choice on T throughout. Thus per fixed chart there are at most 195·4=780 plane and central-label inputs. If D is the chosen parent of a true 19-cut with a specified missing direction, there are at most 156·4=624. This does not classify all nineteen-sets, count inequivalent completions or assert that any input extends. In a punctured cut one of the four outside groups of the selected plane loses the specified parent label.

## 3. Common-line identities

In this paragraph use the full parent, even when one of its points is missing. Write Q_i for the four parent labels in T over each of the four directions w_i of the quotient D-space modulo T, as in fb1afff9. These are the directions on one line ℓ of the ambient quotient plane. The six types A,…,F from that note lie on respectively 4,3,2,3,1,0 of the six indexed lines from the weight-two forms (counted with multiplicity). Hence their type counts on ℓ satisfy

    4A_ℓ+3B_ℓ+2C_ℓ+3D_ℓ+E_ℓ = 6+3r_ℓ,

where r_ℓ is the number of indexed lines coinciding with ℓ. Each of the six contributes one intersection, plus three more in case of equality. By the no-cross-coordinate coincidence in the earlier note r_ℓ is at most two; two can occur only within one coordinate.

For a fixed nonzero form p on T let s be the number of the four T points in its kernel and f_i(t)=#{x∈Q_i:p(x)=t}. Choose a linear complement to T in the vector space of D. As λ varies over the nine forms on that complement, the solid widths

    n(λ)=s+Σ_{i on ℓ} f_i(−λ·w_i)

are 2,5,8. Their sum is 9s+48, so their multiplicities are (ν,8−3s−2ν,1+3s+ν) for an integer ν≥0. Equivalently ν counts pairs of points of the low extension set L_p of fb1afff9 differing along the annihilator of ℓ: for each solid the three extensions to the Hill space other than the fixed 20-cut have exactly two low widths if its width is two, one if five, none if eight. The low extension set has no three collinear.

Let ξ=Σ_{i on ℓ}Σ_t binom(f_i(t),2). Distinct w_i,w_j are independent in the quotient, so each pair of evaluations occurs once. Thus

    Σ_λ n(λ)² = 240+96s+9s²+6ξ
               = 264+117s+18ν.

In particular the four local histograms, written up to permutation of their counts, obey:

* For a coordinate p, s=0. If the counts of 400,310,220,211 are a,b,c,d, then 5a+2b+c=3ν.
* For a full-support p, s=1. If the counts of 310,220,211 are u,v,w, then 2u+v=2+3ν.
* For weight two, s=2. The number of 220 histograms is 1+3ν, the rest being 211.

## 4. Orientation in a three-group test

An actual joint test must use common coordinates on J. Use a linear splitting for the quotient and, over each oriented w_i, let L_i consist of all labels in J of the lifts w_i+v. Thus it has the actual Q_i at central coordinate zero (with any specified deletion), and the two remaining banks at coordinates +1,−1. For three different directions let w_k=αw_i+βw_j, where α,β∈{1,−1}. Then the cap condition requires

    L_k ∩ (αL_i + βL_j) = ∅.

For a negative change of representative w_i, one must negate all of L_i, including the swap of the two transverse banks. If representatives are lifted independently rather than using a linear splitting, an additional shift α lift(w_i)+β lift(w_j)−lift(w_k) enters the sum. No per-group choice of optimal sign or missing axis is justified. The identities above are necessary conditions only.
