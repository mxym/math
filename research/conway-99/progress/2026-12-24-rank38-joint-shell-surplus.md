# A joint shell surplus for the unrestricted rank-38 four-family cover

Zhang, Yongxian

This is a necessary inequality on the entire rank-38 graph, with no missing-label, palette, or native-Hoffman assumption. Write S=8N016+9N018+N026+B, with the **unit oriented** four-family conventions of 0f9fdf6f4ddb890cf268fb022819b11d6ba90f6b. In source coordinates N026=344 U026, not the raw G026. B=G337 and V121=G121=344 U121 counts the unit charge-one 121 fields, not unoriented reflection pairs. The established global bound V121≤2772 comes from 693 edges with at most two unordered reflecting pairs apiece. G on the other ordinary shells below denotes the actual graph-wide unnormalized shell count, not the normalized count W or the residue-zero subcount C. In particular G222 counts all maximal Hoffman cocliques; G123 is the raw charge-one norm-23 population, including all 99 single-station fields.

Define
    P=16S−934812−20N016−10N026−B−21(2772−V121)−12N020.
Two separate exact 138-coordinate certificates prove the single maximum inequality
    P ≥ 54G222+36G226+9G335+6G333+9G444 + max{30G014, (30/7)(G123−99)}.
Every term outside the maximum occurs jointly in **both** certificates. The two alternatives inside it are not added. The right-hand side is nonnegative; for example every d_p=(3I−A)1_p is a different raw 123 with value +3 at p. All G222 are true one-sign fields; G226, G335, G333 and G444 are likewise units by their charge/norm minima and single-site reflections. For example a +2 in G226 would reflect to charge one below its minimum and a −2 to charge three below its minimum. No assertion is made that all 123s are units.

The checker directly subtracts the displayed left and right sides in the original 138 coordinates, then produces the remaining vector as a signed sum of genuine color equalities and a nonnegative sum of universal source rows. Counts are 23 nonnegative plus 22 equality rows for the first price; 34 plus 46 for the second. The source-hash-verified coordinate identities G020=(99·344/10)W(0,20,−1), G226=(99·344/2)W(−2,26,−1), and G444=(99·344/55)W(−4,44,0) fix the orientation/mark factors exactly, and the 121cap was already subtracted explicitly in defining P. No floating point, new numerical optimum, or assumption of a special endpoint is used in either identity.

In the actual pruned slot count R′ of the four-family proof, R′≥S+B−55,440. Hence besides the independent integer threshold R′−B≥2988, one can take the ceiling of
   2985.75 + [20N016+10N026+B+21(2772−V121)+12N020+54G222+36G226+9G335+6G333+9G444+max{30G014,(30/7)(G123−99)}]/16.
This has the *same* normalization as the original repeated-position inequality, including its one retained B term in S. If earlier extra slot rebates are used, charge each removal and surplus only once.

**Coupling to actual 018 collision slots.** Let C16,C20 be same-slot pairs of true 018s with actual difference cost 16,20, and let Z3 count slots with exactly three 018s, all pair differences 22. The rank-free weighted inequality at 4c116308 gives D=Σ_slots beta(m,2) ≤ 2C16+C20+Z3, and the 444 inversion bba875d0 gives Z3≤44G444 (in addition to 3Z3≤the eligible orthogonal 022×018-pair stock). Thus 9G444 in the bound can in particular pay (9/44)max{0,D−2C16−C20}; do not pay that expression twice.

**Lowest pure-337-free slice, not its exclusion.** If B=0 and S=58428, the earlier joint bound and directed parity force N016=N026=0, N018=6492; a possible N026=2 does not satisfy the slot-count congruence. The reflection pairs make V121 even, whence V121=2772. The new price has P=36−12N020 and N020 is even, thus either N020=0 or 2. In the entire slice G222=0 and G014=0 (the latter is an even neutral count), and at most eight raw 123s are not the 99 stations. If N020=2, P=12, giving simultaneously G226=0, G335≤1, G333≤2, G444≤1 and at most two extra 123s. If N020=0 then P=36, giving G226≤1, G335≤4, G333≤6, G444≤4, with all these quantities sharing the budget. In this case every double/triple slot owes only actual 022 directions; T=Z3≤44G444, C22≥2988+T, and 11N022−5E022≥2988+T. An e0 norm-22 line with all eleven blind vertices cannot have an independent blind set in **any** graph of this slice, since it would then yield two actual G222. The exhibited rational control 52132bee is still only a necessary relaxation, not a graph.

**Replay** with `atlas.json.gz` and `unres.json.gz` from the original source:
    python -I 2026-12-24-rank38-joint-shell-surplus-verify.py DIR

The [exact verifier](2026-12-24-rank38-joint-shell-surplus-verify.py) was replayed independently on the hash-pinned inputs: A: 23 positive rows + 22 equalities; B: 34 positive rows + 46 equalities; all 138 rational coordinates matched in each case. This is a stronger uniform necessary condition, not an exclusion of rank 38.
