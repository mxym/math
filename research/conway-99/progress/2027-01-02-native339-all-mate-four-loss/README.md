# Each complete reciprocal pair costs at least four: the all-mate bound

**Zhang, Yongxian.** At station 7-rank 38 let T and H be the genuine original 123 and original Hoffman counts. Suppose T=H=0. In the original 137 ledger write I for the number of genuine 339 fields with independent positive triple, Q for the genuine 446 count, and S=I+Q. Then
~~~
                  d ≥ 2S + g₂ + g₃,         Δ ≥ 3S.
~~~
Here d is the 236 matching loss and Δ the 137 surplus; the g counts are specified below. These inequalities use actual nonrepeating fields, not a local fractional relaxation.

For the numerical consequence assume also the absence of ordinary 016 and genuine 026,121,230. The graph-wide unoriented genuine 018 inventory N then satisfies:
~~~
F (unoriented Fano count)       0   1   2   3   4   5   6   7   8
previous, T=H=0              721 718 716 714 711 709 706 703 701
new,      T=H=0              736 733 731 729 726 723 720 718 715
~~~
In particular **on L+226 with T=H=0 one must have N≥733**. At 733 the six counts (F,U,Δ,I,Q,K) are forced to be (1,322,156,52,0,238), and no complete reciprocal pair occurs. Here U is the unoriented genuine original 028 count, K the genuine original 236 count. These endpoints are necessary conditions only. With the [Hoffman cost](../2027-01-01-original-native-joint/) this forces a genuine original 123 whenever N≤732 on L+226. It does **not** prove N≥733 when T is unrestricted.

## 1. The cycle and an ordered test

Use the [original 137 double-defect ledger](../2027-01-02-native137-double-defect/) and the six-cycle census used in the [five-mate fork](../2027-01-02-native339-five-matched-fork/). An original field of charge q satisfies Af=−4f−2q·1, with A the adjacency matrix; write D_X=(3I_d−A)1_X where I_d is the identity. We use "genuine" for coordinates in {−1,0,1}. The complete genuine 339s with independent positives (one zero common neighbor per positive pair) are paired without fixed points. For **any** such unordered pair, number its induced rim 0,1,…,5 cyclically. Call the parent positive on 0,2,4 G and the other G′. The other root values are zero and G+G′=D_rim.

At each root there are two exceptional tips meeting just that root, four further single contacts, and six double contacts. The tips of an even root have values (0,−1) in (G,G′); its other four singles have (−1,0). At an odd root interchange the coordinates. Each exterior double contact has (−1,−1), with one such vertex per nonopposite pair of rim roots and two per opposite pair. All misses have (0,0). These are facts about complete pairs, **before** requiring any matched tips. Denote the two tips of j by T_j, the four other single contacts by S_j, and a unique double by w_ij. Call j good if its two tips are adjacent. Write m for the number of good groups.

We test a good group 0 in one of the two directions around the rim. Either parent may be named first. Set
~~~
                V = G − D_{0,1,2},      E = T_0,      Z = D_E − V.
~~~
V is a real neutral eigenvector, original, with these shores:
~~~
 + : roots 3,4,5; T_0,T_2; w_02; S_1; w_01,w_12.
 − : roots 0,1,2; T_3,T_5; w_35; S_4; w_34,w_45.
~~~
This list follows by substitution; each shore has fourteen sites. No statement about all three paths being unique in an arbitrary 028 is needed.

For each tip a in E, its only positive-root neighbor in G is 0 and it sees no G′ positive. It is G′ negative, so has exactly two G′-negative neighbors. One is its mate, leaving just one. With root 3 it must have two common neighbors. The G′ zeros at 3 are roots 2 and 4 and T_3, and neither root meets a. Thus a sees at least one member of T_3. No member can see both ends of E, since the unique cap of E is 0. Therefore this is a perfect matching, and the remaining G′-negative neighbor of each a sees root 3. The same argument works with any good group and its opposite, even when the opposite is broken.

It follows from the displayed lists that E is a closed positive edge in V: the only possible other positive neighbors of its endpoints would be G′ negatives not seeing 3, or other rim roots. Hence Z is genuine. Its entries at E are +1 and its value at the cap 0 is −1. A site outside the triangle sees at most one endpoint of E and, if so, is not V-positive. Also D_E²=36, D_E·V=14, V²=28, so Z is an original 236. Its positive sites are E and precisely the five V-negatives missing E. No edge joins these five to E.

## 2. The five remaining positives

* Roots 1,2 are missed, forming the edge F=12. They have no edges to the other three missed sites by the rim footprints. Both sites of T_3 are hit.
* Among T_5 and w_35 exactly **one** vertex x is missed. Indeed each a in E has with root 5 one common neighbor 0 and needs exactly one more. It is a tip of 5 or the unique remaining G′-negative neighbor of a, in the latter case necessarily w_35. The two additional contacts are distinct by uniqueness of the cap of E.
* Among S_4 and w_34,w_45 exactly **two** vertices are missed. Each a in E has two common neighbors with root 4. It cannot see any of its other neighbors: roots 3,5 are forbidden, and T_4 and the remaining double contacts at 4 are G′ negative without contact at 3. Again the four hits are distinct. The cap w_45 is missed as it too is G′ negative without contact at 3. Denote the second miss by y, in S_4 or at w_34.

The cap w_45 cannot meet y or x. In N(4) its sole mate is 5, and in N(5) its sole mate is 4. Thus the **only** possible third edge on the positive shore of Z is xy. If x=w_35 this is impossible: 3 and 5 are already the two common neighbors of x and 4, and y sees 4. If group 5 is good, an x in T_5 has, apart from its mate, just one G-negative neighbor, which must see root 2 by the opposite matching argument. But every possible y is G negative and misses 2. This proves that **every ordered neighboring pair of good groups pays one genuine 236 loss**: mark E in the first group and put the second group at 5.

