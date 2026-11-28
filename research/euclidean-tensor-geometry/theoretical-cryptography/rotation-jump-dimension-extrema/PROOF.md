# Rotation-jump schedules and sharp dimension bounds at fixed type

## 1. Statement

Let \(\alpha\in(0,1)\) be irrational, with consecutive convergent denominators \(q_n\). Suppose there is an increasing sequence of indices \(k_j\) such that, writing \(q=q_{k_j}\) and \(Q=q_{k_j+1}\) at stage \(j\),
\[
 \frac{\log q_{k_j+1}}{\log q_{k_j}}\longrightarrow\kappa>1,\qquad
 \frac{\log q_{k_{j-1}+1}}{\log q_{k_j}}\longrightarrow0,                  \tag{1}
\]
and all partial quotients except the entries \(a_{k_j+1}\) are one, aside from finitely many initial entries. These are isolated, logarithmically separated large jumps. Irrationals of this form exist for every \(\kappa>1\): at a selected denominator \(q\), append the digit \(\lfloor q^{\kappa-1}\rfloor\); then append ones until the next selected denominator is at least \(Q^{j+2}\), where \(Q\) was the denominator immediately after the previous selected digit. A finite starting segment can ensure positive large digits. The continued fraction has Diophantine class \(\kappa\) in the convention of Kra and Schmeling: the limsup of \(\log q_{n+1}/\log q_n\) is \(\kappa\), or equivalently the type defined using \(\|q\alpha\|<q^{-\mu}\) has threshold \(\mu=\kappa\). This follows from consecutive-denominator error bounds and the best approximation property.

Use either of two nested sequences of cut sets on the unit circle, each containing exactly \(n\) points at level \(n\):
\[
 \{i\alpha\bmod1: i\in[0,n-1]\cap\mathbb Z\}\quad\text{or}\quad
 \{i\alpha\bmod1: i\in[-\lfloor(n-1)/2\rfloor,\lfloor n/2\rfloor]\cap\mathbb Z\}.
                                                                            \tag{2}
\]
Both start at the cut 0; each subsequent level adds exactly one point. Let \(K\) be the compact split range: use \([0,1]\) cut at 0, with two distinct copies of each interior orbit cut (its left and right sides) and endpoints 0 and 1 retained separately. This can be realized as the closed range of a cumulative sum of strictly positive summable weights at the successive interior cuts, using both one-sided limits at the jumps. Define the ultrametric \(d\) on this space by \(d(x,y)=1/m\) for distinct points whose first separating interior cut has index \(m\geq1\) in the order after 0. Let \(\nu\) denote the canonical probability that assigns each level cylinder the length of its angular gap (the image of Lebesgue measure; the split endpoints have zero mass).

**Theorem.** Under (1), for either sequence (2),
\[
       \dim_H(K,d)=\frac1{\sqrt{\kappa}},
       \qquad
       \dim_H(\nu;d)=\frac1{\kappa}.                                      \tag{3}
\]
Here \(\dim_H(\nu;d)\) is the infimum of Hausdorff dimensions of Borel sets carrying full \(\nu\)-mass. The first equality requires a measure different from \(\nu\). It is obtained by distributing each parent mass into a controlled number of early short children that remain unsplit until the end of the jump.

**Applications.**
1. For an irrational contracted rotation with this slope, the threshold exponent for the gauges \(h_s(r)=(\log(e/r))^{-s}\) is exactly \(1/\sqrt{\kappa}\). No value of the measure at the threshold is claimed.
2. For the *classical* Denjoy minimal set \(\Omega_\alpha^\delta\) with the same slope and gap lengths \(\ell_i=c_\delta(|i|+1)^{-1/\delta}\), \(0<\delta<1\), Section 7 proves
\[
    \dim_H\Omega_\alpha^\delta=\delta s_\delta,\qquad
                  \kappa(1-\delta)s_\delta^2+\delta s_\delta=1,\quad s_\delta>0 .
\]
The metric here is the ordinary circle metric, not the first-separator metric. In particular the value \(\delta/\kappa\) asserted for every slope of class \(\kappa\) in Kra–Schmeling's classical-case equality does not hold on (1). This does not challenge the general lower bound \(\delta/\kappa\). Combined with Edwardes's upper bound, the formula also gives the lower intermediate spectrum of this sparse family.

Sections 5–6 record the basic transfer and the exact source comparison. Section 7 proves the sharper weighted-geometric equality independently of the earlier claimed formula. Sections 8–9 put both equalities in a sharp range at fixed Diophantine class: the natural probability has a dimension determined by the class alone, but the support attains different endpoint dimensions for separated jumps and for long runs of consecutive jumps.

## 2. Prefix partitions and elementary continued-fraction bounds

