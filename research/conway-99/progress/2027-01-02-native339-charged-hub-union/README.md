# The union of charged 339s and their physical frame hubs

**Zhang, Yongxian.** Suppose the 7-rank is 38 and ordinary 016 and genuine 026,121,230 are absent. Write F,N for the numbers of unoriented genuine 014 and 018 axes. Without excluding *any* of the seven six-mate boards, one has

| F | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| N at least | 707 | 705 | 702 | **700** | 697 | **696** | **694** | **691** | 688 |

Only the four bold entries are new relative to the [pivot surplus](../2027-01-02-native339-pivot-surplus/README.md); the L+226 minimum over F=0,1 remains 705. We prove necessary filters, not sufficiency or sharpness. The four tested cells already have T=H=0 by the cited 221 prices. All frame fields below are original charge-three cost-39 fields.

Let b>0 be the number of unordered six-mate frames. Mark the three red edges of product 4 on the four receipts of each frame, the two green diagonals (18), and the violet leaves (−3). The global path-edge inverse gives 3b distinct red edges. By [the local path theorem](../2027-01-02-native339-no-three-leaf-prisms/README.md), the two middle receipts are genuine, their common red edge is unique across frames, and each physical green is used at most three times. Each physical violet is used at most twice and at most ⌊(t−2)/2⌋ times if t different fields were charged. Thus m genuine fields actually charged satisfy binom(m,2)≥b. Let u be the number of different nongenuine fields charged, t=m+u≥4, and write

    C = 9b + ceil(2b/3) + 4 ceil(b/min(2, floor((t−2)/2))).

In the [centered Gram budget](../2027-01-02-native339-gram-interval/README.md), C is the payment for precisely those marked pair types on t vertices. Necessarily C+2[3∤t]≤t(t+1). Their total incidences are 4b; a genuine with 1,2,3 missing pairs can contribute at most 2,8,12, and a nongenuine at most 8. Giving the m chosen genuines the most expensive available types can only relax the bound.

Use also the two different physical nongenuine hubs of each frame. The two hubs see each other in blue (dot 11). For each fixed hub its four path receipts divide into two blue and two red; consecutive path vertices alternate. Exactly one of its two red neighbors is a genuine middle. Its two red pairs are unmarked whenever this hub is not charged in *any* frame of the graph. Any nongenuine–nongenuine red pair is also unmarked because every marked red edge contains a genuine middle.

Let s count the distinct used hubs, and v how many of these hubs are among the u charged nongenuines. The union of charged and hub fields has n=t+s−v vertices. All hub fields are among the Q nongenuines and the u charged nongenuines among the q with a missing pair; hence 2≤s≤min(2b,Q) and max(0,s+u−Q)≤v≤min(s,u). Each charged vertex outside the hub set gives one blue to the hub set; each used hub has a blue to another hub. Thus the union contains at least

    J=m+u−v+ceil(s/2) distinct blue edges.

It contains at least the following number of **additional**, unmarked red edges:

    K=max(2(s−v), s−v + max(ceil(u/2),u−v)).

For the first bound pick two red neighbors at every uncharged hub: the other ends are charged, so these edges are distinct. For the second, pick the red genuine middle at every uncharged hub. Each charged nongenuine has a red to a nongenuine hub, giving at least ceil(u/2) distinct nongenuine red pairs, and those from the u−v outside the hub set are themselves distinct. They cannot coincide with the genuine-ending edges of the second bound. Taking a maximum avoids any double deduction between the bounds. Products 11,18,−3 differ from 4. The norm of the centered sum of the n **distinct actual fields** now forces

    C + 3K + 2J + 2[3∤n] ≤ n(n+1).

The Gram estimate applies also to an uncharged or non-high hub: distinct original charge-three cost-39 fields have dot at most 25 by their congruence and impossibility of native 014. If all hubs are charged, the same formula on t vertices with at least ceil(u/2) extra red edges is already included.

**Three-hub cut.** If s=2 then v=0 and every frame uses both hubs. If s=3 and v>0, take a used hub i that is itself a charged receipt of another frame. Its two hosts must be the other two hubs (a frame never charges either of its own hubs); their pair is blue. One of these two has product 4 with i, so that pair with i cannot serve as a host pair. The graph of actually used *host pairs* thus has all three vertices nonisolated and is missing an edge. It is a path: its central hub appears in every frame. In particular v=3 is impossible, since each of the three complementary host pairs would then have to occur. In either common-hub case, bipartition **only the t actual receipts** by products 4 or 11 with that fixed hub. All marked red edges and all used violets cross, with no overlap, giving

    3b + ceil(b/min(2,floor((t−2)/2))) ≤ floor(t²/4).

No cut is inferred for s=3,v=0. No host pair is assumed uniquely assigned to only one frame. The proof does not require the removal of any six- or five-mate isomorphism type.

**Replay:** `python3 -IB verify.py` at the repository placement. Alternatively pass six upstream census.py paths (pivot-surplus, two-pivot-stock, 702-stock-exclusion, 446-cap-deficit, no-three-leaf-prisms, gram-interval); append 3,5,6 or 7 to run one cell. The program replaces only the previous stopping-at-the-first-passing-tuple line with this additional necessary filter and exhausts all older survivors, checking every reported count. The permitted hub union ranges deliberately enlarge the completion possibilities. No optimizer, floating point or saved tuple list is used.