There is a further test if the good groups alternate. For example, let 0,2,4 be good, 5 broken. Test from 0 toward the broken 5 as above and from 4 in the reflected labeling interchanging 0 with 4 and fixing 2 and 5. Suppose neither pays. In the first test x lies in T_5 and sees y in S_4 or at w_34. Then x meets neither tip of 4: the common neighbors of x and 4 are already 5 and y. Thus x must be the unique missed tip of 5 in the second test. That test forces x to see y′ in S_0 or at w_01. These are distinct G-negative neighbors of x, both missing 2. Yet x sees no G-positive root, so has only two G-negative neighbors, and the good opposite group 2 forces one of these to see 2: its two tips match T_5 perfectly and the only other G zeros at 2 are roots 1,3. This is impossible. There is at least one payment at each of the three intervening broken groups.

## 3. Recovery from a payment

In every paid Z the two positive edges are exactly E and F. They cannot exchange roles even across different frames. Given Z and E, V=D_E−Z. Its value at the cap w_12 of the **other** edge is +1. In contrast, attempting to mark F gives D_F−Z of value zero at 0, the cap of E, because Z(0)=−1 and 0 sees precisely one endpoint of F. Thus E is uniquely identified. Its cap and the two sites of F recover the set {0,1,2}; the order is fixed by adjacency to 0. Then G=V+D_{0,1,2}, and the complete-pair involution recovers its sole companion. The triangle and directed path determine the marked group and direction, so we count an ordered test only once. All paid fields are distinct. This argument works independently of the [stronger ten-payment enumeration for five good groups](../2027-01-02-native339-all-five-ten-debit/).

The shifts of the two complete parents at their positive vertices already cost 6−m on the **one-negative-double** 236 bank. Each unmatched pair loses a matching edge, and the double identifies the parent and the pivot. If e is the number of good-good adjacencies on the cycle, the new **genuine** bank pays 2e, plus at least three in the alternating three case. The minimum combined costs in order m=0,…,6 are bounded below by
~~~
                         6, 5, 4, 5, 6, 9, 12.
~~~
In particular four is valid uniformly. This uses no enumeration of the 18-site tip graphs and no six-mate exclusion.

## 4. Joint consequences

Among the I independent-positive genuine 339s let g_j have exactly j missing pairs for j=1,2,3, and g=g₁+g₂+g₃. Of Q singly negative-double 339 precursors let q have their pair missing. Use the [446 cap deficit](../2027-01-02-native446-cap-deficit/). The incomplete genuines and the Q precursors already spend 2g+g₂+g₃+2Q on their own singly negative-double 236 shifts. Those are disjoint from the complete shifts. Write M=g₁+2g₂+3g₃+q. Adding the new four units per unordered complete pair gives
~~~
 d ≥ 2g + g₂ + g₃ + 2Q + 4(I−g)/2 = 2S + g₂ + g₃.
 Δ = G₁₃₇ + 2d − M ≥ 3S + G₁₃₇ + (I−g) + (Q−q) + g₂.
~~~
Here G₁₃₇ is the genuine original 137 stock. Equality Δ=3S therefore forces G₁₃₇=0, no complete pair, q=Q and g₂=0.

## 5. Seven-price endpoint check

Now impose the four stated absences. Write y=2−2F. Only three published inequalities are needed for the first reduction, in addition to Δ≥3S:
~~~
 2156U ≥ 696056 + 1356(691−N) + 698y + 343Δ,
 70462S ≥ 3383938 + 49035y + 31458(U−323) − 24662(N−702) + 9408(Δ−42),
 12061071232U + 942271190Δ + 214447926S + 942271190Q
        ≤ 2169691280668 + 2530671196N + 18756187759F.
~~~
These are respectively [u0](../2027-01-02-native339-gram-interval/census.py), the [first 702 price](../2027-01-02-native339-702-stock-exclusion/planes.py), and [p3](../2027-01-02-native339-multimark-windows/p3.json) with I=S−Q. At a fixed N, bound S above with the last row using Δ≥3S, Q≥0 and the lower bound for U at Δ=0. For each S, use the U minimum at Δ=3S and the last row to bound Δ above. Loop over the resulting integers Δ and U, retaining the second row, then all 0≤Q≤S permitted by the last row. At N one below the nine new floors this leaves respectively 0,0,0,24,2,0,0,2,1 tuples.

For the final 29 tuples require one common **integer** K. Intersect the bounds from [p0](../2027-01-02-native339-multimark-windows/p0.json) and [the Δ=63 discovery price](../2027-01-02-native339-multimark-windows/pN709-F1-U324-Delta63-d37-Q3-I47-K228-M11.json) with the two N prices at indices 4 and 5 of the [two-pivot list](../2027-01-02-native339-two-pivot-stock/affine.py). The pinned seven prices apply across the domain, not just at their discovery parameters. None survives. For example at F=3,N=728 and (U,Δ,I,Q)=(323,153,51,0) the last two require K≥250 and K≤249. Every test relaxes as N increases with all other variables held fixed, so these endpoint checks exclude all smaller N as well. In the extra check F=1,N=733, just one tuple survives with K=238; Δ=156=3S there.

**Replay.** Run `python3 -IB verify.py` (standard library). Add `--audit ..` in the published sibling layout to check the six source fingerprints and rederive the three multimark planes from the signed fixing multipliers. The upstream 221-coordinate proofs of the prices are used as lemmas. In particular this short projection is not a fresh solver run. Surviving count tuples need not be realizable graphs.