At level \(n\), the open angular gaps correspond to disjoint clopen cylinders of \(K\), including the appropriate split endpoints. In a gap from \(x\) to \(y\) in the order on \([0,1]\), the left edge is the right copy of \(x\), and the right edge is the left copy of \(y\); at 0 and 1 these are the respective unsplit line endpoints. Two points in a level-\(n\) cylinder have identical bits at cuts numbered \(1,\ldots,n-1\), so \(\operatorname{diam}_d C\leq1/n\). Conversely, if a set has \(d\)-diameter \(1/m>0\), its points agree at cuts before \(m\). It lies in a level-\(m\) cylinder of the same diameter: the smallest separating index over its pairs is attained and some pair differs at that index. The compact topology follows, for example, from the realization with summable weights: a cut of index \(m\) separating two points places a gap of strictly positive weight between them, while agreeing at the first \(m-1\) cuts bounds their Euclidean distance by the tail sum. Thus these two descriptions yield the same clopen prefixes and compact topology.

If \(q,Q\) are consecutive convergent denominators with \(p/q\) the first convergent and \(\varepsilon=|q\alpha-p|\), then
\[
          \frac1{q+Q}<\varepsilon<\frac1Q .
\]
For \(0<i<Q\), \(\|i\alpha\|\geq\varepsilon\). At any depth \(q<n\leq Q\) the smallest gap is exactly \(\varepsilon\): all differences between the consecutive indices in (2) have absolute value smaller than \(Q\), and two such indices differ by \(q\). The first \(q\) points, viewed as a translated sequence of \(q\) consecutive indices, lie within \(1/Q\) of a mesh of spacing \(1/q\). Hence at depths \(n\geq q\) the largest gap is at most \(1/q+2/Q\leq3/q\). At depth \(q\) the smallest gap is greater than \(1/(2q)\), by taking the previous convergent and using that pair differences are smaller than \(q\). These statements apply to either consecutive-interval cut order (2). Constants may ignore finitely many repeated initial denominators.

Between the end \(Q_j=q_{k_j+1}\) of a selected jump and the next selected starting denominator \(q_{j+1}=q_{k_{j+1}}\), the largest gap at every depth \(n\) is at most \(6/n\). In fact, for \(Q_j\le n<q_{j+1}\) the largest convergent denominator \(r\le n\) has next denominator at most \(2r\), since the intervening digits are one. Use \(r\ge n/2\) and the bound above. At the endpoint \(q_{j+1}\) itself use \(3/q_{j+1}\), which is valid even though its next digit is large.

## 3. Upper dimension and the dimension of the angular probability

For consecutive \(q,Q\) with \(Q/q\to\infty\), take any depth \(n\) with \(q\le n=o(Q)\). For each index \(i\) present, the cut \(i\alpha\) is within angular distance \(n/(qQ)\) of the mesh point \(ip/q\bmod1\); in both ranges (2) one has \(|i|<n\). The cut clusters for distinct residues are disjoint for large \(Q/q\), and all \(q\) mesh residues occur. Each hull has actual level-\(n\) cuts as endpoints; on the circle the zero hull may straddle 0, but zero is itself a cut, so it only cuts that hull into its two constituent real intervals. The hulls have total length at most \(2n/Q\). There are exactly \(q\) between-hull level-\(n\) gaps. Within the hulls, use the level-\(Q\) gaps. Since their lengths are at least \(1/(2Q)\), their number is at most \(4n\). Replacing cylinders by descendants is a cover of all split copies, even if a hull is a singleton. This two-depth cover of \(K\) has \(s\)-cost at most
\[
                          qn^{-s}+4nQ^{-s}.                              \tag{5}
\]
For \(1/\sqrt{\kappa}<s<1\), choose \(n=\lfloor(qQ^s)^{1/(1+s)}\rfloor\) along the selected jumps. Then \(n/q\to\infty\), \(n/Q\to0\), and (5) is \(O((q/Q^{s^2})^{1/(1+s)})\to0\). This proves the required upper bound for the entire space.

For the lower bound on \(\dim_H(\nu;d)\), fix \(s<1/\kappa\). Choose \(\kappa'>\kappa\) with \(s<1/\kappa'\); eventually every consecutive pair \(q,Q\) satisfies \(Q\le q^{\kappa'}\). At \(q\le n<Q\), each cylinder has mass at most \(3/q\le3 n^{-1/\kappa'}\le 3n^{-s}\). By the preserved-diameter cylinder replacement of Section 2, any sufficiently fine cover has \(s\)-cost at least a constant times its covered \(\nu\)-mass, so every full-mass Borel set has dimension at least \(s\).

For the matching upper bound on the measure dimension, fix \(s>1/\kappa\). We may assume \(s<1\), and choose a fixed \(0<\theta<\min(\kappa-1,\kappa-1/s)\). At the selected jumps take \(n=\lfloor Q q^{-\theta}\rfloor\). The union of between-hull cylinders has \(\nu\)-mass at least \(1-2n/Q\to1\) and \(s\)-cost at most \(q n^{-s}\to0\). Pass to a subsequence with these costs summable. Its limsup of between-hull unions has full \(\nu\)-mass: every tail union has mass one since the individual masses tend to one. The same limsup has \(\mathcal H^s_d\)-measure zero since its covers by all cylinders of successive tails have diameter cutoffs and total costs tending to zero. This proves the second equality of (3). In particular estimating just the size of a \(\nu\)-typical set can give a strictly smaller exponent than the dimension of \(K\) itself.

