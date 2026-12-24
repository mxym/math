# A genuine two-anchor supply cap for nonnative 018 rectangles

Zhang, Yongxian

Assume rank 38 and the **raw** graph-wide shells G016=G026=G337=0. Counts G020,G024,G018 are oriented; each actual neutral line counts twice. Keep the physical box convention T0 (native 028) and T1 (nonnative 028). Then
```
T1 <= 1591 G020/2 + 96 T0;       T1 <= 886 G024/2 + 40 T0.
```
In particular, on the genuinely **nonnative-only** face T0=0, the [third-price demand](https://github.com/mxym/math/commit/e9c7dbe98859a9cbaaa6f7001d749d1dc2a049ad) gives T1≥330614, hence **G020≥416, G024≥748 and G018≥7304**. The last step uses the [opposite-sector identity](https://github.com/mxym/math/commit/f90381592f6156c8f581429d0e1dc338cd9ddecb): in every one of the 17200 real H, 7s+2u+v=28+16(a−84)−56f. All actual 020 perpendicular lines occur in s, 024 in v, and the other terms omitted are nonnegative. Each actual line is seen at 400 H, i.e. 200 times the signed inventory. Consequently 7G020+G024≤16G018−113176, and G018 is even. These are necessary conditions, not an exclusion.

**Actual versus simple splits.** For each fixed actual oriented anchor q of square Q in {20,24}, take its 018 splits up to summand permutation, written ±t after centering at q/2. Thus t²=T=18−Q/4. As in the [tangent-residue prices](https://github.com/mxym/math/commit/292587759263c1c576d2dec6deaf5550798bca54), the allowed absolute products for distinct splits are 1,2,3,4 at Q=20, and 0,2,3 at Q=24. Put M=1 or 2 respectively. Absolute product M is exactly a box at this anchor, and equal projective residues correspond exactly to a native box. Keep one split per projective residue, obtaining n splits. Its simple graph, with an edge at |t·u|=M, has average degree d. We claim nd/2≤1591,886 for Q=20,24 respectively.

The q-orthogonal complement of the native residue in the [original discriminant six-space](https://github.com/mxym/math/commit/fd33df8d7eaaf23e442cc1645ef252b7f9384f5a) is a nonsingular five-space of nonsquare determinant: Q=20,24 gives nonsquare 6,3 modulo 7, whereas the six-space determinant is square. Use the form x1²+x2²+x3²+x4²+3x5². In its finite sphere V of norm T mod 7, the surviving splits give a set S of 2n distinct oriented residues; there is precisely one lifted orientation for each. The full-sphere relative position j(x,y) is the residue product (labels 0..6), except y=x and y=−x have their own labels 7 and 8. Each class has constant size d_j, since the orthogonal group is transitive on V. Each relative pair orbit is determined by this label: for independent vectors an isometry of their two-spans giving the identical Gram extends by Witt, including singular two-spans, while dependent solutions of equal nonzero norm are ± each other.

For any integer vector z of length nine let K_j = Σ_{v∈V} z[j(x,v)] z[j(y,v)] for one class-j pair x,y. This is independent of the pair. Summing over x,y∈S gives a sum of squares. In the verifier, each physical product a>0 is represented by the two finite labels (a mod 7,−a mod 7); its frequency variable is the average number of **positive ordinary a** partners per chosen orientation, divided by d_a. The partners of product −a have the same frequency by antipodality. For a=0 one takes the full zero-partner average divided by d_0, only once. Two distinct physical products at Q=20 may use the same finite pair labels in the opposite order; their frequencies remain separate, never identified. The fixed diagonal and antipodal masses are one. The coefficient of each variable in the square row is precisely the sum of d_j K_j for its labels, with fixed term K_7+K_8. The corresponding coefficients in n (respectively d) are half the label-size sum (respectively d_M on the ordinary product M alone). This uses signed physical lift frequencies, not an assumption that the actual set is homogeneous.

At Q=20 three such square rows with nonnegative rational prices show
```
d+n/3 <= 175592573442283/2695240992081.
```
At Q=24 two square rows and the verified simple degree ceiling d≤30 show
```
d+n/2 <= 6813308/114421.
```
All integer test vectors, rational multipliers and original sphere enumerations are given in verify.py. They cancel the coefficients of **every** unknown physical frequency exactly. For L=1/3 or 1/2, nd/2≤(d+Ln)²/(8L); the number of edges is an integer. This gives the claimed simple caps, including n=0 trivially.

To lift the caps back, the tangent ruling of the cited price paper bounds the total physical degree to *other* residue groups at a group of mass m by 8(14/M−m). A discarded split belongs to m≥2 and therefore removes at most 96/40 nonnative edges at Q=20/24. At a group of m splits at most m−1≤binom(m,2) are discarded, with binom(m,2) actual native boxes at that anchor. Sum over all actual anchors of the given cost, each unoriented anchor once. Every real box has exactly one anchor of each kind and is counted exactly once within each of the two separate inequalities. Run `python -I verify.py` (only the standard library).
