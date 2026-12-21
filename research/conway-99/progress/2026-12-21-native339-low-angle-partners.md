# Actual low-angle partners at a native 339

Zhang, Yongxian

Use an SRG\((99,14,1,2)\) and the original-seven zero class. For an actual native raw \(339\) field \(h\) and a true \(337\) \(b\), the centered angle \(-14\) means the ordinary scalar product \(b\cdot h=-3\) (both charges are three). This note describes actual angle partners. It does not assert that any angle partner exists, or any numerical lower bound on the angle census.

## The exact partner and its types

The field
\[
 c=-b-h-1
\]
has charge three and norm \(37+39+99-6-132=37\), hence is true \(337\). The same construction sends \(c\) back to \(b\); in particular \(c\cdot h=-3\). The identity \(b+c=-h-1\) gives the coordinate types directly:
* A \(+2\) in \(h\) makes the partner impossible, since it would require \(b+c=-3\).
* A \(+1\) of \(h\) is negative in both \(b,c\); these sites exhaust \(N_b\cap N_c\).
* A zero of \(h\) is negative in exactly one of \(b,c\), and zero in the other.
* A \(-1\) of \(h\) has \((b,c)\) equal to \((0,0),(1,-1),(-1,1)\).
* A \(-2\) of \(h\) has \((b,c)\) equal to \((1,0)\) or \((0,1)\).

The pair has no fixed point, because a true \(337\) has positive sites and the two positive shores must be disjoint. In the unit \(h\) case there are three common negative sites, and each positive pair lies entirely in the other field's negative shore. In the single-negative-double case there are two common negative sites; exactly one of the four positive slots is opposite a zero, at the double \(z\), and the other three are opposite negatives. Thus the 60 zeros of a unit \(h\) split \(30+30\) between the two negative shores, and the 63 zeros of the single-double \(h\) split \(31+32\), respectively orienting the two fields by whether they are positive or zero at \(z\). These are the two non-Hoffman cases of native \(339\) in the [native Hoffman-stock classification](../2026-12-21-native339-empty-Hoffman-four-six/README.md).

For later use, when \(h\) has a single double \(z\), \(u=h+d_z\) has charge four and norm 46. Its positive \(+1\) at \(z\) exhausts its defect \(\|u\|^2-44=2\); all other values are \(0,-1\). Thus the two positives \(x,y\) of \(h\) both see \(z\), all 12 of its other neighbors are \(h\)-zero, and no negative singleton of \(h\) sees \(z\).

If every true \(337\) has triangle-free negative shore, a literal triangle \(h=D_T\) has no angle partner. An edge \(xy\) in the positive set of a true unit \(h\) must have its cap \(z\) zero in **both** partners. Indeed the [native no-\(014\) hypothesis](../2026-12-21-native339-empty-Hoffman-four-six/README.md) rules out a positive induced \(P_3\) (reflect its three stations to get native norm 14) and a zero cap on a positive edge (reflect the capped triangle to get the same norm). If the positive triple itself is a triangle then \(h=D_T\); otherwise a positive edge has a negative cap in \(h\). The cap cannot be negative in either partner by triangle freedom. If it were positive in one it would be negative in the other by the coordinate rules. Also, on the same hypotheses, a positive edge \(xy\) of a nonliteral unit \(h\) gives the true native \(123\) field \(h-D_{\{x,y\}}\), with old edge \(xy\) negative and its cap positive. Unitarity follows because the third old positive misses both endpoints, and the station values at the endpoints are 2.

## An inverse price at specified positive pairs

Now suppose \(121,228,230\) are absent, as on the last-six support. Fix \(h\) and the two actual physical positive pairs \(A,B\) of its two partners. In the single-double case orient so the source pair \(A\) omits \(z\) (so the opposite pair \(B\) contains it); in the unit case either orienting convention works. For two distinct sources \(b_i,b_j\) with positive pair \(A\), let \(c_i,c_j\) be their partners and let \(d\) be the Hamming distance between the two sign assignments on the zero set \(Z\) of \(h\). The actual unit neutral difference \(b_i-b_j\) has squared norm \(d\): outside \(Z\) all their coordinates agree. The **crossed** difference \(f=b_i-c_j\) is neutral of norm \(76-d\). Outside \(Z\), its square contributions total 16 in the unit case and 13 in the single-double case; the zeros have complementary assignments for the crossed pair. On both sites of \(A\), \(f=+2\).

In particular \(d=56\) is impossible, because a norm-20 neutral double would shift to charge magnitude one and norm 15, below the short-shell floor. For \(d=42\), the field \(f-D_A\) is charge \(-2\) and norm 28. Either sign of a double in it would shift to charge \(-1\) norm 15 or charge \(-3\) norm 31; both are below the corresponding floors. Larger magnitudes are even more immediately excluded. Hence this case produces a genuine \(228\), impossible on the stated face.