## 4. Lower dimension of the entire space: stable short children

We prove the first lower bound in (3) by a probability construction valid for each fixed \(0<s<1/\sqrt{\kappa}\). Discard finitely many selected jumps if necessary and start from the canonical probability \(\nu\); all discards will be justified by limits independent of the individual cells. Write \(\mu_{j-1}\) for the probability entering stage \(j\), whose density relative to \(\nu\) is at most \(D\), with \(D=2Q_{j-1}^{\,1-s}\) after the preceding stage and \(D=1\) initially. At depth \(q=q_j\), the inherited mass of every parent is at most
\[
                  A_j=6D/q .
\]
Choose \(B=\lceil A_j Q^s\rceil\ge1\) and a depth \(n_*=2(B+1)q\). From (1),
\[
   D=q^{o(1)},\qquad
   n_*\ll DQ^s+q,\qquad
   \frac{n_*}{Q}\longrightarrow0,\qquad
   A_j n_*^{\,s}\le q^{-1+\max(s,\kappa s^2)+o(1)}
                          \longrightarrow0.                             \tag{6}
\]
Here the fixed multiplicative constants can be absorbed in \(q^{o(1)}\); \(\kappa s^2<1\) and \(s<1\). Thus we may require \(n_*<Q\), \(B\varepsilon<1/(2q)\) and \(A_j n_*^s\le1\) at every retained stage. When starting at a later stage, setting \(D=1\) in place of the preceding upper bound cannot enlarge \(A_j\) or \(n_*\).

For each angular parent at level \(q\), take its endpoint \(i\alpha\bmod1\) from which the direction of \(q\alpha-p\) enters that parent, where \(i\) is the endpoint's index in the initial block. Both signs of \(q\alpha-p\) are allowed. Starting there, the consecutive points with indices
\[
                         i,\ i+q,\ \ldots,\ i+Bq
\]
lie inside or at the endpoint of that parent and cut out \(B\) successive open arcs of length \(\varepsilon\). The arcs lie in the parent since its length is larger than \(1/(2q)\) and \(B\varepsilon<1/(2q)\). The largest of these forward indices is at most \((B+1)q-1\) in the first order of (2), and at most \((B+1)q\) in the centered order. Their smallest indices are no smaller than the old block's minimum, so all are present by depth \(n_*=2(B+1)q\) in either order. Their endpoint distances are \(\varepsilon\), the minimum distance of distinct cuts at level \(Q\). Therefore no further cut through level \(Q\) can lie inside any of these arcs, for it would give two cuts at distance less than \(\varepsilon\). In particular each arc represents **the same** child cylinder at every depth from \(n_*\) to \(Q\). The split copies at its boundaries are part of the corresponding clopen child; the arc may not cut past the parent at angle zero.

Define \(\mu_j\) by giving each of those \(B\) stable children exactly \(1/B\) of its parent's \(\mu_{j-1}\)-mass, distributed proportionally to \(\nu\) inside the child. Assign no mass elsewhere. This preserves each \(q\)-parent mass and makes \(\mu_j\) a probability. The mass per child is at most \(A_j/B\le Q^{-s}\). As the angular length of every child exceeds \(1/(2Q)\), the new density is at most \(2Q^{1-s}\), as required for the induction. For all depths in this stage we have the following uniform bounds for \(\mu_j(C)\):
- If \(q\le n\le n_*\), the mass of a level-\(n\) cylinder is at most its parent's mass \(A_j\le n_*^{-s}\le n^{-s}\).
- If \(n_*\le n\le Q\), each nonzero mass is in one stable child, of mass at most \(Q^{-s}\le n^{-s}\).
- If \(Q\le n\le q_{j+1}\), the density bound and the angular mesh estimate give \(\mu_j(C)\le 12Q^{1-s}/n\le 12n^{-s}\).

Any later stage preserves the masses of all cylinders at and above its starting level in the tree hierarchy (that is, all depths at most its starting \(q\)). Thus for each fixed cylinder the sequence of masses stabilizes. Compactness gives a subsequential weak limit of the probabilities on \(K\). All cylinder indicators are clopen, so the limit \(\mu\) has those stabilized masses and satisfies
\[
                         \mu(C_n)\le C_s n^{-s}
\]
uniformly at every depth. Enlarge \(C_s\) for the finitely many initial levels. This bound also shows the limit is nonatomic because a point has cylinders at arbitrarily large depths. If an arbitrary set of positive \(d\)-diameter \(1/m\) is covered by its containing level-\(m\) cylinder as in Section 2, its \(\mu\)-outer mass is at most \(C_s m^{-s}\). The mass distribution argument for all covers gives \(\mathcal H^s_d(K)>0\). Let \(s\uparrow1/\sqrt{\kappa}\). This completes the first equality of (3).

