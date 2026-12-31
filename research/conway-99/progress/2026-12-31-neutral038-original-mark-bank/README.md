# Five original moments of all oriented neutral norm-38 fields

Zhang, Yongxian

**Scope.** Any rank and palette with no genuine neutral 024, not just a particular generating family of 038 axes. A raw charge-zero norm-24 field is automatically unit: a double would translate by a station column to absolute charge one and norm at most 19, below the minimum 21. Thus no raw 024 occurs. Count **oriented fields** in every shell, including neutral ones; a neutral axis contributes its two orientations. Write G038, G133, G232 and G335 for the *raw* integral populations of charge and norm (0,38),(1,33),(2,32),(3,35). A charged field is counted only in the stated charge. Pairs of tips of a wedge are unordered.

For each oriented neutral 038 field X let p,m count its positive and negative double sites. There is no higher coordinate (the charge-one translate costs at most 19). The preceding threshold theorem gives 0≤p,m≤2 and same-sign doubles independent. Opposite doubles x,y are adjacent: at a nonedge the norm of X−d_x+d_y would be 24. Here d_x=3e_x−Ae_x, d_x²=23 and d_x·f=7 f(x)+2q for a charge-q field f.

Define five directly observable original moments by
```
M00 = G038
M10 = 11G133 − 5G232 + G335
M20 = 10G232 − 4G335
M11 = 2 × (mark a +1,+1 undirected edge in a raw133)
M21 = (mark a +1,0,+1 wedge in a raw232; zero at center).
```
They are respectively Σ1, Σp, Σ binom(p,2), Σpm, and Σ binom(p,2)m over X. In addition, M21 equals the number of all-+1 wedges in raw133. No extra factor of two is charged for the two roots of a 232 inverse. All quantities involve at most three distinct stations; no uncomputed whole norm-38 shell is substituted for a marked subset.

**Classifying the charged sources.** A raw335 has mass −33 and norm 35, so its coordinate defect Σ(v²+v)=2. A negative double would shift up one station to q=4 norm42<44. Thus it is a unit field with just one positive w and 34 negatives. Its neighborhood at w has ten negatives and four zeros, by Ac=−4c−6. In a raw232 a positive double is impossible by a translate to q=1 at norm ≤19. A negative double (or worse) at w shifts to q=3 at norm at most 35, and a value ≤−3 would give norm at most 21. For a double, the shifted field is a genuine 335 with w its unique positive. This leaves no other negative double in the 232. Conversely c−d_w for every raw335 has norm 32 with w its negative double and precisely the four zero neighbors of w as positives. The other 232 fields are unit, with five positives. All positive shores of raw232 are independent under the stated no-024 hypothesis: two adjacent +1 sites x,z produce the raw neutral field d_x+d_z−b of norm 36+32−44=24.

A raw133 has no positive double: its negative translate at value +2 would be neutral 024 (higher values are already impossible by mass/charge bounds, or by the defect and the next translate). More explicitly a value ≥3 would translate to neutral norm ≤10; a neutral zero translate here would force the original field to be one station column of norm 23, not 33. A value ≤−3 translates upwards to q=2 norm ≤18<22. Two negative doubles cannot coexist: adding both columns at adjacent roots gives q=3 norm 21; at nonadjacent roots it gives q=3 norm 35 with *two* positive sites. Therefore every nonunit 133 has exactly one negative double z and ten +1 marks, instead of the eleven in a unit 133. This nonunit population is in bijection with a raw232 marked at one positive z: add d_z to the 133, or subtract it from the 232. Consequently the exceptional count is 5(G232−G335)+4G335=5G232−G335.

**Actual marked inverses.** A positive double x in X gives b=d_x−X of norm 33, at which b(x)=1. Conversely every raw133 marked at x with value +1 yields X=d_x−b, with x a positive double. This proves M10. A second marked *positive* double z gives c=d_x+d_z−X with norm 32 and +1 at x and z (nonneighbors). Conversely mark any two +1 sites of a raw232; they are nonneighbors and produce such X. This proves M20.

If instead y is marked as a negative double in X, then y is adjacent to x and b(y)=1. Conversely mark an oriented edge x,y of +1 sites in a raw133. Then d_x−b has the required signs at x and y. Hence M11 counts oriented edges, twice the unmarked-endpoint edge count. For a pair of positive doubles x,z and a negative double y, the same y is adjacent to both x,z and c(y)=0. Conversely these three marks in a raw232 produce precisely X, so this is the +1,0,+1 wedge above. Finally sign reversal exchanges Σ binom(p,2)m with Σp binom(m,2). In the latter inverse, y,z are distinct +1 neighbors of x in b=d_x−X. This is exactly the all-+1 wedge in raw133. In fact the graph on +1 sites of *any* raw133 has maximum degree two and contains no triangle, at every palette: any vertex x with three +1 neighbors would force three negative doubles in d_x−b, and a triangular pair would be adjacent same-sign doubles. No charge-one 133 shell here is silently restricted to its unit part.

**Joint inventory and the physical missing parameter.** Let N_ab count all oriented X with (p,m)=(a,b), symmetrically N_ab=N_ba. Put h=N22. Direct binomial inversion gives
```
N22=h
N21=M21−2h
N20=M20−M21+h
N11=M11−4M21+4h
N10=M10−2M20−M11+3M21−2h
N00=M00−2M10+2M20+M11−2M21+h.
```
All six expressions are nonnegative integers; N00,N11,h are even by sign reversal of a nonzero field. This is a joint one-parameter stock description, not an assumed value of h.

Every occurrence in h carries a unique **actual square**, with the two positive doubles on one diagonal R and the two negative doubles on S. The raw232 receipts B=d_R−X and C=d_S+X are both unit: at a possible negative double B(w)=−2 the preceding 335 shift forces w adjacent to both roots of R and X(w)=0. But their two common neighbors are exactly the two negative doubles, contradiction. The same holds for C. They satisfy B+C=d_R+d_S, B·C=−2, and their supports have the following checkable picture. At the four outside triangle partners of the four square edges, B=C=−1 and X=0. No outside vertex sees opposite corners, and an outside vertex cannot see three corners, so the corner-contact populations at heights two, one and zero are 4,40,51. On these 51 blind stations B and C are opposites; exactly three are extra positives of B and three are extra positives of C. Indeed a positive of B or C off the four roots cannot give a negative sum on any site, since the other field is unit. On the ten exclusive neighbors of each positive double there are precisely four negative singles of X and otherwise zeros, and the analogous opposite-sign statement holds for each negative double: AX=−4X and the two opposite doubles already contribute four in magnitude. These are necessary conditions on a doubly marked square, not an existence claim.

Reproduce the arithmetic, charge/mark transitions and moment inversion with `python3 -IB verify.py`. Only the standard library is needed. The proof above supplies both directions of each physical inverse.
