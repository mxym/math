# Odd Fano–016 products inject into independent-positive 228 and 230 fields

Zhang, Yongxian

In any hypothetical Conway graph with no genuine 026, let `C_j` count **unoriented pairs of lines**, one Fano and one ordinary 016, at absolute real scalar product `j`. Let `U_0,V_0` count genuine charge-two fields of norm 28 and 30 respectively whose entire positive shore is independent. Then

```
C3 ≤ U0,                  C1 ≤ V0.
```

Every field in the image has a bipartite negative shore, split as 17+8 (for 228) or 18+8 (for 230); the larger part lies in one actual 22-coclique endpoint of the Fano. Thus the bills apply regardless of rank, nativity, presence of 230 or 228, and without a hypothesis that the 230s have 016 roots. If 228 is absent, **an ordinary 016 and a Fano cannot have absolute product three**. These are distinct receipts; they are not asserted disjoint from some other 230-root or other 228 price, and they do not close either fourth-branch support.

**Endpoint calculation and orientation.** Let `F` be an oriented Fano, `S` its fourteen-point support, `W` its fifteen blind points. Its two actual 22-cocliques have indicators `h_+,h_-`, where `h_+-h_-=F` and `h_++h_-=1_S+2·1_W`. Each supported point has four neighbors in `S`; each nonblind outside point has two, and the blind points have none. Thus `A1_S=2·1_S-2·1_W+2·1`. For an ordinary 016, `Af=-4f, f·1=0`. Writing `s=f·1_S` gives `f·1_W=3s`. Since `f` has just eight positive and eight negative sites, `|3s|≤8`. Moreover `s` and (f·F) have the same parity. For either odd product here, there is therefore a **unique orientation of `f`** for which `s=1`. There is a unique one of the two endpoints `h` with `h·f=(7+j)/2`, independent of the orientation initially assigned to `F`.

Put `w=f-h`. This is an integral charge-two field (the indicator of any Hoffman 22-coclique has charge minus two). Its square is (16+22-2h·f=31-j). It has no positive double by construction. If `w(x)=-2`, adding `d_x=3e_x-Ae_x` gives charge three and square (31-j+23+2(7(-2)+4)=34-j), at most 33. Any integral charge-three field has coordinate sum −33, so its square is at least 33; in case of equality every entry is zero or −1. The entry at `x` of `w+d_x` is +1. This excludes even the equality endpoint. Hence `w` is genuinely signed-unit. The (h·f) sites of `f^+` in `h` cancel; all other points of `h` are negative in `w`. The remaining eight negative points are exactly `f^-` outside `h`. The positive sites are the other points of `f^+`, all independent. This proves the asserted sizes and bipartition.

**One actual receipt cannot serve twice.** For the same `w`, two endpoints would have to overlap in at least (2×17-25=9) negative sites, or (2×18-26=10), respectively. Distinct Fano lines cannot do this. By the [no-026 Fano intersection table](../2026-12-21-fano-endpoint-injections/no026-fano-small.md), the light case has two common blind sites, one supported site of either sign on a blind side, and at most one supported site of a specified common sign-pair. Hence any two endpoints intersect in at most (2+1+1+1=5). In the heavy case there are no common blind or blind–support sites and at most two common sites in an assigned sign-pair. The [orthogonal case](../2026-12-24-no-orthogonal-fano/README.md) is already impossible (the older endpoint exception would in any event meet only once). Equivalently, the splitting into equal sizes on each shore follows from `F_i·1_{S_j}=F_i·1_{W_j}=0` at an even Fano contact, and the light/heavy support intersections are sign-coherent.

For two different endpoints of *the same* Fano the two recovered 016s would satisfy (f'=w+h'=f± F). Equal square 16 on both sides would force (|f·F|=7), not 1 or 3. If `h` itself repeats, `f=w+h` is uniquely determined, and endpoints of different Fanos cannot coincide by the preceding intersection bound. This proves both injections.

For comparison with the 221-coordinate notation, 228 has three positives forming a matching, so `U_0=U-E_{228}`. The four positives of 230 form a matching as well; with `V_2` the two-positive-edge count and `J` the total number of positive edges, `V_0=V-J+V_2`; in particular `V_0≤V-J/2`. No assertion that the image uses all independent-positive fields is made.

Run `python -IB verify.py` to replay the integral endpoint and overlap arithmetic; no numerical optimizer or external package is needed.
