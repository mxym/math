# An active square and a two-cap 226 pay in actual four-contact tips

Zhang, Yongxian

Suppose two genuine charge-two norm-26 fields b and c have the same positive diagonal P={p,q}, with neither common cap negative in b and both common caps H={h,z} negative in c. At every rank, independently of the other fields present, their half-squared distance satisfies **12≤s≤16**. On the L+226 first-entrance support only **14, 15, 16** remain. At these three distances c must have respectively at least **2, 3, 4** four-contact tips among a specified set of its zero tips. These are forced physical contacts, not an exclusion of coexistence.

Use the [actual square frame](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a). L consists of four different triangle partners of the square edges; the four L are negative for both fields. The four ten-tip wings V_v at the corners are disjoint and a tip in V_v sees no other corner. In V_p,V_q the negative counts per wing are six in b, four in c. In V_h,V_z only b is negative, on four each. These eight sites form b's isolated negative set F. The ten negatives of c beyond the four wings and the square are its isolated negative set T. Neither F nor T sees any signed point of its own field. In particular both sets miss P,L; T also misses H whereas each F-site sees one H-corner.

In V_p union V_q write A for the joint negatives and U for the joint zeros. Since 6+4=10, in each wing these sets have equal size. Write k=|A|=|U|. The common negatives are L union A; from |neg(b)|=24 we have s=20−k, and k≤8 since b has only four zero tips per wing.

Write D_P=(3I−Adj)(e_p+e_q). The integral field Y=b+c−D_P is signed-unit. Its **entire** positive shore is H union U and its **entire** negative shore is the disjoint union P,L,F,T,A. Indeed D_P is 3 on P, −2 on H, −1 on L and on V_p,V_q, zero elsewhere. Every negative station in an integral charge-two unit field has equal numbers of positive and negative neighbors, by (Adj+4I)Y=−4·1. For x in F the only available negative neighbors are T (all others are negative or positive in b, or x is in the independent F itself); its positive neighbors consist of its own H-corner and any U-neighbors. For t in T the only available negative neighbors are F, and the only positive neighbors are in U. Both pointwise identities hold:
~~~
deg_T(x)=1+deg_U(x)   (x in F),
deg_F(t)=deg_U(t)     (t in T).
~~~
Each u in U meets exactly two F points. For completeness, let u belong to V_p. A zero tip of b there needs five negative neighbors: at most one in N(p), its mate, and at most two in N(q), by codegree, hence at least two in F. At most one comes from V_h since h,u already share p, and at most one from V_z for the same reason. The argument for q is identical. Consequently
~~~
sum_{u in U} deg_T(u)=e(F,T)=8+2k.
~~~
The [rank-independent isolated-negative degree theorem](https://github.com/mxym/math/commit/f8ca103f7baeda52cf9330b6ec627239b9d64b67) gives each degree at most four (and at least two on these two-cap positive-side zero tips). Therefore 8+2k≤4k, giving k≥4 and s≤16. If h_4 of the k tips see four, the sum is at most 3k+h_4, so h_4≥8−k=s−12; equivalently the total deficit from four is 2k−8. Finally intersect with the [L+226 same-positive spectrum](https://github.com/mxym/math/commit/5401ba9e6eb3bb421cf9ab318a872db898827137).

The [diagonal switch](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/u226-full-root-row.md) gives another c=0 field on H. Its isolated negatives are precisely the eight zero tips of b in V_p,V_q. Thus U is independent. The eight negative tips of c in V_p,V_q induce four matching edges, and precisely 8−k of them lie outside A, all in the switch's independent isolates. Every one of these uses a different partner in A. Hence A induces exactly k−4 edges. In particular at s=16 both A and U are independent four-sets, and every y in A has exactly one U neighbor: in Y its only negative neighbors are its own root in P and neighbors in A (it is a free negative tip of c, misses all leaves and both F,T), and it misses H. Every u in U then has exactly one A neighbor: Y at u needs eight more negative than positive neighbors; H,U are independent and u meets one P, two F and four T, with no leaves (secondary tips are negative in b). This proves that the two four-sets are matched bijectively. No estimate here treats a four-contact of a different field as identical.

Run python3 -IB verify.py for the complete tip-population and matching arithmetic.
