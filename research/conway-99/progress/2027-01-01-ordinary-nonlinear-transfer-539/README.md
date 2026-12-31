# Pricing ordinary transfers by the number of lines on each edge

Zhang, Yongxian

For a hypothetical station-rank-38 SRG(99,14,1,2) let N and T count true unoriented 018 and 026 axes respectively. We obtain

    T=0  implies  N≥53,
    N=0  implies  T≥539,
    T+13N≥526  in every case.

In particular the first-entrance cases N=51 and N=52 are excluded; the first entrance itself is not. The proof does not use a numerical certificate of infeasibility. Two changes matter: account for all complete pairs incident to the same tip together, and price the load of each directed unused edge by an arbitrary increasing (not necessarily linear) function. We use nondecreasing in the weak sense, so zero increments are allowed.

## Inputs

Let F count genuine Fano axes, h the number of their unordered pairs at absolute product four and p=binom(F,2). For each vertex orient the m ordinary 016 lines through it positively there. Let k be the number of neighboring vertices (tips) used by those lines and j the number of mate pairs among the active tips. Of the nonmate pairs of tips, s distinct pairs are full in some line. A pair is full when the line occupies its entire physical square. If a pair is full in x lines, it adds binom(x,2) to P at this vertex.

The [ordinary inventory](../2027-01-01-ordinary-half-cancellation-446/) gives

    2399T + 18600F + 30223N ≥ 2354099 + 292(p−h) + Σ C / 4,
    C = 19012k + 292P − 13133m.

An empty vertex has m=k=s=P=C=0. Use the local domains of that proof and the [empty-middle](../2027-01-01-ordinary-empty-middle-price-468/) and [twelfth-transfer](../2027-01-01-ordinary-twelfth-transfer-516/) refinements. For k=4,…,14 the upper bounds on m are 1,0,3,6,8,11,15,19,23,23,23, except m≤20 for k=12,j=6. Here max(0,k−7)≤j≤floor(k/2), and m=1 requires k=4,j=0. Put

    B=binom(14−k,2)−(7−k+j),     R=84−2m−s−B,     A=s+2m−binom(k,2)+j.

On a nonempty vertex max(5,m)≤s≤min(5m,binom(k,2)−j−m,84−2m−B). Keep the lower bounds P≥5mi−binom(i+1,2)s for i=0,…,5, and P≥125 at k=12,m=23. We first strengthen these bounds locally.

## The full-neighbor test

By the [rooted ordinary-core rules](../2027-01-01-ordinary-twelve-tips-inactive-mates/), each through line uses four nonmated tips. Five of their pairs are full and the remaining pair is private: no other line through the vertex uses it. No triple of tips belongs to two through lines.

For each active tip t, let a be its number of lines, b the number in which it is an endpoint of the private pair and c its number of different full partners. Mark t paired if its mate is active, writing e=1 in this case and zero otherwise. Then

    1≤a≤m,   0≤b≤a,   c≥2,   b+c≤k−1−e,   x=3a−b≥c.

Indeed the partners split into b private and c full partners, the latter having total multiplicity x. In any w of the other tips available with t there are at most

    L(w) = binom(w,2) − max(0,w−(k−j−1))

nonmate pairs: after removing t and excluding its mate there are just k−j−1 mate classes left. Every line at t supplies three pairs of *other* tips, with no repetition by triple uniqueness. If the private pair misses t, all three pairs are among its c full partners; if it contains t, at least one is among them. Therefore

    3a≤L(b+c),             3a−2b≤L(c).

A full pair tt′ can occur at most floor((k−2−e−e′)/2) times. Each occurrence needs two further tips, excluding active mates of either endpoint, and these two-tip sets are pairwise disjoint. With u=min(c,k−2j−(1−e)), at most u of the full partners can be unpaired. Consequently

    x≤u floor((k−2−e)/2) + (c−u) floor((k−3−e)/2).

For c full partners the contribution to the sum of binomial multiplicities at t is at least c binom(q,2)+qr where x=cq+r, 0≤r<c. Each full pair contributes at both endpoints. For k≥10, `tip.cpp` combines exactly 2j paired and k−2j unpaired tip rows with totals

    Σa=4m,    Σb=2m,    Σc=2s.

For each triple of running totals keep the smallest sum of the displayed contributions. Divide by two and round up at the end to obtain a lower bound on P. Missing states are impossible; passing the test is not a construction. For example (k,j,m)=(12,5,23) requires s≥34; s=34,35,36 require P≥143,135,129 respectively. At k<10 no new test is applied.

