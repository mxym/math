# At any rank, three literal positive-neighbourhood keys support at most two genuine 125 fields

Zhang, Yongxian

In an SRG(99,14,1,2), consider the real signed-unit cost-25 charge-one fields (seven positives, eighteen negatives, AY=−4Y−2). At a positive station p with no positive neighbour, a good key consists of p and its six negative neighbours, with these six in different matching edges of N(p). **For any three fixed distinct good keys there are at most two genuine fields bearing all three.** No rank, absence of an axis, or prescribed automorphism is assumed. This does not bound the number of fields at just one key, or prove the graph nonexistent.

## Reduction to 1,194 real three-field core candidates

The [three-field intersection theorem](https://github.com/mxym/math/commit/0931c40f950c30d7335886745e3a59c83ec850cc) would give three common positive roots K; 13 common negatives L; four private positives Aᵢ per field; five residual negatives Bᵢ per field. Label the fields Yᵃ,Yᵇ,Yᶜ so b,c are at distance 16. Bᵇ and Bᶜ intersect in one site z; there are no further overlaps of these private classes. All three copies at p have *exactly* the same negative six-set and the same other eight zero neighbours. Consequently each p in K misses all 26 private sites and all other K. On the graph
       
    Yⁱ = 1_K − 1_L + 1_{Aᵢ} − 1_{Bᵢ}.

Set x=Yᵃ−Yᵇ, y=Yᶜ−Yᵃ. These are genuine 018s with x·y=−10, and q=x+y is genuine 016. Use the [complete 26-site catalogue](../2026-12-24-018-angle10-low-crossing-excluded/) with canonical 8-by-8 q support. Its q-positive shore splits into H=Bᵇ−{z} for x and H'=Aᶜ for y; its negative shore splits into T=Aᵇ for x and T'=Bᶜ−{z} for y. The two cancellation classes are C=Aᵃ∪{z}, D=Bᵃ. All these private positive four-sets are independent, so each full positive shore K∪Aᵢ is independent. Thus each field has 42 positive-negative incidences, and its negative shore has exactly (42−2·18)/2=3 edges.

Write e=edges(H,T)=edges(H',T'), necessarily 11 or 12 by the cited unrooted census. Each h in H is negative in Yᵇ, sees only T of the positives, and has negative degree deg_T(h)−2. H is independent, so summing counts e−8 different actual negative edges and e≤11. Hence e=11. All three negative edges of Yᵇ touch H. Similarly the three of Yᶜ touch T'. In particular L is independent. Also z is negative in Yᵇ and misses K. It needs at least two neighbours in T; its q-height is at most two. Therefore z has q-height two and is negative-isolated in both fields. In C, whose five q-heights sum to five, it necessarily accompanies a blind site. [The dual-blind exclusion](../2026-12-24-angle10-dualblind/) says D has no q-blind site. Thus D has five heights one; the e=11 canonical census gives C heights 0,1,1,1,2. The only choice for z is the height-two station.

The verifier reproduces all 7,653 canonical e=11 boards: 6,184 with no mixed side, 275 with both sides mixed and 1,194 with one mixed. It checks BOTH signed orientations of every board. Specifically the mixed cancellation side is C; swapping x,y or the orientation of the short axis can interchange the displayed canonical halves. If mixed lies on the other side, exchange the signs, C/D, and the matching half labels as in panels(). The two field endpoints b,c need not be ordered. If the orientations of q are switched with the simultaneously interchanged fields, this merely exchanges these endpoints and gives the same unordered fields. No surviving arrangement is assumed realized.

The adjacency matrix R of the 26 vertices now fixes the number of neighbours therefrom to L at every core vertex j, independently for each i:
       
    ell[j] = 2 + 4 Yⁱ(j) + |N_R(j)∩Aᵢ| − |N_R(j)∩Bᵢ|.

All 1,194 boards have total 42, z has zero, and on every Bᵢ the five values are 0,0,1,1,1. These are consequences, not guesses.

## All 73 outside sites in the same graph

The 73 others have class K (3), L (13) or common zero O (57). Write w for the subset of 26 core neighbours, r for the number of neighbours in K, and d for the number in L. The previous 26-site generator enumerates all w obeying core codegrees, heights of x,y,q and local matching restrictions. Its population, residual degrees and pair codegrees, and residual q-height-two count are exact; the two 018 height-three counts are upper rows. On every w the three integers t=|w∩Aᵢ|−|w∩Bᵢ| must agree. The allowed choices are:

* K: w=0, r=0, d=6;
* L: r=2−t in 0..3, d=0 (independence); no neighbour j with ell[j]=0;
* O: r=0..3, d=2+t+r in 0..13, and |w|+r+d≤14.

When using the optional, already proved [125 local height bounds](../2026-12-27-125-zero-centre-graph/), retain only r+|w∩Aᵢ|≤1,4,3 respectively at K,L,O, and at L at most two private negative neighbours in each Bᵢ.

The following exact equations bind the two new populations to the existing core, *not* merely to its size. All unqualified sums are over the 73 outside sites; pair counts are unordered.

* Sum r over L is 18, sum r over O is 24, and sum binom(r,2)=6 (three nonadjacent root pairs).
* Sum d over O is 122 (13·14−18−42). Sum binom(d,2)=156−Σ_j binom(ell[j],2) from all pairs of L; and Σrd=60 because the 39 pairs K×L have 18 edges, all their common neighbours outside the core.
* For each core j, Σ_{L}1[j∈w]=ell[j], Σr·1[j∈w]=6, and Σd·1[j∈w]=26−ell[j]−Σ_{s∼_R j}ell[s]. These are respectively direct incidence, common-neighbour counts between j and K, and those between j and L after removing the core contributions.

Each real station is one nonnegative column in this common system. For each numerical suggestion the verifier starts from literal integer populations (no solver dependency), checks nonnegative coefficients on upper rows and nonnegative combined cost at **every** possible column, and finally requires a strictly negative target.

## Seven cores require the integral height-two assignments

Seven core matrices have no direct price used here. Enforce that all statements about q apply to the SAME physical q. The eight pairs of positive support points with only one commoner on the negative shore each require one further common neighbour, and likewise on the other side. These are the eight height-two vertices; biject the two lists in all 8! ways. Check matching on the four neighbours and nonnegativity of the residual one-positive/one-negative demands. This is the prior 1,820-deck construction; no symmetry on the remaining vertices is used. Each deck gives eight exact height-two words, the individual height-one word counts 2−[i∼j] minus common occupied high words, and eleven zero words. Subtract the ten core cancellation stations word by word. Reject directly only negative requirements or positive requirements not supplied by any possible column. For the remaining decks at a given core, each price is checked on every column and eliminates all decks for which the weighted right-hand side is strictly negative. The replay requires an empty remaining list for every core. None of the seven needs a further branching search.

Run locally with **Python 3.10+ and Node.js 18+**:

    python3 -IB verify.py

Only the standard library is used. The archived packet is gzip/base64 with SHA-256 of the uncompressed JSON pinned separately. The canonical JS catalogue and 26-site mask generator are the previously published code with graph-export and single-graph interfaces. The numeric programs that found prices are not invoked.

The gzip/base64 packet is split into 14 consecutive files, prices-part-00 through prices-part-13, to keep individual repository objects small. The verifier concatenates them in numeric order before decoding and matching the unchanged SHA-256. Two independent full cold replays of the identical uncompressed packet passed: 7653 boards, 1194 one-mixed cores (1054 direct, 133 height, 7 deck), 829 deck leaves, weakest strict price gap -1.
