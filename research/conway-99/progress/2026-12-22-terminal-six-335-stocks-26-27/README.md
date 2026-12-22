# The whole-graph 335 stock is neither 26 nor 27 on the rank-38 terminal six-family face

Zhang, Yongxian

Let m_x count all charge-three norm-35 graph fields on each original projective residue ray x, with B the genuine 337 count. The [fixed-H mod-five theorem](../2026-12-22-335-fixed-H-mod5-support-gap/README.md) gives one congruence for each totally singular two-plane H:
the signed sum of the m_x for x in H-perp vanishes modulo five. After scalar normalization of the six-space form, each ray has a representative x of norm one, unique up to sign. In its anisotropic two-dimensional quotient the four eligible folded directions are e1,e2 (sign −1), and (2,2),(2,−2) (sign +1), for the form x²+y² over F7. An arbitrary isometry of this quotient can reverse both signs but does not change their product.

Ignore rays of multiplicity divisible by five. For a fixed remaining ray x, its 400 eligible testers must each see another remaining ray. For two distinct rays write d=x·y, with only d² intrinsic. The number c of joint testers and the relative pair sign are as follows:
 
| d² in F7 | c | sign product |
|---|---:|---|
| 0 | 16 | + |
| 4 | 16 | − |
| 1 | 8 | + |
| 2 | 0 | not applicable |

Indeed, if d²=1 then the projected norm-one rays coincide at a common H, and the perpendicular of the degenerate span has a singular radical line and ternary nondegenerate quotient. For d²=0,4 the span is anisotropic (−det nonsquare) and its perpendicular is split four-space, with sixteen totally singular two-planes. Distinct folded axes within either sign class are orthogonal and a cross-class dot has square 4. At d²=2 the span is split and its perpendicular nonsplit four-space, with no such two-plane. All these counts or their projective proofs appear in the earlier fixed-H package.

Let k be the number of nonmultiple rays. The tester count gives k≥26 if k>0. At k=26, 25·16=400 is exact at each x. Thus every distinct pair has c=16 and every H that sees anything nonmultiple sees exactly two such rays. At any pair, the two residues m_x,m_y in F5 differ only by sign; their absolute nonzero class is common. Partition the rays accordingly. On each two-ray tester, if m_x and m_y have the same sign representative the relative tester sign must be negative, and vice versa. Thus the squared F7 dot product is 4 within either group and 0 between them. The Frobenius Gram of the symmetric matrices x x^T therefore equals −3I+4(J_+⊕J_−) over F7. Its rank is at least 26−2=24 but the symmetric-matrix space in dimension six has dimension 21. Contradiction. This excludes k=26 regardless of total stock.

Suppose total stock is 27. The k=0 option would make it divisible by five, so the preceding proof and the universal gap force k=27 and m_x=1 on each. Every occupied tester must then contain at least two of these rays, and cannot contain three because none of ±1±1±1 is zero modulo five. For each x, the following budget is exact: the sum over other y of 16−c_xy, plus the sum over its 400 testers of (number of other rays besides x and its necessary companion), is 26·16−400=16. An orthogonal pair has equal tester sign at all sixteen common testers, so at least four rays are needed in each, using at least 32 units of this budget. A tangent pair (d²=1) uses eight missing slots and needs at least four rays on its eight joint testers, using at least 24 units. Neither can occur. Hence d²=4 except possibly for pairs with d²=2 and c=0; these pairs use 16 units apiece and form a matching M. The Frobenius Gram is now −3I−2 A_M+4J. The first two terms are nonsingular (isolated spots have coefficient −3, two-by-two blocks have eigenvalues −3±2 modulo seven), so its rank is at least 26>21. This also rules out 27. Stock 26 likewise cannot have k=0 and cannot have k≥27. No conclusion about stock 28 or arbitrary multiples of five follows.

The Gram rank argument applies to any nonsingular symmetric ambient form: replace x x^T by the rank-one selfadjoint endomorphism v ↦ x(x·v); its trace-pairing Gram has entries (x·y)^2, and the ambient selfadjoint space has dimension 21. Global 014 and the native flags are unrestricted. The previous [G335=5B modulo seven](../2026-12-22-terminal-six-shell-7-49-343-congruences/README.md) still holds. Neither this proof nor that congruence is by itself an exclusion of any complete new B endpoint.

Run `python3 verify.py` for the finite arithmetic companion. The geometric rank argument and the applicability of the linked fixed-H law were also checked independently.