## Nonlinear load conservation

An unused physical edge belongs to no ordinary core. On an oriented unused edge xy, let a_xy count ordinary lines through x with height two at y. By the [transfer bijection](../2027-01-01-ordinary-height-flow/) this counts occupied remote labels at x containing the inactive tip y, with an active second tip. In particular each outgoing edge at x has load at most min(m,k,12). If z is the number of external height-two lines at x, each incoming edge has load at most min(z,12).

At a nonempty x let b count empty neighbors, d=14−k−b the nonempty unused neighbors. These variables b,d are local to this section. Write O for the total outgoing load, O₀ for the part sent to empty vertices, and I for the incoming load. Empty vertices send none. Let π count single half-filled squares with x as middle and an empty opposite vertex. The empty-middle identities give

    Σ_nonempty (O₀−2π) = 0,      Σ_nonempty (2z−m+π) = 0.

In fact an empty vertex receives four transfers per height-two external line and is missing from exactly two such single halves per line. Globally Σ(2z−m)=0. The key additional cancellation holds for *any* one common function f: on edges with both ends nonempty, each directed load enters once at its tail and once at its head. Thus for constants γ,β and scale K=10000 the following charges at nonempty vertices sum to KΣC, taking zero at empty vertices:

    KC + Σ_y [f(a_xy)−f(a_yx)] + γ(O₀−2π) + β(2z−m+π).

Here y runs only over nonempty unused neighbors. We do not replace a load by an indicator of whether the edge is used. The four exact tables f(0),…,f(12),γ,β are the four calls to check in `tariff.cpp`. Each table is common to all vertices in its case. All have f(0)=0, f nondecreasing and γ≥0.

## Relaxing one vertex and combining all 99

Use g=4 in general, g=3 without 018. Put w=min(7−k+j,floor(d/2)), v=binom(d,2)−w. The preceding geometric results imply

    0≤2z≤84−m−s,          0≤π≤min(m,R),
    I≤I* = min(d min(z,12), 4z, z+gv+12w, 2z+min(B,binom(d,2))),
    O≥O* = max(2[m=1], A+π),
    O≤min(2m,m+R,I+m−2z+R,m+R−z+(g−1)v+12w).

In the case of no empty vertices set b=π=0. In the other case allow b=0,…,14−k. The last two upper bounds on O use [half-filled-square cancellation](../2027-01-01-ordinary-half-square-transfer/); the overlap allowance g uses [the opposite-triple bound](../2027-01-01-ordinary-opposite-triples-all-palettes/).

For fixed b,z,π replace I by I* and O by O*. Reject impossible total ranges. The charge can only decrease in this relaxation: any list of incoming loads can be increased to total I* within its individual caps, and outgoing loads can be lowered to O* without increasing either the tariff or the payment to empty vertices. No assumption that the enlarged lists can be realized in the graph is required. At fixed incoming total use the maximum tariff sum over d loads of cap min(z,12). At fixed outgoing total let a run over the totals sent to nonempty neighbors, with 0≤a≤d min(m,k,12) and 0≤O*−a≤b min(m,k,12). Use the minimum tariff sum on d such loads plus γ(O*−a). The two extrema are dynamic programs adding one edge at a time. Minimize over all retained local parameters for each m.

There are at least nine even m's including zeros, and Σm is divisible by sixteen. As in the twelfth-transfer proof, track the number of even entries clipped at nine, together with the sum modulo sixteen. With at least one empty vertex fix a first zero and allow further zeros; otherwise forbid zeros. The verified lower bounds on KΣC are

    g     no empty          at least one empty
    4     −25392629109       −25338847477
    3     −24127132599       −24070514464

Use the weaker bound in each row, divide by 40000 and round up in the integer inventory. The resulting right side is C₀+292(p−h), where C₀=1719284 generally and C₀=1750921 without 018.

## Counts

When T=0, all pairs of Fano axes have absolute product two and [F≤8](../2026-12-31-fano-two-clique-cap-eight/). Thus 30223N≥1719284−140624=1578660>52·30223. Without restricting T we have [292(p−h)−18600F≥−459712](../2027-01-01-fano-31-and-026-price-517/). Consequently

    N=0: 2399T≥1291209>538·2399,
    N≥1: 2399(T+13N)≥1719284−459712+964=1260536>525·2399.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. The verifier rebuilds the full-neighbor table and the four local price tables, and checks the integer population bounds. It needs no optimizer, network or saved search outputs. The linked earlier geometric and inventory inequalities are inputs.

