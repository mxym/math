# A four-point plane shared by a Hill section and a marked solid

Author: Zhang, Yongxian.

Consider a 117-cap in PG(6,3), a width-55 or width-56 hyperplane H, and a solid J with k=9 or 10 selected points meeting H in a **four-point plane** T. We describe a directional constraint on H and exact capacities for individual four-spaces through J. It does not exclude k=9 or k=10. No bound on the maximum cap size follows here.

Use a Hill 56-cap completing H; see [Barát, Edel, Hill and Storme, §2.2](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf#page=4). We use the elementary plane and four-space cap maxima 4 and 20 and the Hill hyperplane widths 11 and 20. The Hill section counts are also checked in mxym/math 14a30cede291bdf2dcfcb09add56c846210115fe. If H has width 55 the missing parent point is outside T. **All thirteen groups in the incidence argument are from the same completed Hill cap.**

## 1. The groups and orientation

Identify H with the projectivization of a vector space V of dimension six. Write T also for the underlying three-dimensional subspace. The quotient W=V/T has thirteen projective points with representatives w_i; use a fixed linear splitting to lift them. Every parent hyperplane section of H through T has width 20: the thirteen widths sum to 4·56+9·4=260. The thirteen solids through T therefore have width eight each. Indeed for one such solid of width t its four incident sections total 56+3t=80.

The four points on T are an ordered projective frame; put them at the four full-support directions in F₃³. The pointwise labels in the parent solid over i then consist of these points together with w_i+Q_i, where Q_i is a four-element subset of T. In the actual H all groups are intact except, for h=55, the one containing the specified missing point. Choose a vector e in J outside H; the other selected points of J have the form e+P, |P|=k−4. Each Q_i and P contains no three affine collinear points, and no two labels differ in all three positions, since those differences are precisely the forbidden directions in T.

Here are the six possible types of Q_i, up to translation, coordinate permutation and coordinate sign changes.

| Type | Representative | Description |
|---|---|---|
| A | 110 220 120 210 | two diagonals |
| B | 100 200 110 220 | axis and diagonal |
| C | 100 200 010 020 | two axes |
| D | 000 100 010 001 | three coordinate edges at zero |
| E | 000 100 210 201 | one coordinate edge |
| F | 000 011 101 110 | no coordinate edge |

If a coordinate is constant, in the other two coordinates the four points form an affine arc. They split into two pairs of equal sum: for this assertion only, place the first three at 00,10,01 by a general affine change in the plane; the fourth can only be 11,12 or 21, each giving the split. In the original coordinates translate the common midpoint to zero. The pairs are then ±u,±v for two distinct directions. The two axis and two diagonal directions give A,B,C, since permutations and independent signs act transitively on the mixed choices.

If no coordinate is constant and two labels differ in only one coordinate, normalize them to 000,100. Other labels must be (r,±1,0) or (s,0,±1). Both groups are present, and differences between groups require one common first coordinate r=s. Swapping the original pair interchanges r=0 and 1; the other possibility is r=2. This gives D and E. If no two labels differ in just one coordinate, translate one to zero. The rest have weight two, with distinct supports: otherwise they are opposite vectors and make a line with zero. On each shared coordinate the nonzero entries must agree. This gives F.

For P, at least five points rule out a plane and also the last case. In the two-group argument r=0 or 1 would permit at most one label in each group by collinearity with the corresponding original point. Therefore r=2. Translating 200 to zero shows that P consists of the six signed units for k=10, or all but one for k=9. In the latter case let m be the **one fixed missing axis**, ignoring sign.

## 2. Directional counts shared across all groups

Fix a nonzero linear form p on T. Let s be the number of the four points of T annihilated by p. For each i put f_i(r)=#{q∈Q_i:p(q)=r}. Consider the 27 extensions (p,λ) for λ∈W*. Let L_p be the set of λ producing width 11. No three low projective normals are collinear: their widths together with the fourth would sum to at most 53, but the four sections on a pencil have sum at least 56. The fixed nonzero restriction makes the extension space an affine chart, so L_p is an affine cap.

Averaging the widths s+Σ_i f_i(−λ·w_i) gives |L_p|=8−3s. Among the nine extensions with λ·w_i=−r, the other 12 groups contribute 12·3·4=144 incidences. Thus

    9s+9 f_i(r)+144 = 180−9·#{λ∈L_p: λ·w_i=−r},
    #{λ∈L_p: λ·w_i=−r} = 4−s−f_i(r).

The following counts are for each **fixed physical form** p, not for directions reselected separately in each group. Digits on a histogram denote its three counts up to permutation.

* For a coordinate form, s=0. The f types 400,310,220,211 give L_p counts 044,134,224,233. Let their multiplicities be a,b,c,d. Over the 39 affine planes of W*, each pair of the eight points of L_p is counted on four planes (the four normals annihilating its difference); each triple determines just one plane, since there is no collinear triple. Hence

      a+b+c+d = 13,
      12a+9b+8c+7d = 4·binom(8,2) = 112,
      8a+5b+4c+2d = binom(8,3) = 56.

  It follows that (a,b,c,d)=(a,12−4a,3a−3,4) with a=1,2,3. In particular this holds for the coordinate of the same missing unit of P throughout.
* For a full-support form, s=1. The f types 310,220,211 give L_p counts 320,113,122. The corresponding multiplicities u,v,w satisfy u+v+w=13, 4u+3v+2w=40 and u+v=10 from the pairs and triples of the five points. Thus (u,v,w)=(4,6,3).
* For a weight-two form, s=2, so L_p has two points. The f type is 220 when their evaluations on w_i agree and 211 otherwise. The former locus is exactly the projective line annihilated by the difference of those two points.

For coordinate t, use the sum and difference of the **other** two coordinates. Call the last two lines ℓ_{t,+},ℓ_{t,−} and their intersection I_t. It has one point if they differ, four if identical. In the following table, the first column counts the f histogram types over the four full-support forms up to sign. The second gives the counts of incident lines from each pair of weight-two forms, in the representative's x,y,z order. Each entry follows simply by evaluating the four displayed labels of its row. Signs may exchange the two lines of a pair; permutations also permute columns.

| Type | counts of 310,220,211 | line counts for x,y,z |
|---|---|---|
| A | 0,0,4 | 2,2,0 |
| B | 0,2,2 | 0,2,1 |
| C | 0,4,0 | 0,0,2 |
| D | 1,0,3 | 1,1,1 |
| E | 2,2,0 | 1,0,0 |
| F | 4,0,0 | 0,0,0 |

Also denote type totals by A,…,F. Counting the four full-support forms gives

    4A+2B+3D=12,     B+2C+E=12,     D+2E+4F=16.

The entries equal to 2 in the last column give membership in the corresponding I_t. In other words I_t contains exactly the C groups with t constant and the groups having two pairs parallel to t. Let r count identical line pairs within coordinates and g count all coinciding pairs among the six indexed lines. Counting the I_t and then all pairs of incident lines at their intersections gives

    2A+B+C=3+3r,      6A+3B+C+3D=15+3g.

Here each pair of distinct lines contributes one point, a coincident pair contributes four. Subtracting these equations and using 4A+2B+3D=12 shows g=r: lines for different coordinates never coincide.

In particular, there is at most one A group with a given constant coordinate t: it must lie in the intersection of one line from each of the two other coordinates. Let C_t be the count of C groups with t constant. For **every** t,

    B+C_t ≥ 1.

Indeed if B=0 then (A,D) is (0,4) or (3,0). In the first case I_t consists precisely of the C_t groups. In the second, each coordinate is constant on exactly one A group, so |I_t|=2+C_t forces C_t=2.

## 3. Exact single-group capacities

In the four-space generated by J and w_i write the two remaining banks as a+w_i+e and b+w_i−e. The second representative is the negative of the affine outside representative on the negative quotient coset. Write y_i for their combined size. For an intact Q_i, the possible labels obey

    a ∉ Q_i+P,     b ∉ Q_i−P,
    −a−b ∉ Q_i,    b−a ∉ P.

These are the sum and difference secants with the fixed banks or between the two new banks. Within a bank there is no full-support difference and no zero triple.

The table lists the exact largest local y_i. Each of the 24 tasks uses two label spaces of 27 possible points apiece. The missing-axis columns are read **after transporting P by the same linear map that standardizes Q_i**. The translation of Q_i is absorbed by the lift of w_i; that of P by e. Replacing e by −e exchanges the two free banks and changes P to −P, justifying omission of the missing sign for total capacity. This is not permission to change the missing axis independently for different groups.

| Type | k=10 | k=9, x missing | y missing | z missing |
|---|---:|---:|---:|---:|
| A | 6 | 7 | 7 | 7 |
| B | 5 | 6 | 6 | 6 |
| C | 6 | 7 | 7 | 6 |
| D | 6 | 7 | 7 | 7 |
| E | 6 | 7 | 7 | 7 |
| F | 6 | 7 | 7 | 7 |

For h=56, k=9 at least one group incurs the one-point reduction from seven to six, by B+C_m≥1. For h=55 exactly one group has a specified parent deletion. Only the intact groups use the table; on the deleted group use the ordinary four-space limit y_i≤20−k−3. Do not transfer the full-group test to its three remaining labels. The one necessarily reduced parent group need not be intact.

To check the local table with Python 3.10+ and assertions enabled, run

    sha256sum -c SHA256SUMS
    python3 -B -S qc.py | diff -u qc.log -

The labels and pairs in the algorithm are checked against actual lines in five coordinates (T,w_i,e). Candidates are taken in increasing index. Selecting a candidate removes all pair conflicts and all completions of triples with a previously selected point. The remaining count gives a trivial upper bound, and reaching total width twenty is also terminal. The script recomputes every witness as an actual local cap. In qc.log the indices 0–5 refer to A–F and 0–3 to the four columns.

The witnesses are **individual** four-space configurations, not compatible placements across the thirteen groups. In particular the total capacities do not exclude either k. This note does not claim that the thirteen maxima, or any prescribed splits into the two banks, can be achieved simultaneously.

Reproduction archive: `j117.tar.gz`, SHA-256 `bd72dadde2f3beebd3757ccc26d19aee362c210510f0801c4c85c74fe96aa83c`.