If we additionally fix the source's **signed original-seven class**, then \(b_i-b_j\) really is native neutral, so \(d\in\{28,42,56\}\) given native norm 14 is absent. Consequently \(d=28\) is the sole distance in that specified class. Its size is at most 20 for unit \(h\) and 22 for single-double \(h\), with the anticomplete unit case improved to two below. To see this, a difference of color vectors is supported on \(Z\) and lies in the kernel of the positive semidefinite matrix \(A_Z+4I\). In the unit case \(|Z|=60\) and \(\sum_{x\in Z}d_Z(x)=456+8e(P_h)\le464\) by the \(h\) row; hence
\[
 \operatorname{rank}(A_Z+4I)\ \ge\ \left\lceil \frac{240^2}{16\cdot60+464}\right\rceil=41.
\]
In the single-double case \(|Z|=63\) and \(\sum d_Z=496+8[x\sim y]\le504\), giving rank at least \(42\) by \(252^2/(16\cdot63+504)\). The two affine dimensions are at most 19 and 21 respectively, and a nontrivial equidistant set in dimension \(j\) has at most \(j+1\) members. This cap is **not** claimed across different source residues.

## Anticomplete unit station pairs: a five-distance restriction independent of residue

For unit \(h\) only, if in addition \(A,B\) have no edge between them, the field
\[
 w=f-D_A+D_B
\]
is neutral of norm \(48-d\), takes \(-1\) on \(A\) and \(+1\) on \(B\). Indeed \(\|D_A-D_B\|^2=84\) and \(f\cdot(D_A-D_B)=56\). Suppose the absent true shells include \(018,024,026,121\). The neutral floor gives \(d\le34\). Absences \(018,024,026\) apply to \(b_i-b_j\), and they also exclude the possibilities \(48-d=18,24,26\): a double in those raw neutral shells shifts to charge magnitude one with norms \(13,19,21\), impossible respectively by the low floor or the absence of true \(121\). Finally \(d=34\) would make \(w\) a true Fano \(014\), but in that field two points in one shore have exactly one common nonneighbor in the other shore (the opposite nonneighbor incidence is the Fano plane). The anticomplete \(A,B\) contradict this. Thus, with no source-residue assumption,
\[
 d\in\{14,16,20,28,32\}.
\]
If \(d=28\), the output \(w\) is genuine \(020\); if \(d=32\), it is genuine \(016\). For \(d=28\), a prescribed \(w\) and fixed \(h,A,B\) recover the unordered two-source pair: they recover the sum \(b_i+b_j\), and its odd coordinates are the common difference mask. Two different decompositions with the same sum and mask would give, by taking the half-sum and half-difference of the two oriented unit norm-28 differences, two nonzero, disjoint signed-unit neutral fields of total squared norm 28. They would both be true \(014\), contrary to the [disjoint-Fano obstruction](../../unpublished-neighbor-sieve/two-fano-core.md). This is an inverse price at the fixed physical marks, not an unrestricted upper bound for the all-graph census.


## At most two simultaneous distance-28 sources at anticomplete unit stations

Continue with unit \(h\), fixed anticomplete \(A,B\), and \(Z=\{h=0\}\). Write \(d_A,d_B\) for the numbers of neighbors in the respective two-sets, and put \(s=d_A-d_B\) on \(Z\). Each true source \(b\) has exactly 30 negatives \(X=N_b\cap Z\) there; define \(\sigma=+1\) on \(X\) and \(-1\) on \(Z\setminus X\). Denote \(\sum_{a\in A}d_{P_h}(a)\) and \(\sum_{y\in B}d_{P_h}(y)\) by \(t_A,t_B\). The \(b\) rows at \(A\) and \(B\) give respectively \(d_X(a)=10-d_{P_h}(a)\) and \(d_X(y)=2-d_{P_h}(y)\): the other negatives are \(P_h\cup B\), and \(A,B\) are anticomplete. Hence \(\sum_Xs=16-t_A+t_B\). The \(h\) row at all four roots (they are \(h\)-negative) gives \(d_Z=12-2d_{P_h}\). Therefore \(\sum_Zs=2(t_B-t_A)\) and
\[
 \sigma\cdot s=32 .
\]

The full vector \(A_{\rm graph}(1_A-1_B)\) has squared norm 48, by \(A_{\rm graph}^2=12I-A_{\rm graph}+2\mathbf{1}\mathbf{1}^{\mathsf T}\), the vanishing coordinate sum, and independence of the four roots. Thus \(\|s\|^2\le48\) on \(Z\). For any three sources let \(v=\sigma_1+\sigma_2+\sigma_3\) and \(D=d_{12}+d_{13}+d_{23}\), with distances measured on \(Z\). Then \(\|v\|^2=540-4D\), so there are \(60-D/2\) sites with \(|v|=3\). Pointwise \(v s\le s^2+2[|v|=3]\), since \(s\in\{-2,-1,0,1,2\}\). Consequently
\[
 96=v\cdot s\le48+2(60-D/2)=168-D,\qquad D\le72 .
\]
Three pairwise distance-28 sources would give \(D=84\), impossible. The cap of two also applies in any fixed original source residue at these stations. Without fixing a residue, a triple containing a distance-32 pair must have its other two distances sum to at most 40; two distance-28 pairs force the third distance to be at most 16. These are prices for actual fibers, not claims any partner or fiber is forced.