Notice the two distinct bounds in (6). The condition \(n_*/Q\to0\) keeps the early stable cells in their original parent. The condition \(A_j n_*^s\le1\) is what controls intermediate levels before their release. Resetting the density to \(2Q^{1-s}\) at every stage, followed by logarithmically long bounded-digit bridges, is essential; no uniform reset is asserted for arbitrary adjacent large jumps.

## 5. Transfer to logarithmic and classical Denjoy gauges

When the successive forward cuts have jumps \(w_m=(1-a)a^{m-1}\), the closed range is the irrational contracted-rotation limit set by Janson–Öberg. Given any nontrivial subset with first separating index \(m\), its Euclidean diameter lies between \(w_m\) and \(a^{m-1}\), by subtracting the positive-weight prefix sums for its ordered values. Thus \(h_s\) of its Euclidean diameter is \((\log(1/a))^{-s}(1/m)^s(1+o(1))\) uniformly over all subsets as \(m\to\infty\). The fine-cover infima in the two metrics have exact proportionality, including the comparison for every subset with both split endpoints. This proves Application 1, in which logarithmic dimension means the zero/infinity threshold, not the value at the threshold.

For classical Denjoy, use the centered order of (2). The orbit point at 0 has its own open gap \(J_0\) of positive length. Cut the geometric circle inside \(J_0\) and view the minimal set in the closed line segment from one end of \(J_0\) to the other in the complementary direction. For distances below \(|J_0|\) the Euclidean circle distance and the direct distance in this line segment agree, because any path across \(J_0\) has length at least \(|J_0|\). The gap over each later cut has weight \(c_\delta(|i|+1)^{-1/\delta}\), where the index \(i\) has absolute value at most the depth in the centered order. Thus a first separating index \(m\) places a geometric gap of length at least \(c'_\delta m^{-1/\delta}\) between two points. For an arbitrary nontrivial set \(S\) of sufficiently small geometric diameter, choose a pair attaining the least separating index over pairs. Then
\[
               (\operatorname{diam}_d S)^s
                 \le (c'_\delta)^{-s\delta}
                         (\operatorname{diam}_{\rm geom} S)^{s\delta}.
\]
Singletons have cost zero. Using the Frostman bound of Section 4, or the fine-cover comparison, every such cover of the classical minimal set has positive \(s\delta\)-dimensional cost. Let \(s\uparrow1/\sqrt{\kappa}\) to obtain the preliminary bound
\[
                     \dim_H\Omega_\alpha^\delta\geq \delta/\sqrt{\kappa}. \tag{4}
\]
Section 7 improves this to the exact value. Neither transfer identifies the geometric measure attached to the constructed probability with the invariant probability of the dynamical system.

## 6. Prior formula, a specific obstruction in its proof, and scope

Kra–Schmeling use the same denominator type convention in [KS02], Definition 2.8, and the same classical \(\ell_i\) in Definition 2.2. The accepted journal version, Corollary 3.2, printed p. 328, asserts for all \(0<\delta<1\) and every slope of class \(\nu\) that the *classical* minimal set has Hausdorff dimension \(\delta/\nu\). Choosing, for instance, \(\kappa=2\) and the explicitly specified continued fraction from Section 1 gives class \(\nu=2\) but a dimension at least \(\delta/\sqrt2>\delta/2\) by (4). This conclusion uses the independent probability construction, not a deduction merely from an error in a proof.

There is also a direct issue in the printed §5.3 argument. Its set \(F_s\) (printed p. 335) is the limsup of the trimmed intervals \(\widehat I^{(k)}_{s_m}\). Printed p. 336 says the underlying intervals avoid the initial orbit cuts \(0,\alpha,\ldots,q_{n_k}\alpha\). Therefore every fixed nonnegative orbit cut \(i\alpha\) belongs to the complement of \(F_s\): eventually \(q_{n_k}\ge i\), so that cut is not in any later interval. The complement is dense in the circle. Its upper and lower box dimensions are consequently both one. In particular Equation (17), printed p. 337, cannot bound its upper box dimension by \(s<1\). Passing through a sequence of finite covers of only the individual level complements does not make the full dense limsup complement a set of smaller box dimension. Likewise the ordinary limit of \(\log q_n/\log q_{n+1}\) displayed in the proof of Corollary 3.2 is not automatic from the Diophantine class; on (1) this quotient has subsequences tending to \(1/\kappa\) and to one. We do not infer that any different or broader statements in [KS02] are false without an independent argument.

Pawelec–Urbański use a different recurrence method for the valid lower bound \(\delta/\nu\) and an exact measure conclusion at \(\nu=1\); our result concerns \(\kappa>1\). Edwardes's recent intermediate-dimension upper bounds do not rule out (4), and his Remark 4.14 treats the older claimed Hausdorff equality conditionally (see UPSTREAM.md). The next section proves the exact ordinary dimension and the resulting lower intermediate spectrum in the sparse family. Sections 8–9 give general sharp support bounds and a separate exact formula on long runs. We do not determine the support dimensions for every schedule, the intermediate dimension for general slopes at small parameters, or the critical logarithmic measure. The stable-child probability and the multi-jump pruning arguments explain why the dimension of the rotation-invariant law can differ from that of its entire support.

## 7. A sharp positive-power version for classical Denjoy gaps

The effect of polynomial instead of geometric gap weights can also be computed exactly under the same sparse-jump assumptions. This needs a geometric lower bound that remembers **all** the separating gaps crossed by a set, not just its first one. Keep the centered cut order throughout this section.

Let \(s_\delta\) be the unique positive root of
\[
                \kappa(1-\delta)s_\delta^2+\delta s_\delta=1 .
                                                                         \tag{7}
\]
It lies strictly between \(1/\kappa\) and one, by checking the two endpoints; also \(s_\delta>1/\sqrt{\kappa}\) by substituting \(1/\sqrt{\kappa}\) into the left-hand side. Thus
\[
  \boxed{\ \dim_H\Omega^\delta_\alpha=\delta s_\delta
     =\frac{\delta\,r_\kappa}{\kappa},\qquad
         (1-\delta)r_\kappa^2+\delta r_\kappa=\kappa\ }.                    \tag{8}
\]
We use the same identification of the split range and the geometric Denjoy circle as in Section 5.

**Weighted diameter estimate.** Suppose \(r\leq n\) is a convergent denominator. Every angular level-\(n\) gap \(I\) has length at most \(3/r\); its geometric cylinder has diameter at most
\[
                          C_\delta\,r^{-1}n^{\,1-1/\delta}.               \tag{9}
\]
For any block of \(r\) consecutive integers, its orbit points are a translate of the first \(r\) cuts. They lie within \(1/R\leq 1/r\) of a translated mesh of spacing \(1/r\), with \(R\) the next convergent denominator. An arc of length at most \(3/r\) therefore contains a bounded number of points of the block, uniformly in its position (enlarge the arc by \(1/r\) at both endpoints, then count mesh points). All indices not yet used at depth \(n\) have absolute value at least \(\lfloor n/2\rfloor\). Group them separately by sign into blocks of length \(r\). The total sum of weights of such cuts in \(I\) is bounded by a constant times
\[
          \sum_{b\geq0} (n/2+br)^{-1/\delta}
           \ll_\delta r^{-1}n^{\,1-1/\delta},
\]
using the integral bound and \(r\leq n\). This sums the absolute weights and does not require a hitting-time assertion about the first cut of \(I\). The total length of all open gaps is one, so the geometric distance along the line between the appropriate split endpoints is precisely the sum of the gap weights strictly inside \(I\); any earlier gap whose endpoint bounds \(I\) is excluded. This proves (9).

For the upper bound in (8), fix \(s_\delta<s<1\) and put \(t=\delta s\). Use the same two-depth cover as (5), now charging geometric diameters. By (9), for the \(q\) between-hull cells at depth \(n\) use \(r=q\), and for the at most \(4n\) cells at \(Q\) use \(r=Q\). Up to a fixed factor the geometric \(t\)-cost is at most
\[
                       q^{1-\delta s}n^{-(1-\delta)s}+nQ^{-s}.
\]
Take \(n=\left\lfloor(q^{1-\delta s}Q^s)^{1/(1+(1-\delta)s)}\right\rfloor\). The logarithm of \(n\) in units of \(\log q\) tends to \((1-\delta s+\kappa s)/(1+(1-\delta)s)\), strictly between one and \(\kappa\) since \(0<s<1\), \(\delta<1\), and \(\kappa>1\). Hence \(q<n=o(Q)\). The exponent of the whole cost in units of \(\log q\) tends to
\[
                    \frac{1-\delta s-\kappa(1-\delta)s^2}
                         {1+(1-\delta)s}<0 .
\]
All geometric diameters tend to zero by (9). This proves the upper bound.

For the lower bound, fix \(0<s<s_\delta\), again \(t=\delta s\), and perform the same probability construction as in Section 4 with \(A_j=6D/q\), \(B=\lceil A_jQ^s\rceil\), \(n_*=2(B+1)q\), and \(D\leq 2Q_{j-1}^{\,1-s}\). Do **not** require \(A_j n_*^s\leq1\), which can fail for \(s>1/\sqrt{\kappa}\); it will be replaced by a sum-of-gaps estimate below. All parts constructing the stable children still apply: \(n_*/Q\to0\) because \(D=q^{o(1)}\), \(s<1\), \(\kappa>1\); the children stay in their parents and are unchanged up to \(Q\). The stagewise measure keeps parent masses, assigns each retained child at most \(Q^{-s}\), and achieves density at most \(2Q^{1-s}\) afterwards. There is a weak limit \(\mu\), since the future stages preserve all finitely many prefix masses and the space is compact. For each individual jump the union of its retained stable cylinders has full \(\mu\)-mass, since the union is clopen and retains mass one at all later stages.

Take any geometrically small subset \(E\) of \(K\) with at least two points, and let \(m\) be its first separating index (the minimum over its pairs). For a geometrically small set the line and circle diameters agree as in Section 5. In all cases
\(\operatorname{diam}_{\rm geom} E\geq c_\delta' m^{-1/\delta}\).
If \(Q_j\leq m<q_{j+1}\) for some bridge, \(E\) lies in the level-\(m\) cylinder whose final \(\mu\)-mass is still given by stage \(j\). By the angular mesh bound and stage \(j\)'s density this mass is at most \(12Q_j^{1-s}/m\le 12m^{-s}\), and hence at most a constant times \((\operatorname{diam}_{\rm geom}E)^t\).

In the remaining large-depth case \(q_j\leq m<Q_j\), the set \(E\) lies in one level-\(q_j\) parent. Let \(k\) be the number among this parent's \(B\) stable children that meet \(E\). If \(k=0\) its \(\mu\)-outer mass vanishes. If \(k=1\) its outer mass is at most \(Q^{-s}\); because \(m<Q\), the first separating gap shows that its geometric \(t\)-diameter cost is at least a constant times \(Q^{-s}\).

If \(k\ge2\), between the leftmost and rightmost points selected in the \(k\) children, at least \(k-1\) distinct open divider gaps lie entirely in the linear span of \(E\). They are among the cuts present by depth \(n_*\) and have individual geometric length at least \(c_\delta''(Bq)^{-1/\delta}\), even if some of the \(k\) intersected children are not successive. The reason is that the selected child intervals occur in order, each pair of consecutive selected children has a distinct boundary cut between them, and a set meeting two different children meets the opposite copies of that split separator or lies farther apart. Therefore
\[
   \operatorname{diam}_{\rm geom}E\ge c_\delta''(k-1)(Bq)^{-1/\delta},
   \qquad
   \mu^*(E)\le k A_j/B .
\]
Using \(t<1\) and \(k\le B\), the ratio of these bounds for \(\mu^*(E)\) and geometric \(t\)-cost is at most a fixed multiple of
\[
                        A_j q^s B^{(1-\delta)s}.
\]
Here \(A_j=q^{-1+o(1)}\) with the chosen upper density bound and
\(B=q^{\max(0,\kappa s-1)+o(1)}\), so the exponent is
\[
            -1+s+(1-\delta)s\max(0,\kappa s-1)<0 .
\]
For \(\kappa s\le1\) the inequality is \(s<1\); otherwise it is exactly \(s<s_\delta\). Thus the ratios are uniformly bounded across the jumps. This proves a geometric Frostman bound for any nontrivial fine set \(E\). The limit is nonatomic: at every retained jump, even the whole parent has mass \(\le A_j\to0\). Initial bounded depths and singletons cause no problem. It follows that \(\mathcal H^{\delta s}(\Omega^\delta_\alpha)>0\) for all \(s<s_\delta\), proving the other half of (8).

This yields a concrete correction to the claimed equality in [KS02, Corollary 3.2] **for the class (1)**, not a replacement formula for arbitrary Diophantine slopes. It also answers the small-parameter sharpness question raised in Edwardes, Remark 4.14, for this class. His Theorem 1.1 gives an upper bound \(\delta r_\kappa/\kappa\) on the lower \(\theta\)-intermediate dimension for \(0<\theta<1/r_\kappa\). That dimension is always at least the Hausdorff dimension, so (8) attains his upper bound throughout the interval. For \(\theta\ge1/r_\kappa\) his exact formula already applies, giving \(\delta\theta/(\delta\theta+1-\delta)\). At \(1/r_\kappa\) the formulas agree by (7). The present argument supplies the Hausdorff endpoint and hence the missing plateau only in the logarithmically separated jump family, not for every slope of a fixed class.

## 8. Universal probability dimension and sharp support bounds at fixed type

Now assume only that the Diophantine class is \(\kappa\in(1,\infty)\), with no separation assumption. Thus for every \(\kappa'>\kappa\) all sufficiently large consecutive denominators satisfy \(Q\leq q^{\kappa'}\), and a subsequence of consecutive pairs satisfies \(\log Q/\log q\to\kappa\). Set
\[
       s_{\rm low}(\delta)=\frac1{\delta+(1-\delta)\kappa}
\]
for \(0\leq\delta<1\). Define \(s_{\rm high}(\delta)\) as the positive solution of \(\kappa(1-\delta)s^2+\delta s=1\). At \(\delta=0\), these are \(1/\kappa\) and \(1/\sqrt{\kappa}\). We use \(\delta=0\) below as a notation for the separator metric, **not** a choice of classical gap weights.

For either separator metric (2), the dimension of \(\nu\) is still \(s_{\rm low}(0)\) and the dimension of the space is between \(s_{\rm low}(0)\) and \(s_{\rm high}(0)\). Indeed both arguments for \(\nu\) and the upper covering argument in Section 3 use only the two properties of consecutive pairs just stated.

For the classical positive-power gap model, write \(\nu_{\rm geom}\) for the image of angular length on the geometric Denjoy minimal set. Then
\[
 \dim_H(\nu_{\rm geom})=\delta s_{\rm low}(\delta),\qquad
 \delta s_{\rm low}(\delta)\le \dim_H\Omega^\delta_\alpha
                                  \le \delta s_{\rm high}(\delta).          \tag{10}
\]
The upper support bound is the first part of Section 7, whose weighted diameter lemma and cover require only the subsequence with \(\log Q/\log q\to\kappa\).

Here is a separate proof of the probability assertion. Cut the geometric circle in \(J_0\) as before. For a geometrically small subset \(E\), let \(\ell\) be the length of its angular span in the line order; one can first close \(E\) since this does not change its diameter. The monotone angular projection is continuous (for example, the mesh tends to zero in all clopen prefix partitions), with values in \([0,1]\) after the split at zero. Thus small geometric diameter makes \(\ell\) small. If \(\ell=0\), the set is in one angle's split fibre, which has zero \(\nu_{\rm geom}\)-mass. Otherwise \(\nu_{\rm geom}^*(E)\leq\ell\).

Choose the first convergent denominator \(r\ge10/\ell\), so for sufficiently small \(\ell\) its predecessor is below \(10/\ell\) and \(r\leq(10/\ell)^{\kappa'}\). Among the block of indices \(1,\ldots,r\), at least a fixed positive multiple of \(r\ell\) cuts lie strictly inside the angular span: compare the translated rational mesh of \(r\) points with its perturbation by at most \(1/r\), using an inner span inset by \(1/r\) at both ends. These complete open geometric gaps are all crossed by the linear span of \(E\); each has weight at least \(c'_\delta r^{-1/\delta}\). Therefore
\[
   \operatorname{diam}_{\rm geom}E
     \ \ge c_\delta''\,\ell r^{\,1-1/\delta}
     \ \ge c_{\delta,\kappa'}\,\ell^{\,1+\kappa'(1/\delta-1)} .
\]
So \(\nu_{\rm geom}^*(E)\) is at most a constant times the geometric diameter raised to \(1/(1+\kappa'(1/\delta-1))\). This mass bound applies to arbitrary sufficiently fine cover sets, including at the split endpoints; let \(\kappa'\downarrow\kappa\). It proves the lower bound in the probability assertion.

For the upper bound on \(\dim_H(\nu_{\rm geom})\), fix \(s>s_{\rm low}(\delta)\) with \(s<1\). Along the subsequence of jumps approaching type \(\kappa\) take \(n=\lfloor Qq^{-\epsilon}\rfloor\) with a fixed small \(\epsilon>0\). Then \(q<n=o(Q)\). The between-hull cells at depth \(n\) have \(\nu_{\rm geom}\)-mass \(1-O(n/Q)\to1\) and their geometric \(\delta s\)-cost, by (9), is at most a constant times
\[
               q^{1-\delta s}n^{-(1-\delta)s}
                   =q^{1-s[\delta+(1-\delta)(\kappa-\epsilon)]+o(1)}.
\]
Choose \(\epsilon\) small enough that the exponent is negative. As in Section 3, take a subsequence with summable costs; the limsup of these cell unions has full probability but zero \(\delta s\)-measure. This proves (10). In particular, in the classical geometric model this universal lower bound is strictly larger than \(\delta/\kappa\) when \(\kappa>1\) and \(0<\delta<1\). It follows from using the weights of many cuts in a meshed block rather than one first cut.

## 9. Runs of near-extremal consecutive jumps attain the lower endpoint

Suppose in addition to type \(\kappa\) that for each positive integer \(J\) and each \(\epsilon>0\) there are arbitrarily late runs of \(J\) consecutive pairs \(q_i,Q_i=q_{i+1}\) whose logarithmic ratios \(\log Q_i/\log q_i\) are all within \(\epsilon\) of \(\kappa\). For example, choose \(a_{n+1}=\lfloor q_n^{\kappa-1}\rfloor\) for every sufficiently large \(n\); in that case the ratios tend to \(\kappa\). There is no requirement to take consecutive jumps globally, only arbitrarily accurate finite runs of every fixed length.

Then the support dimensions in the two models are their respective lower endpoints:
\[
     \dim_H(K,d)=s_{\rm low}(0),\qquad
     \dim_H\Omega^\delta_\alpha=\delta s_{\rm low}(\delta)\quad(0<\delta<1).
                                                                            \tag{11}
\]
The new upper bound uses pruning of only the remaining angular cells across a fixed number of successive jumps.

First, localize the two-depth cover to a single parent at depth \(q\). At depth \(q<n=o(Q)\), each mesh hull contains exactly one of the original \(q\) cuts, since the first \(q\) consecutive indices biject with the mesh residues. These hulls are disjoint and preserve the order of the original cuts. A level-\(q\) gap lies from one such cut to its neighbor, so it contains exactly one between-hull gap and intersects at most the two hulls containing its endpoints. The lengths of its within-hull parts are at most \(4n/(qQ)\) in total, and their endpoints are cuts at depth \(n\) (including the old cuts). Thus the within-hull parts give at most \(8n/q\) level-\(Q\) cells, using their minimum length \(1/(2Q)\). All inclusions are clopen cylinder covers of the parent, not just angular almost everywhere covers. This argument works with the centered or forward order, including the cut at zero.

Fix \(s>s_{\rm low}(\delta)\) with \(s<1\), where \(\delta=0\) denotes separator cost of order \(s\), and \(\delta>0\) denotes geometric cost of order \(\delta s\). At a given depth \(q_i\) let the currently active parents have count at most \(q_i^{\lambda_i+o(1)}\). Initially take all of them, so \(\lambda_0=1\). If \(\lambda_i\ge s\), choose
\[
 \beta_i=\frac{\lambda_i-\delta s+\eta}{(1-\delta)s},
 \qquad n_i=\lfloor q_i^{\beta_i}\rfloor,\qquad
 \lambda_{i+1}=\frac{\lambda_i+\beta_i-1}{\kappa},                         \tag{12}
\]
where \(\eta>0\) is a small fixed number. We will make only a fixed finite number of choices, so all \(o(1)\) terms can be along increasingly late runs whose ratios converge simultaneously to \(\kappa\).

For \(\lambda_i\in[s,1]\), choose \(\eta\) small enough that \(1<\beta_i<\kappa\) uniformly. The upper inequality follows from \(1+\eta<s[\delta+(1-\delta)\kappa]\). Also
\[
 \kappa(\lambda_i-\lambda_{i+1})
    =(\kappa-1)\lambda_i-\frac{\lambda_i-s+\eta}{(1-\delta)s}.
\]
As a function of \(\lambda_i\) this is affine. At \(\lambda_i=s\) it is positive for \(\eta<(\kappa-1)(1-\delta)s^2\), and at \(\lambda_i=1\) it is positive by \(1+\eta<s[\delta+(1-\delta)\kappa]\). It is therefore uniformly positive on \([s,1]\). The deterministic recurrence takes \(\lambda_i\) below \(s\) after a finite number \(J\) of steps depending only on \((s,\delta,\kappa,\eta)\). Use a sequence of later and later runs of that length with all ratios tending to \(\kappa\).

At step \(i\), \(q_i<n_i=o(Q_i)\). From each active parent, the single between-hull cell costs at most a constant times \(q_i^{-\delta s}n_i^{-(1-\delta)s}\): for \(\delta=0\) this is its separator diameter cost, for \(\delta>0\) this follows from (9). Summing over the active parents gives cost \(q_i^{-\eta+o(1)}\). Keep only the remaining level-\(Q_i\) children as the active parents at the next jump, \(q_{i+1}=Q_i\). Their count is at most a fixed multiple of \(q_i^{\lambda_i+o(1)}n_i/q_i\), which is \(q_{i+1}^{\lambda_{i+1}+o(1)}\) as required. All constants from these finitely many steps are absorbed by \(q_i^{o(1)}\).

After step \(J-1\), cover the remaining active cells at depth \(q_J\) without further pruning. The cost per cell is \(O(q_J^{-s})\) in either model (use \(r=n=q_J\) for the positive-power estimate). The total residual cost tends to zero since \(\lambda_J<s\). Together with the already selected \(J\) collections of between-hull cells, this covers the entire support. Every diameter cutoff tends to zero, and the total cost tends to zero along the late runs. Let \(s\downarrow s_{\rm low}(\delta)\). This proves (11).

Thus for each fixed \(\kappa>1\) both endpoints of the universal support bounds are sharp. The separated family of Section 1 attains the upper endpoint, and the long-run family attains the lower endpoint. They have the same Diophantine class but distinct dimensions, both in the separator metric and in every classical power model with \(0<\delta<1\): with \(M=\delta+(1-\delta)\kappa>1\), substitution of \(s=1/M\) into the increasing quadratic gives a value below one because \(M^2-(1+\delta)M+\delta=(M-1)(M-\delta)>0\). In contrast the dimension of the natural probability depends on the class alone. These conclusions do not classify the support dimensions for all intermediate schedules or assert that every value between the extremes is realized.
