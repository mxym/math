# Half-filled squares: a uniform 440 and 446 without genuine 018

Zhang, Yongxian

For the population counts of a station-rank-38 candidate SRG(99,14,1,2), let N,T count the genuine unoriented 018 and 026 axes, F the Fano axes, p=binom(F,2), and h the Fano pairs at absolute product four. We strengthen the [empty-wedge inequality](../2027-01-01-ordinary-height-empty-wedges-440/):

    2399T + 18600F + 30223N ≥ 1614733 + 292(p−h).

With N=0 replace 1614733 by **1629492**. In particular

    N=0 ⇒ T≥446,          T=0 ⇒ N≥49,
    T+10N≥395,     T+11N≥427,     T+12N≥440.

These are necessary inequalities, not branch exclusions. The gain comes from keeping the external height count as a local integer and using the [cancellation of double half-filled squares](../2027-01-01-ordinary-half-square-transfer/).

## Local inputs

Use the notation and local ranges of the empty-wedge proof. On a vertex, m counts ordinary 016 axes, k active tips, j mate pairs among active tips, s distinct full labels, and P unordered pairs of ordinary occupants per square. (The middle role P in the half-square proof is not this P.) An empty star has all five quantities zero. At a positive star k=4,…,14 the upper bounds on m are 1,0,3,6,8,11,15,19,23,23,23, and m≤20 if k=12,j=6. We use

    max(0,k−7)≤j≤floor(k/2),
    m≤s≤min(binom(k,2)−j−m,84−2m−binom(14−k,2)+7−k+j),
    P≥max_{0≤i≤5} (5mi−binom(i+1,2)s),

with P≥125 also at (23,12). The prior retained lower bound on the left hand side above is

    1049215 + 900172 + 292·1386 + 292(p−h) + Σ C/4,
    C=19012k+292P−13133m.

Let n be the total number of empty stars, ε the indicator of an empty star at the current site, r=14−k, b the number of neighboring empty stars, d=r−b. The b empty tips are all inactive. Then

    0≤b≤min(r,n−ε),     U=84−s−2m≥n−b−ε,
    Σb=14n,     ΣK=2n(n−1),     K=b(b−1)+εb.

Here the last identity counts ordered pairs of distinct empty stations by common neighbor and restores the missing unit for an adjacent pair. At least nine sites have even m.

## Two kinds of missing labels

The B=binom(r,2)−(7−k+j) nonmate pairs of unused tips determine B different missing labels. Each label is the other common neighbor of the two tips, which cannot share a positive ordinary shore with the station: such a pair would have a common neighbor in the core. Also all n−b−ε remote empty stations are missing. Their intersection among the U missing labels has size at least

    H=max(0,B+n−b−U)     if m>0,
    H=0                  if m=0.

Each coincidence counted at a nonempty station gives two length-two paths from it to an empty station through unused edges. At the intermediate vertex there are bd paths of this type, whether the intermediate vertex is itself empty or not. The empty-to-empty paths are **not** charged. Thus

    J=2H−bd,     ΣJ≤0.

## Height and contact budgets

Let O,I be the actual outgoing and incoming transfer counts on unused edges, z the external height-two count and O₀ the amount sent to empty stars. Use the [ordinary transport theorem](../2027-01-01-ordinary-height-flow/) and the empty-wedge argument. In the notation g=4 generally, g=3 without genuine 018, let

    w=min(7−k+j,floor(d/2)),   v=binom(d,2)−w,
    A=max(0,s+2m−binom(k,2)+j),
    L=bk−max(0,b−2(7−k+j)),    A₀=min(A,L).

Here O≥A and O₀≤min(O,L). Only the d nonempty unused tips may send anything to this site. They contain at most w mate pairs. Both g and g−1 below are less than 12, so replacing the actual mate-pair count by w in the pair budgets only weakens the conditions.

At a nonempty station the [half-square theorem](../2027-01-01-ordinary-half-square-transfer/) gives

    A≤O≤m+U−B,         O−I≤m−2z+U−B−R*,
    I≤2z+R*,           z≤m+U−B−A+(g−1)v+12w.

R* counts single half-squares whose two wings at this missing corner are both unused. Each determines a nonmate pair among the d nonempty unused tips, so R*≤min(B,binom(d,2)). Combining with I≤12d and the earlier capacity 2z+s+m≤84 gives the following integer loop and pointwise upper bound:

    0≤z≤min(floor((84−m−s)/2), m+U−B−A+(g−1)v+12w,
            floor((m+U−B−A+12d)/2)),
    I≤Imax=min(4z,dz,12d,z+gv+12w,2z+min(B,binom(d,2))).

## Charging external height separately

Let a and β be nonnegative integers with β≤4a. At all nonempty sites set

    Q = 4a(A−Imax−A₀) + β(4z−2m+A₀).

Set Q=0 on empty sites. Then ΣQ≤0. Indeed sum 4a(O−I)+β(4z−2m), which totals zero by conservation of transfers and Σ2z=Σm. Empty sites have O=m=0 and I≤4z. Hence their contribution is at least −(4a−β)I. Their combined deficit can be charged to the O₀ terms of nonempty senders. The claimed Q is a lower bound on the remaining expression because O₀≤min(O,L), I≤Imax, and 4aO−(4a−β)min(O,L) is increasing in O. This permits different prices for incidence and for height, including β=0.

## Exact comparison

For n=0,…,5 the checker gives six integers (a,e,t,β,l,u) for each case and g, with e,t≥0. Minimize

    400C+Q+4(−e·[m even]+tJ+l b+u K)

separately over nonempty and empty local rows, obtaining y₀,y₁. In the n=0 case y₁ is unused. Then 400 ΣC is at least

    (99−n)y₀+n y₁+4(9e−14nl−2n(n−1)u).

For n≥6 the prior −2866395 bound is unchanged. The resulting integer lower bounds on ΣC are

    n        0          1          2          3          4          5       ≥6
    g=4  −2803079   −2834478   −2873835   −2921151   −2957466   −2932889   −2866395
    g=3  −2676623   −2726717   −2781978   −2842406   −2898428   −2891643   −2866395

The two new constants follow by substitution and rounding up. Use the same Fano restrictions as in the [prior calculation](../2027-01-01-ordinary-height-empty-wedges-440/): 0≤F≤45, 0≤h≤min(p,4F), T≥max(0,2h,F(F−43)+4h,p−14F+h), and 18T≥11F²−347F+30h. For T=0 additionally F≤8 and h=0. The unrestricted slopes require only N=0,…,49 since larger N suffice.

Run `python3 -IB verify.py` for all local integer comparisons and population bounds. Standard library only. No candidate surviving these necessary inequalities is claimed to exist.

