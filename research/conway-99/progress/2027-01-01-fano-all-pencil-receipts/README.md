# All rooted Fano subfamilies give different unmarked charge-one fields

Zhang, Yongxian

In a putative SRG(99,14,1,2) at station rank 38, let ℱ(p) be the set of **all** genuine unoriented Fano axes at p. Select an arbitrary subset I of ℱ(p), including the empty subset, and orient its members to equal +1 at p. Then the map
~~~
               (p,I) ↦ Y = (3I₉₉−A)e_p − ∑_{f∈I} f
~~~
is injective into the raw charge-one lattice fields of the graph. Neither p, nor |I|, nor an orientation is marked on the output. No additional family is assumed present or absent. In particular the local incidence cubes at distinct physical vertices have disjoint sets of lattice vertices. This extends the unmarked two-, three-, and four-parent weak receipts to **mixed contacts, all cardinalities, and collisions between cardinalities**. A raw field with a double is not a unit field.

**What gets counted.** Write k=|I|; let b,t count its unordered pairs of absolute product two and four. Its squared norm is
~~~
              ||Y||² = 23 + k(k−1) + 2b + 6t.
~~~
Outside p its coordinate population is exactly
~~~
      +1: 3k+b+2t,      −1: 14+2k+b,      −2: t,      otherwise: 0.
~~~
Include the one additional coordinate Y(p)=3−k. Hence every selected profile can be charged to that precise raw shelf; shelves with indistinguishable profiles can be added together, not just bounded separately. For instance the one-strong triples cost 35,37,39, and the two-strong triples 41,43, according to b; their one or two negative doubles distinguish them from unit fields. In the whole graph there are at least ∑ₚ2^|ℱ(p)| different such fields. If there are 30 Fano axes, this is at least 2,094, including the 99 unmodified station fields. This is a lower bound, not a nonexistence conclusion.

**Physical facts used.** Write d_p=(3I₉₉−A)e_p. A Fano has seven positive and seven negative sites, independent on each shore, with four opposite-shore neighbours at each. Positions outside its support see zero or one of each sign. At a common p the orientations agree on every overlap: product one means just p; product two means p and one negative on an [actual edge](../2026-12-26-all-rank-fano-light-edge/); product four means the full aligned square by [no cheap four](../2026-12-31-fano-four-no-cheap-edge/). We also use that the rank-38 four-contact graph is [triangle-free](../2026-12-31-fano-four-contact-triangle-free/), each physical edge belongs to [at most two Fanos](../2027-01-01-fano-coedge-at-most-two/), every **selected** four Fanos at a vertex have [at least one singly used incident edge](../2027-01-01-fano-four-single-edge-34/), and a vertex carries [at most five Fanos](../2027-01-01-fano-five-at-a-vertex-33-total-510/). Each of these statements concerns physical axes, not merely finite Gram matrices.

There are 4k negative-tip incidences at p. Exactly b+2t tips are double, so 14−4k+b+2t tips are unused. The remaining 3k negative sites of the parents are all private, since every common negative is a tip. The 6k private-to-p positive incidences of the parents give exactly t doubly used sites, the positive corners opposite p in their strong squares: a positive shared by three would give a four-contact triangle. All remaining positives outside p are used once. Consequently every negative double of Y off p is such an opposite corner, and the claimed population follows. Finally d_p²=23 and d_p·f=7. Expanding the squared norm gives the displayed formula.

**The detector at a negative double.** First compare two putative preimages (p,I) and (q,J) with both sizes at most four. If Y(x)=−2 then x is not a mark in either. In each preimage it is the opposite positive corner of a strong pair, with its two parents positive at x. Fix the first preimage and put W=N(x)∩{v:Y(v)>0}. The two strong parents have four negative neighbours apiece at x, with intersection their two square negatives; all six members of the union lie in W. Indeed the two square negatives exhaust N(p)∩N(x), and their two parent contributions beat the tip cost of one; every other member is off N(p). No other selected parent can cancel the contributions. Every other selected parent is unsupported at x (no four-triangle), so adds at most one new negative neighbour. Since d_p is nonpositive on N(x), we obtain
~~~
                     6 ≤ |W| ≤ 6+(k−2) ≤ 8.
