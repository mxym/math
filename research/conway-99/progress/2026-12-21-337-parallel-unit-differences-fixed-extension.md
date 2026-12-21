# Parallel unit differences in one rank-38 maximal extension

Zhang, Yongxian

On the rank-38 no121 six-type face, work in one fixed maximal seven-extension H, on one fixed closed-star seed (p,O). All fields below are genuine 337s eligible in that same H. Fix an oriented neutral unit difference F and consider its ordered realizations b_i−b_i'=F, having physical angle q=b_i·b_i'. The exchange parameter k=37−q satisfies ||F||²=2k. This note gives fixed-extension bounds on repeated differences; the separate unique-low-midpoint result gives a graph-wide fixed-seed bound for angle 18 of two, without a common extension. Here the angle-18 bound in one extension improves to one and rows 20–22 are new.

## Physical same-seed lower bound

For distinct realizations i,j,
```
                        b_i·b_j ≥ 11+k−2 = k+9 .
```
The whole seed contributes 11 (the positive root and its ten negative neighbors). The F− shore otherwise contributes k common negatives. A realization whose second positives differ omits one negative there, precisely at the second positive of b_i'; its first-field second positive lies on F+ and cannot be negative in any other first field. A realization whose second positive is unchanged omits none of the F− negatives, but can cost one opposite-sign product at that second positive outside F. Thus the omitted negative and the possible opposite-sign cost cannot be charged twice to a realization. This gives at most two in total. In particular every fixed oriented unit difference of physical angle at most 16 has at most one realization on a seed regardless of the rank condition, by the existing same-seed cap of 29.

## The native residue table

In the two-dimensional anisotropic quotient H-perp/H, the centered vector x_i=b_i+1/3 has norm five and x_i·F=k mod seven, with ||F||²=2k mod seven. Native x_i·x_j is b_i·b_j−11 mod seven. When 2k≠0, express x_i as (k/(2k))F+u_i, with u_i perpendicular to F. The squared norm of the first term is a=k²/(2k) mod seven. All u_i have norm 5−a on the same one-dimensional line; if 5−a is zero they all vanish by anisotropy. Otherwise the only two choices are opposite. Equal choices have dot product five on the full x-vectors, and different choices give 2a−5.

```
 q    k    2k mod7    a    5−a   product of unlike residues
18   19       3       6     6                0
20   17       6       5     0                -
21   16       4       1     4                4
22   15       2       4     1                3
```

Two equal residual vectors would have physical angle congruent to 16, whose same-seed list is 9,16,23 (30 is excluded). It is therefore too small in every row. The unlike-residue lists are obtained by adding 11 modulo seven and using the same cap. For q=18 the upper possible angle is 18 because angle 25 is a unit024 and absent. At q=22 the upper possible angle is 21 because angle 28 is a unit018 and absent. These are below the lower bounds 28 and 24, respectively. At q=20 only the equal residue is possible, also a contradiction to repetition. Thus a fixed oriented F has **at most one** realization in the same seed and H for physical angles 18, 20, and 22.

At angle 21, two realizations must have the two unlike residues, whose product four forces the angle of the first fields to be 29 (the other residues in the allowed range are below k+9=25). Thus there are at most **two** realizations in one seed and H at physical angle 21, and two would give a true016 difference between their first fields. Angles 17,19,26 are not jointly eligible in the rank-38 native model, since q−11≡±1. That pairing cannot occur for two norm-five vectors in the anisotropic plane: it is neither a dependent pairing (±5) nor the pairing of a basis, whose Gram determinant would then be 3 and have negative a square modulo seven. No bound is claimed here for nonunit differences, or for adding together copies from different maximal extensions.
