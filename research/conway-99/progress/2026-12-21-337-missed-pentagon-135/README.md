# Pentagons missing a root: zero-deck saturation and the actual 135 inventory

Zhang, Yongxian

Assume absence of both signed-unit 026 and unit121 in the whole graph. Let \(B\) count true337s, \(U135,U234\) their genuine signed-unit companion shells in the same convention, and let \(C_5^{\rm miss},C_5^{\rm both}\) count actual marked induced negative pentagons of true337s missing a positive root and meeting both positive roots, respectively. These two classes partition the flags. There is no \(\theta\) assumption.

## A missed 337 root has a saturated zero deck

For a true337 \(b\) with roots \(p,q\) and an induced negative pentagon \(C\) missed by \(p\), use the [literal pentagon transfer](../2026-12-21-337-negative-pentagon-135-flags.md)
\[
g=-b-\mathbf1-D_C,\qquad D_C=\sum_{x\in C}(3I-A)e_x .
\]
This is raw charge one, cost 35. Its value at \(p\) is \(-2\); every old zero \(z\) has \(g(z)=-1+d_C(z)\). Absence of 026 and 121 removes **all** positive-double cells of raw135 by the [published double-profile census](../2026-12-20-conway-135-double-profile/README.md), and raw135 has no magnitude above two. Hence each of the four old zero neighbors of \(p\) hits \(C\) at most twice.

Each of the five \(C\)-vertices has two common neighbors with \(p\), since \(p\) misses them. Each is either an old zero neighbor or an old negative neighbor of \(p\); the two positives are nonadjacent. The latter contacts are edges leaving \(C\) at vertices seeing \(q\): a negative site of \(C\), missing \(p\), has degree \(2+d_q\) in the negative shore and uses two edges on the cycle. At most three vertices of \(C\) can see \(q\), since any four sites of an induced \(C_5\) induce a four-path and the graph on \(N(q)\) is a matching. Thus at least \(10-3=7\) of the contacts come from the four zero neighbors of \(p\). Each of those four is hit, with contact counts sorting to \((1,2,2,2)\) or \((2,2,2,2)\). In particular the other root must meet \(C\), so precisely one root is missed. This argument also gives a direct proof of impossibility if any particular zero neighbor of \(p\) misses the pentagon.

## Inverse price in the missing-root 135 cell

The possible raw135 profiles here are cell00, cell10 and cell20 (indices count negative and positive doubles, respectively). A pentagon with both roots hit maps to cell00, while a missed root gives cell10 or cell20. Cell20 is the literal two-root companion \(b_0-d_u-d_v\) of a true337. Its negative singles are exactly the old negative sites missing both roots, which induce a union of paths by the [far-negative graph theorem](../2026-12-20-337-short-paths.md). Thus there is no pentagon in cell20.

For cell10 the [raw135 positive-edge census](../2026-12-21-135-raw-positive-edge-budget.md) gives eleven positive singles, twenty negative singles, no positive double, \(e(P)\le7\), and \(j=d_P(x)\in\{6,7\}\) at the one negative double \(x\). Its total positive-neighbor incidence sum over negative singles is \(66+2e(P)-2j\le68\). The negative-single row requires at least two positive neighbors at each negative single, and at least four at each site of an induced negative pentagon. Any two such pentagons in one raw135 are vertex-disjoint, by the [full induced-cycle inverse theorem](../2026-12-21-337-negative-hexagon-exits.md). Three pentagons would thus consume at least \(2\cdot20+2\cdot15=70\) incidences, impossible. This gives at most two pentagons per cell10 field.

More importantly, none of the \(8B\) cell10s from the nonunit 234 branch can have a pentagon at all. The [double-profile census](../2026-12-20-conway-135-double-profile/README.md) removes the negative double of cell10 by a station to a positive-single flag of raw234. On the present face a raw234 is either unit or \(w=b_0-d_u\) with one negative double at an old 337 root \(u\), and there are exactly two such latter fields per old \(b_0\), with that root marked. The five positives of this \(w\) are the other old root and the four old zero neighbors of \(u\). Shifting down at the other root yields cell20. Shifting down at any of the four zeros \(z\) of \(b_0\) gives exactly the \(8B\) cell10s in question:
\[
g=b_0-d_u-d_z.
\]
The negative singles of \(g\) are \(u\), isolated among them, and the old \(b_0\)-negatives that miss both \(u\) and \(z\). Indeed \(g(u)=-1\), \(g(z)=-2\), and away from those two \(g(w)=b_0(w)+A_{wu}+A_{wz}\). An induced negative-single pentagon in \(g\) would therefore be one of \(b_0\)'s negative pentagons missing both \(u\) and its zero neighbor \(z\), contradicting the zero-deck saturation just proved.

The exact old cell count is \(N_{10}=6U234+8B\) in this no026/no121 scope (substitute \(U=E=J=V=0\) into the published table). Under the two absences all unit234s have independent positive shore, so their six positive-single flags are precisely the remaining cell10 inputs. Hence
\[
 C_5^{\rm miss}\le12U234.
\]
Combined with the [both-root pentagon price](../2026-12-21-337-negative-pentagon-135-flags.md), this gives
\[
 5(C_5^{\rm both}+C_5^{\rm miss})+
 3\sum_{h\in U135}t_3(h)
 \ \le\ 19U135+60U234 .
\]
Here \(t_3(h)\) counts negative triangles on an actual unit135. The sum counts the same literal orientation throughout. The transfer does not impose that any pentagon exists, nor that its raw stock is disjoint from unrelated 135 demand.

## Companion observation for raw 234 square cells

The following shape-specific square bounds can be used independently (do not identify the raw and unit 234 inventories). The [234 square theorem](../2026-12-21-234-337-negative-squares.md) already bounds the unit cell by six inverse squares when 026 is absent. In a raw234 single-negative-double cell, write \(w=b_0-d_u\) as above. Its five positive singles are independent by no026 (the local matching has no \(PZZ\) for a 337 positive, and the other root shares only negative common neighbors with \(u\)). Exactly four of those positives see the double \(u\). Thus the positive-neighbor count over the negative singles is \(5\cdot8-2\cdot4=32\). Each of the disjoint inverse negative-single squares uses at least eight such incidences (the negative-single row is zero, and a square uses two negative adjacencies at each corner). There are at most **four** inverse squares in this nonunit cell.

A raw234 with one positive double at \(x\) is \(v+d_x\) with \(v\) unit121 and \(x\) negative in \(v\), by the published raw234 split. Its negative singles outside \(N(x)\) are old negatives of \(v\), hence independent. If it had a negative-single square \(C\), its inverse 337 at \(x\) would have value \(-3+d_C(x)\), forcing \(d_C(x)\ge2\). An exterior point can see at most two square corners by the nonadjacent codegree rule, and if two, they are adjacent. The remaining two corners are also adjacent and outside \(N(x)\), contradicting independence. Hence the positive-double cell has **no** inverse square at all. This last cell observation does not need a 121 absence hypothesis; on the last-six face that cell is already absent.
