# No far light pair of ordinary 016 axes

Zhang, Yongxian

**Theorem.** In a hypothetical rank-38 SRG(99,14,1,2), every two ordinary 016 axes of absolute product two that share an alternating square have *adjacent* opposed stations in their acute orientation. In the ordinary square inventory, this is **Bn = 0**. No absence or presence of any additional marked field is assumed. This does not exclude near light pairs, nor all pairs of absolute product two.

## Start from the far ticket only

A far light pair would give actual ordinary fields x,y and their Fano companion w with x+y = d_p−d_q−w in the [far orientation](../2027-01-01-one-far-ticket-per-fano-667/). Use only the single-ticket generator of the [signed input](../2027-01-01-strong-fano-far-single-signatures/) and the **ticket-only** front of the [physical 34-site test](../2027-01-01-far-fano-owner-strong-isolated/). No second Fano or strong contact is required here. The front regenerates 128 actual labelled 84-site charts from the two-nucleus lists. Verified permutations of both marked fields and the entire mandatory/possible graph carry them onto 16 representatives, eight copies each. The 84 named sites are the 14 Fano roots and the 70 bright sites; the 15 blind sites are independent. The fully decided core K comprises the 14 roots and 20 bright sites in the two ordinary supports. For twelve representatives, some pair in K owes an outside common neighbour yet no allowable external mask contains that pair. The other four representatives are numbered 0,3,12,15, without a claim of feasibility.

For each of these four, external sites are the 50 individually identified bright ports and one port of multiplicity 15 for the anonymous blinds. A port mask gives its complete neighbour set on K. The previous front checks degrees, all already determined edges on the 84-set, residual named codegrees, and both true ordinary fields. Now restrict masks by arc consistency: a proposed mask m at u must allow at every different actual site v a mask n and an adjacency value. Their known common neighbours in K and forced common exterior *bright* neighbours together cannot exceed 2−[uv]. If uv is an edge, each i in n spends a unit of the common-neighbour demand of u,i, and vice versa. For every i in K that remaining demand is 2−[i in m]−|N_K(i) ∩ m|; the external degree demand is 14−|m|. Sum the minimum and maximum possible contributions from all the other ports; if either interval misses the demand, discard m. Count other blind sites with multiplicity 15, or 14 for u blind. Treating the choices of different ports as independent relaxes the conditions. Remove only masks inconsistent in this necessary test; repeat to stability.

## Two independent height-two matchings on the same sites

For an ordinary axis with 16 support sites, the [rank-free exterior count](../2026-12-31-ordinary-exterior-load-budget/) gives eight exterior sites of height two X, 64 of height one, and eleven of height zero B; the height is the number of neighbours on either support shore. Every support site sees two X. At an exterior site of height 0,1,2 respectively, the difference between its X-degree and its B-degree is 2,−1,−4; its X-degree is at most 5,3,0, and its B-degree at most 3,4,4. These bounds hold for **each** of our two actual fields on the same underlying graph. They are not applied to a signed sum or difference.

On each eight-site shore of either ordinary core, eight of the 28 pairs have just one common neighbour in the opposite shore, the other twenty already two. Every height-two site sees a positive and a negative pair, and each must be a deficient pair since it supplies their missing common neighbour. Thus the eight actual sites give a bijection between the two lists of eight deficient pairs. Try every still-free bijection after respecting already named height-two sites. Its eight four-site footprints must be possible masks on the supports (including named sites); no two footprints can share three sites, and their joint counts on a cross-shore pair cannot exceed the exact codegree. This leaves eighteen matchings for each ordinary on each host. We check every one of the 18 × 18 pairs, never identifying the height-two sites of x with those of y without an actual common port.

## Population constraints and integral rejection

For each external port p and complete K-mask m use a nonnegative integer population. Its sum is one at a named bright port and fifteen at the blind port. For every i in K and every named pair i,j impose degree 14 and exact codegree 2−[ij], after subtracting the already named neighbours. For each of x,y impose the height totals, bounds and differences above after subtracting all named contributions. For an external site its height and incidences to already named high and blind sites are known exactly from its mask; omit a mask if these alone exceed the applicable bound. A chosen matching retains precisely the permitted four-site footprints for high masks; ordinary masks of height zero or one are not restricted by the matching.

Each column has a cap at most the right-hand member of every underlying count in which it occurs with coefficient one (named degree, named-pair codegree, and port population). An anonymous blind mask with three or more neighbours occurs at most once: otherwise two outside sites would have three common neighbours. Every nonempty blind mask occurs at most three times, since all its incidences are to bright sites and each bright site sees three Fano-blinds.

