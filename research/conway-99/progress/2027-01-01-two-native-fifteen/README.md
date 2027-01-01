# Two native Hoffman cocliques allow at most fifteen Fano axes

Zhang, Yongxian

At station rank 38, independently of palette, the presence of two different original-native Hoffman 22-sets forces **F≤15**. If F=15 then any two such sets intersect in **eight** points, with at most four Fano support incidences in total on those eight. We do not assert that this last layer exists. On the entrance without genuine 018 this gives T≥3,506 for the number of genuine 026 axes if J≥2; with just J≥1 one gets T≥1,334.

## Pins and moments

Select n=16 axes if possible; the case n=15 will sharpen equality. Denote the native sets by C,D, X=C∩D, i=|X|∈{1,8}, and U the complement of their union, of size 55+i. Every Fano has one positive and one negative support pin on each of C,D and no blind point there. By the [common-pin three-Hoffman inequality](../2027-01-01-native-singleton-pair/) red contact is impossible on a native set. The [four-through-red theorem](../2027-01-01-fano-four-through-red/) therefore bounds the support occupancy k by three on each set. For n=16 there are at least ceil(32/3)=11 occupied pins on each; the [ternary Hoffman design theorem](../2027-01-01-native-c-ternary/) then excludes blue there as well. The [absence of strong triangles](../2026-12-31-fano-four-contact-triangle-free/) gives k≤2 on the two sets. At n=15 we need only k≤3. Do not assume fullness of either ternary design at 15.

Let s=Σ_X k, and define three integer-valued columns on U: a=number of neighbours in X, k=selected support occupancy, w=selected blind occupancy. Write P=binom(n,2) and b,h for the global numbers of absolute-two and absolute-four pairs in this selection. The [physical support/blind intersection table](../2026-12-31-fano-venn-cubic-native/), with [heavy four-contact](../2026-12-31-fano-four-no-cheap-edge/), gives SS=1,2,4, WW=3,2,5 and each directional SW=3,2,2 for weak-one, weak-two, strong-four. For a single axis, a bright site has two support and three blind neighbours, a support site four support and no blind neighbours, a blind site neither. In particular Ak=2n+2k−2w, Aw=3(n−k−w). The native pins have w=0 and all neighbours of X are in U. Thus on U the zeroth and first moments are

    Σa=14i,   Σa²=14i+2i(i−1),   K=Σk=10n+s,   W=Σw=15n,
    Xk=Σak=2ni+2s,                 Y=Σaw=3(ni−s).

The second moment of a counts two common neighbours for each independent X-pair. For global kk first count binom(k,2); for ww and kw the native union contributes zero. Writing β(m,l) for the minimum sum of squares of l integer entries with sum m (attained by floor/ceiling), we obtain

    Σ_U k² ≤ kk = 14n+2(P+b+3h)−β(s,i)−2β(2n−s,22−i),
    Σ_U w² = ww = 15n+6P−2b+4h,
    Σ_U kw = kw = 6P−2b−2h.

## Exact four-column obstruction

Require the Gram of (1,a,k,w) to be positive semidefinite. Increasing its k diagonal to kk is a relaxation. The leading two-by-two block G has known entries (55+i,14i;14i,14i+2i(i−1)) and positive determinant. Subtract its exact projection, requiring both diagonals of the remaining two-by-two matrix and its determinant to be nonnegative. All operations in the verifier are integers after multiplication by det G.

Where i=1, all 14 neighbours of the one common pin and the remaining 42 sites form two disjoint bins, with a=1 and 0. For c=u k+v w the same integer inequality gives

    Σ c² ≥ β(u Xk+v Y,14)+β(u(K−Xk)+v(W−Y),42).

Use it for (u,v)=(1,0),(0,1),(1,2). The ranges are exhaustive: 0≤s≤i times the relevant pin cap, 2n−s≤(22−i) times the cap, h≤floor(3n/2) by the [universal strong degree bound](../2027-01-01-fano-strong-degree-three/), and n−11≤b≤P−h by the [absolute-two edge in every twelve axes](../2027-01-01-fano-twelve-force-two/). The latter follows since one can delete at most one endpoint per blue edge to get a blue-independent set. No labelled graph enumeration and no assumption that n is the complete family are used.

    python3 -IB verify.py

The obstruction at n=16, i=8 can also be read as **s≤3 versus s≥4**. For an independent check first omit the capacity test 2n−s≤2(22−i), but still subtract the minimum unrestricted pin square sum in kk. Direct principal determinants then allow only s=0,1,2,3. On the other hand the fourteen points of C outside D carry at most 28 of the 32 support incidences, forcing s≥4. At n=16, i=1, even the relaxed test leaves nothing. Run `python3 -IB determinant.py` for this alternate check; its counts before the capacity cut include deliberately inadmissible rows.

The 16-axis domain is empty for both intersection sizes. For 15 axes the one-pin domain is still empty, while at intersection eight the necessary values of s are 0,…,4. Finally the [original 221 native inventory bound](../2027-01-01-native-deficit-fano-25-21/) is 6508T+86754N≥13929579J−6954955+748548+29806(54−F). For J≥1 use F≤22, and for J≥2 use F≤15; the two right sides are 8,676,964 and 22,815,185 respectively, giving the quoted lower integers at N=0.