~~~
The same W contains all four negative tips at x of **each** parent in the strong pair of the second preimage too. If the two pairs had four distinct axes, their 16 edge incidences on xW and the two-per-edge bound would force |W|=8 with every used edge used exactly twice. This contradicts the selected-four single-edge theorem at x. Thus the two preimages have a common Fano f, with the **same orientation** (both positive at x). Deleting f from both leaves the equal field Y+f and smaller cardinalities. This argument does not require knowing p, q, k, or the strong pairs from x in advance.

**Why the induction terminates without any collisions.** For size ≤4, use induction on |I|+|J|. At any negative double apply the detector and the assertion for the smaller pair. If there is no negative double, both pencils have only weak contacts, and their sizes are distinguished as follows:
~~~
      k=0: cost 23, root value 3;       k=1: cost 23, unique value +2;
      k=2: costs 25,27;                 k=3: costs 29,31,33,35;
      k=4: costs 39,41,43,45,47 (16 tip incidences force b≥2).
~~~
At size zero or one read p directly and subtract to recover the empty family or the singleton. For the remaining sizes use the [unmarked weak pair](../2026-12-31-fano-125-127-inverse/), [unmarked weak triple](../2027-01-01-fano-triple-129-135/) or [unmarked weak quadruple](../2027-01-01-fano-four-139-147/) theorem, respectively. Their tip conditions follow from the actual edge and two-per-edge bounds above. This proves injectivity simultaneously on **all** sizes ≤4.

Lastly suppose |I|=5. If p=q, the root value determines the other size to be five as well; both subsets must be all axes at that station. If p≠q, Y(p)=−2 is off the second mark and so is an opposite corner for a strong pair in J. Both its axes pass through p and are positive there. Because there are at most five through p, both are in I with those same orientations. Subtract the two axes from the families, i.e. add their sum to Y: both remaining sizes are at most three, where joint injectivity has already shown that different marks are impossible. This covers all cross-size collisions, including a strong square corner being mistaken for a five-axis mark.

### Quantitative consequence at the current upper endpoint

Let F be the total number of Fano axes and h the total number of square pairs. Consider F=30. Use the [fivefold deficit identities and bounds](../2027-01-01-fano-at-most-thirty/README.md) with δ=5−|ℱ(p)| and populations a,b,c,d,z at deficits 1,…,5 respectively. Here b counts sites, not pairs of a selected subset. Then

    a+2b+3c+4d+5z=75,
    ∑ₚ 2^|ℱ(p)| = 1968 + 8b + 20c + 34d + 49z.

The linked integer-field test gives

    L=28b+78c+138d+208z−492−14h ≥ 0.

When z,d or c is nonzero use H=9,6 or 3 respectively, choosing the first applicable value. As in the linked proof, take the vertex of highest deficit. Its required neighbour sum is at least 3H+9, and its own baseline cannot contribute. Thus

    3H+9 ≤ 14+2c+5d+8z−(H−1)+floor(L/2).

These tests only weaken if h is replaced by a lower bound. Enumerating nonnegative populations of mass 75 gives minima of **2,094** and **2,221** distinct raw fields in the respective relaxations h≥0 and h≥40. For orientation, the minimizing tuples (57,3,0,3,0) and (48,1,0,0,5) pass these stated tests; no realization is claimed. The latter lower bound applies, in particular, at the endpoint of zero genuine 018 and exactly 585 genuine unoriented 026, since the linked result then forces F=30 and h≥40. These are conditional lower bounds, not exclusions.

The general disjoint counting and the norm/profile formulas also apply to any restriction of the input to a chosen family of axes.

**Replay:** `python3 -IBu verify.py` audits the formulas on every red/blue/strong table with k≤5 and the necessary triangle and tip restrictions; checks the double detector on every pair of strong tip masks on pools of size 6,7,8; and verifies the disjoint weak cost ranges and both population bounds. The single-edge input and the weak inverses are previously published physical theorems; they are not inferred from these small tables.
