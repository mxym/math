# At most twelve genuine 018 lines share four positive stations

Zhang, Yongxian

Fix four actual stations U. In any SRG(99,14,1,2), at most **twelve** distinct genuine neutral 018 lines can be oriented with U positive. No restriction on rank, spectrum of short fields, or Fano contacts is used. If there were thirteen, fix exactly thirteen; below m=13. The argument assumes the [five positive station multiplicity bound of two](../2027-01-01-signed-independent-quintets/).

The ordinary shores are independent 9-sets of mutual degree four. Thus U is independent. Define q(y)=|N(y)∩U|. Sites with q=4,3,2 are called high; their numbers are a,b,c. Pair counting gives 6a+3b+c=12. At most one site can see all four, and if such a site exists then b=0: distinct sites have at most two common neighbours. If a=0 then b≤4, one site per triple. Let E be the sites outside U with q=0. Every positive outside U is in E and is used by **at most two** of the selected lines, since any such occurrence extends U to the same five positive pins.

For each high site y put r_y equal to the number of selected lines negative there. High sites cannot be positive. Any q=4 site is negative in all m; any omitted q=3 site must be the (unique, if present) triple-height site of that particular 018. Thus each line omits at most one q=3 site. Write X,Y for the sums of r_y over q=3,2. The nine negative sites of one line see 16 total incidences from U. Subtracting the nine sites and adding back the number seeing zero yields
~~~
  3am+2X+Y = 7m + total number of zero-seeing negatives ≥7m.
~~~
Adjacent high sites i,j cannot both be negative in a line, so r_i+r_j≤m.

**What the high graph can supply.** Since A²=12I−A+2J, at y outside U the q-sum of its neighbours is 8−q(y). Subtract the number of its neighbours of strictly positive q from that sum to get
~~~
  |N(y)∩E|=6+ Σ_(h~y,q(h)≥2)(q(h)−1).
~~~
A selected negative y must see 4−q(y) positives in E, each available at most twice over all lines. Two distinct q=3 sites already share at least two pins and therefore cannot be adjacent. A q=4 site has no high neighbour. At a q=2 site with pin pair ij, write d for its number of adjacent q=2 sites and t for its number of adjacent q=3 sites. Then s=d+2t≤3: in N(y) the common-neighbour pairs for the two pins outside ij are two distinct two-element sets, since if they were the same their two members would share y and both those pins. So at least three neighbours outside U have positive q; hence |N(y)∩E|≤14−2−3=9. At a q=3 site all adjacent q=2 sites must see the one missing pin, for an adjacent pair cannot have two common pins. Thus their number v≤2.

The capacity bounds now read r_y≤6+s on a q=2 site and r_y≤min(m,12+2v) on a q=3 site. Weight each 2–2 edge by 1/3 and each 2–3 edge by 2/3 in the sum of vertex loads Y+2X. The total coefficients used at each vertex by edge bounds r_i+r_j≤m are s/3≤1 and 2v/3≤2 respectively. Bound the unused coefficient by the vertex capacity; split the edge payment equally between its two ends. The resulting contributions are at most
~~~
  q=2: 6+s+(m/2−6−s)s/3,                 s=0,1,2,3;
  q=3: 2u+(m/2−u)2v/3,  u=min(m,12+2v), v=0,1,2.
~~~
At m=13 the first maximum is 7, the second 24. For a=1,b=0 this gives Y≤42<4m. For a=0 it gives Y+2X≤7c+24b=84+3b, smaller than 91 if b≤2.

**The final two shapes.** For b=4 one has c=0, and each line must select all four of the triple sites (2×3<7). Each has zero high neighbours and thus capacity twelve.

For b=3 there are exactly three q=2 sites. If every line selects all three q=3 sites then each of the latter, to supply thirteen, must have a q=2 neighbour. Such neighbours for different q=3 sites are different: the two shared pins use their entire common-neighbour budget. All three q=2 sites would therefore be adjacent to an always-selected site and could never be selected, inconsistent with 2×3<7. Otherwise some line selects only two q=3 sites; it must select **all three** q=2 sites, which are therefore independent. If any 2–3 edge occurs, every line using just two triples must omit its triple endpoint. Existence of such a line forces all 2–3 edges to have that one triple endpoint. The other two triples must hence be selected by all thirteen, although they have no high neighbour and capacity only twelve. If there are no 2–3 edges, all six high sites are independent; their capacities give X≤36 and Y≤18, yielding Y+2X≤90. All cases contradict the required 91.

    python3 -IB verify.py

The arithmetic check is self-contained. Twelve is an upper bound, not a construction.

## Two refinements at high triple occupancy

Call a pair of lines joined when their product in the chosen orientation is ten. These pairs form a matching. Indeed, by the [actual 018 overlap theorem](../2026-12-25-all-rank-018-slot-and-support/), if f is joined to both g and h, then f−g and f−h are genuine ordinary 016 fields. Each difference has four positive sites on the same five-set (the positive shore of f outside U). They thus agree on at least three positives. Their product is g·h−2, at most eight and at least four: applying the [integer charge identity](../2027-01-01-signed-independent-quintets/) to g,h and U gives 2g·h−4≥8. They are distinct even up to sign. By the [ordinary product bound](../2026-12-28-all-rank-016-product-three-excluded/) the product has to be four, but the [ordinary common square theorem](../2026-12-28-all-rank-016-four-contacts-must-be-a-square/) allows only two positive agreements then.

**Four triple sites force at most six lines.** If b=4, each of the four triple sites y is used in every line as proved above, and has exactly six neighbours in E. At y each line needs exactly one of these as the positive neighbour of y outside U (besides its three adjacent pins it has just one further positive neighbour). A repeated choice forces five common positives together with at least four common negatives, hence product ten. No two triple sites can give the same repeated pair of lines: the two sites already have two common pins, so the repeated choices would be different, forcing six common positives at product ten. Since a given fifth positive is used at most twice, each triple site gives at least m−6 repeated pairs. Thus 4(m−6)≤floor(m/2) and m≤6.

**Three triple sites cannot all be used in twelve lines.** Suppose b=3 and twelve lines are negative at all three triple sites Y. Their pin triples are distinct. In U let T be the three pins used twice in those triples; the remaining pin is used three times. Define the integral vector c by assigning 3 at T, 2 at the remaining pin, −2 at Y and zero elsewhere. Write M for the sum of the twelve lines, D=3I−A. As ten-products form a matching and all other products are at most eight,
~~~
M² ≤ 12·18 + 2(8·66 + 2·6) = 1296.
~~~
We have Σc=5, c²=43 and cᵀAc=−96. Since D²=21I−7A+2J, (Dc)²=1625. Each line has dot product 17 with c, so (Dc)·M=7·12·17. The vector z=Dc−M has coordinate sum −55 and square at most 65. Thus Σ z_i(z_i+1)≤10. But on T it is +1 and on Y it is −2, already requiring twelve. All other summands are nonnegative. This excludes the fully used case only: with b=3 and twelve lines at least one triple site would have to be omitted by at least one line.