Some certificates use 36 named sites. The two additional named bright sites 46,47 are actual twins **of the partial input**: the transposition preserves both signed ordinary fields and every mandatory/possible edge on the 84-set. Each has exactly two permitted masks on K; the masks each contain more than two sites, and their intersection has size two. They cannot choose the same one, and cannot be adjacent. Relabel the full graph so 46 takes the numerically first mask and 47 the second; this does not assume that the completed graph has a nontrivial automorphism. Enumerate both choices of each external site's edge to each new named site unless ruled out by mandatory/forbidden entries or a saturated physical codegree. All 18 matching footprints on each ordinary are checked by their actual site names, including when these extra vertices force an individual high footprint.

For a certificate combine equalities and upper bounds by integer multipliers y (nonnegative on upper bounds). If A,b denote the assembled rows and c_j the column caps, then any feasible population must satisfy

    sum_j c_j min(0, (yA)_j) − yb ≤ 0.

The verifier reconstructs every column and its coefficient, including columns with zero price. It requires this integer gap to be *strictly positive* for every stored certificate. A certificate may leave the matchings of one field completely unrestricted. Coverage is checked as a union of pairs of eight actual footprints, separately on each of the four hosts; it is not a count of LP outcomes or a test of sampled matchings.

The sealed 106 certificates give the following results. Each of the four rows is checked directly; in particular no sign-reversal transfer is required for host 15.

| Host | 34-site certificates | 36-site certificates | Pairs covered | Minimum positive gap |
|---:|---:|---:|---:|---:|
| 0 | 16 | 2 | 324/324 | 1 |
| 3 | 32 | 3 | 324/324 | 1 |
| 12 | 16 | 2 | 324/324 | 2 |
| 15 | 35 | 0 | 324/324 | 1 |

Together with the twelve missing-codegree witnesses this excludes all sixteen ticket classes, independently of whether any other Fano exists.

## Reproduction

Standard Python 3.10+ and g++ with C++17 and unsigned 128-bit support. The proof checker does not run an LP/SAT solver and uses no third-party Python libraries. The sibling package paths in the default command are the two published generators identified above.

    sha256sum -c SEALED.sha256
    python3 -IBu verify.py

Supply --single PATH and --isolated PATH for nonstandard sibling names. Use --workdir EMPTY to retain all rebuilt host descriptions and masks. The compressed ASCII banks store integer multipliers only. All raw host graphs, narrowed masks, admissible height-two matchings, population columns, integer gaps and final per-host coverage are recomputed.

## Consequences for the unrestricted rank-38 inventory

Let T,N count genuine unoriented 026,018 lines respectively. Then

    T + 13N ≥ 670.
    If F ≤ 25 then T + 13N ≥ 673.
    If F ≤ 24 then T + 13N ≥ 676.

Here F is the number of Fano axes and h the number of strong Fano pairs. This does **not** assume that the F=26 layer is impossible. In particular, without any genuine 018 we have T≥670; if genuine 018 is present then T+13N≥671.

To see this, substitute Bn=0 into the [recovered ordinary matching price](../2027-01-01-ordinary-far-matching-662/), with its notation, keeping the unshifted bound K≥1976524:
~~~
2399(T+13N) ≥ b(F,h) + 964N + 292(M₃+A₄) + 9506Q + 584R + 146(E−2Bₑ),
b(F,h) = 1976524 + 292(C(F,2)+3F−h) − 18600F.
~~~
This uses the same terms as the earlier far-pair bounds, not new charges to add to them. All displayed contributions after b are nonnegative. Use [F≤26 and h≤13 at F=26](../2027-01-01-fano-four-at-a-point-26-total/), [h≤28 at F=25](../2027-01-01-f25-strong-pairs-28/) and [2h≤3F](../2027-01-01-fano-strong-degree-three/) otherwise. The three minima of b are 1606804, 1612848 and 1621228, with respective rounding slacks 526, 1679 and 496.

Equality at 670 requires F=26 and h≥12. The [deficit alternatives](../2027-01-01-f26-deficit-matching-three/) then force h=13. In particular N=Q=R=0 and 2(M₃+A₄)+E−2Bₑ≤3. In the F≤25 row equality requires F=25, h≥23 and N≤1; if N=1 it requires h≥26. In the F≤24 row equality requires F=24, h≥35 and N=0. These are necessary conditions only. With T=0 the [separate first-entrance estimate](../2027-01-01-one-far-ticket-per-fano-667/) still requires N≥61, but at 61 its residual budget now permits M₃+A₄≤2.

Run `python3 -IB prices.py` for the exact integer bounds; this arithmetic check alone does not prove the physical exclusion.
