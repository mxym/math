# Counting transfers of size twelve and preserving the ordinary-line residue

Zhang, Yongxian

In a station-rank-38 candidate SRG(99,14,1,2) write N,T for the genuine unoriented 018 and 026 populations. Then

    T + 13N ≥ 502,       and       N=0 implies T≥516.

These necessary conditions do not exclude an entrance. Write F for the Fano population, p=binom(F,2) and h for the number of Fano pairs of absolute product four. The new intermediate inequality is

    2399T + 18600F + 30223N ≥ C₀ + 292(p−h),

where C₀=1665582 in general and C₀=1699435 without 018.

## Paying for the twelfth transfer

Use the [empty-endpoint price](../2027-01-01-ordinary-empty-middle-price-468/), its notation, local domains and earlier geometric inputs. In particular m counts ordinary 016 lines through a station x, k their active tips, j the complete mate pairs among those tips, s distinct full labels and z the external height-two lines. A station is empty when m=0. The b empty neighbors of a nonempty station are inactive; d=14−k−b is its number of nonempty inactive neighbors. O and I are total outgoing and incoming transfers on unused edges, O₀ the part sent to empty stations. Only the d nonempty neighbors can send to x.

Consider a directed edge x→y bearing twelve transfers. Each transfer comes from a distinct through line at x, so m≥12. The [transfer bijection](../2027-01-01-ordinary-height-flow/) uses twelve different occupied labels at x containing the inactive tip y. Their other tips are active and cannot be the mate of y. Thus k≥12. If k=12 the two inactive tips must be mates: otherwise one active tip is the mate of y and there are at most eleven possible labels. Therefore k=13 or (k,j)=(12,6).

Put U=84−s−2m, B=binom(14−k,2)−(7−k+j), R=U−B. The number of size-twelve transfers **to nonempty neighbors**, counting edges rather than lines, is at most

    H=min(d,floor((m+R)/12))   if m≥12 and [k=13 or (k,j)=(12,6)],
    H=0                        otherwise.

Here O≤m+R by cancellation of double halves. Each incoming edge carries at most twelve, so at least max(0,I−11d) incoming edges must carry twelve. Summing only over nonempty stations gives

    Σ (max(0,I−11d)−H) ≤ 0.

Two additional local bounds are useful. First O≤2m since each through line has only two extra positive labels, each with at most one inactive tip. Second, if m=1 then k=4,j=0 and O=2: each of those two extras uses one of the four active tips and one outside them, since a label on two internal negative tips would be full. The tips on the negative shore are independent.

## Integer charges

Let π count single half-filled squares with x in the middle and an empty opposite corner. Use the variables A=s+2m−binom(k,2)+j and Iₘₐₓ from the empty-endpoint price. In that proof replace the upper bound L for O by min(L,2m) and the lower bound max(0,A+π) by max(2[m=1],A+π). For a nonempty station use the charge

    100C + a(O−O₀−I) + c O₀ + β(2z−m) + (β−2c)π
         + t(max(0,I−11d)−H),

where C=19012k+292P−13133m and P counts pairs of ordinary occupants per square, lower-bounded exactly as before. Use zero for an empty station. The sum of charges is at most 100ΣC by the displayed inequality and the three conservation identities of the empty-endpoint proof.

All prices satisfy 0<c≤a, 2c≥a+β and 0≤t≤a. Increasing I to Iₘₐₓ does not increase the charge and only weakens the feasibility constraints. Take O₀=min(O,bk), then the least allowed O. Its charge has slopes c and a, so increasing π to its largest allowed value min(m,R,L−A) cannot increase the total. If there are no empty stations use π=b=0. No local minimizer is presumed realizable.

## Preserving the residue

Every ordinary line has 16 sites, so Σm is divisible by 16. At least nine m's, including zeros, are even as in the earlier price. For each price take the computed minimum V[m] in each multiplicity separately.

Fix the number n of stations with m=1. For the other stations use a dynamic program recording the number of even entries clipped at nine and the sum modulo 16. Initialize at (0,0) when all stations are nonempty and preassign one zero at (1,0) when at least one is empty. Add entries m=2,…,23, also allowing zero in the latter case. Each entry adds V[m]. With 99−n stations assigned, use state (9,−n mod 16) and add nV[1]. For this **fixed** n we may take the largest lower bound across prices, and only then minimize over n.

The price order is (a,β,c,t). With no empty stations take (a₀+q,β₀+3q/4,a₀+q,t₀+q/4) for q=−16000,0,16000,20000. The triples (a₀,β₀,t₀) are (105118,35039,70080) without 018 and (107435,36776,70659) generally. With an empty station use respectively (102978,33434,81982,69545) and (105459,35294,77415,70165). The resulting lower bounds for 100ΣC are

                     no empty       at least one empty
    without 018     −261349822         −261865908
    general         −275407169         −274824471

Add the ceiling of the bound divided by 400 to 2354099 as in the cited inventory formula. This gives both constants C₀.

Finally the [five-axis station bound](../2027-01-01-fano-five-at-a-vertex-33-total-510/) gives 0≤F≤33 and 292(p−h)−18600F≥−463800. For N=0, 1699435−463800=1235635 exceeds 2399·515. For N≥1 add (2399·13−30223)N≥964 to 1665582−463800; the result exceeds 2399·501.

## Reproduction

Run `python3 -IBu verify.py` (standard library). As a cross-check, `g++ -O3 -std=c++17 direct.cpp -o direct && ./direct` recomputes all four table entries by looping over every π and clipping the even count at 16 instead of nine. No numerical optimization or precomputed table is needed.
