# Matching 028s: three good edges force productive-fold stock

Zhang, Yongxian

On the terminal rank-38 six-type face use the [established native classification](../2026-12-21-native236-saturated-three-positive-edges.md) and suppose \(T=Q=0\). The first condition removes true native123 and therefore the genuine native339 shape \(J_1\) with one positive edge. The second removes native raw339 with a negative double and two positive singles. Neither condition refers to negative triangles in 337.

Call an **oriented** true native028 \(f\) admissible for this lemma if both signed shores induce matchings with \(e\) edges, every zero-capped edge on one shore has a zero-capped opposite edge at the same cap, and every isolated negative-capped positive edge in either orientation reverses to a saturated true native236. The cap correspondence is automatically a bijection: at a zero cap of a genuine unit 339 inverse there are precisely two old positives and two old negatives and the two paired link edges are unique. Here the correspondence is a premise, not a claim for arbitrary 028s. Call the opposite-capped isolated edges good. Write \(m\) for the number of good edges per shore. The signed count \(M_3\) is the number of admissible orientations with \(m=3\), not the number of sign-pairs. Then
\[
 M_3\le16(P+F+2M),
\]
where \(P,F,M\) are the established true \(J_0\) positive-pair types (one productive common zero, one failed common zero, and two common zeros). In particular \(M_3=0\) if all true \(J_0\) have no positive pair with a common zero.

## The exact old-edge incidence in a saturated reverse

For a good positive edge \(E\), write \(g=D_E-f\). Its seven positives are \(E\) and the five old negatives missing \(E\). In the saturated shape the latter induce \(2K_2\sqcup K_1\). The \(K_1\), denoted \(q\), is the unique positive isolate of \(g\). The native fold \(w=D_{P(g)}-2g\) has charge 3 and norm 39 and \(w(q)=+1\). On any old \(g\)-zero it is \(-d_{P(g)}\). A common zero of two positives in \(g\) would give a \(-2\) there; a negative triple cannot occur at charge 3, norm 39, and with the positive isolate the only possible nonunit shape is \(Q\). Hence under \(Q=0\) no old \(g\)-zero sees two of its positives, and the fold is genuine unit.

Suppose an opposite edge is partly hit by \(E\). Its touched end becomes \(g\)-zero, and sees both the untouched end and an end of \(E\), a contradiction. A zero-capped opposite edge cannot wholly miss \(E\): its cap sees only the signed old matched edges at that cap, and the paired positive edge there is a bad edge, not \(E\). The cap therefore stays zero in \(g\), again seeing two of its positives. Consequently \(E\) fully hits every bad opposite edge, and exactly \(e-2\) opposite edges in all. Each edge it hits has two cross contacts forming a matching. With a good opposite edge this follows by applying whole-or-none in both signs; a third cross contact would make two triangles share an edge. With a bad opposite edge, its known zero cap forbids one end of \(E\) seeing both its ends, and the same no-two-triangles argument rules out three contacts. The cap of \(E\) is therefore not in an opposite matched edge. Each end of \(E\) has five old negatives, so among the \(u=14-2e\) old opposite isolates there are exactly \(10-2(e-2)=u\) contacts to \(E\), with precisely one double contact at the cap. Thus \(E\) misses a unique old opposite isolate.

## Three good edges and a real shared zero of the fold

When \(m=3\), fix a sign and index its good edges \(E_1,E_2,E_3\). Each meets just one of the three opposite good edges, and the full blocks form a permutation by the same reasoning in the opposite orientation. Write \(q_i\) for the unique opposite isolate missed by \(E_i\). For \(j\ne i\), each end \(a\) of \(E_j\) is old \(g_i\)-negative for \(g_i=D_{E_i}-f\), and has precisely one positive neighbor among the two retained good opposite edges. There is no contact to \(E_i\). Thus on those two ends the fold \(w_i=D_{P(g_i)}-2g_i\) has
\[
                   w_i(a)=1-[a\sim q_i].
\]
If \(q_i\) misses both ends, \(w_i\) has that positive edge and the unrelated positive isolate \(q_i\); the three positive singles exhaust the defect, so this is \(J_1\), not a literal triangle. That shape is forbidden by \(T=0\). If \(q_i\) meets exactly one end \(y\), the other end \(x\) is positive in \(w_i\) and \(y\) is zero, giving the **ordered** shared-zero flag \((w_i,q_i,x,y)\). Its two positive roots are nonadjacent. If \(q_i\) meets both ends, no flag is demanded.

The three \(q_i\) are distinct: an equality would miss a rival whole edge, which was just forbidden. Let \(L\) be the number of the six ordered combinations \((i,j)\), \(i\ne j\), that yield a shared-zero flag. Across the three good edges there are \(3u\) contacts to the opposite isolates. The three \(q_i\) give \(12-L\) of them, while the other \(u-3\) isolates each meet each good edge. Thus \(3u\ge12-L+3(u-3)\), i.e. \(L\ge3\). This argument does not treat every fold as nonliteral from the outset: the single-contact case forces a nonliteral \(J_0\) by its shared-zero path, and the final charge uses only these actual flags.

## At most 24 inverse marks per ordered shared-zero flag

Fix \((w,q,x,y)\). In the original marked \(g_i\), the opposite retained good edge that hits the rival \(xy\) is a true matched positive edge \(ab\), with \(a\) seeing \(x\) and \(b\) seeing \(y\). Its ends are \(w\)-zero. The vertex \(a\) is one of at most three \(w\)-zero neighbors of \(x\) other than \(y\), and \(b\) is then the other common neighbor of the nonedge \(ay\), besides \(x\). This gives at most three physical choices of \(ab\).

For fixed \((w,q,ab)\) there are at most four saturated \(g\)'s. Here is the short independent counting argument. Each has positive set \(\{q,a,b\}\sqcup L_g\), where \(L_g\) is two isolated matched edges. The fold equation gives \(D_{1_{L_g\triangle L_{g'}}}=0\bmod2\) for two such sets. In a nonempty binary support \(K\) of \(I+A\), write \(s=|K|\); internal degrees are odd and external degrees even. Its external pair count is at least half the external incidence \(7s-e(K)\); subtracting the internal count from the exact SRG pair count \(s(s-1)-e(K)\) gives
\[
 s(s-8)\ge\sum_{a\in K}\binom{d_K(a)}2.
\]
Thus \(s\ge8\), and equality gives an induced \(4K_2\) and external degrees \(0\) or \(2\). The four-site sets \(L_g\) are consequently pairwise disjoint and anticomplete. If there are \(r\ge2\) of them, any exterior point touching one of a particular \(L_g\) touches one of every \(L_g\); otherwise it can touch two of just one group or no groups. Exactly \(32\) points touch one of each, from the \(4\cdot4\) cross pairs of the first two groups and the two common witnesses per pair. Each \(L_g\) has 52 exterior incidences, so it has 10 further private two-touch sites. These private sets are disjoint, giving \(4r+32+10r\le99\), hence \(r\le4\). The case \(r=1\) is immediate.

For each \(g\), the marked \(E_i\) is one of the other two matched positive edges. It recovers \(f=D_{E_i}-g\), and \(xy\) identifies its rival. This is at most \(3\cdot4\cdot2=24\) ordered inverse marks. The physical ordered flags on all genuine \(J_0\)'s number \(2(P+F+2M)\): each common zero can be assigned either positive root as \(q\), and the \(P,F\) types have one such zero while \(M\) has two. Thus \(3M_3\le48(P+F+2M)\).

## Two supplementary endpoints of the same local argument

There is no admissible field with \(m=1\), because a saturated good edge must miss two opposite good edges. For \(m=2\), the two good edges on one side are anticomplete to the two on the other, forming a literal grid. For each fold from a good edge, the ends \(a,b\) of the other same-shore good edge are old \(g\)-negatives seeing none of the retained opposite edges. The folded coordinates are \(2-[a\sim q]\) and \(2-[b\sim q]\). A \(+2\) would exceed the charge-three norm-39 defect once \(q=+1\) is present. Both endpoints therefore meet \(q\), and the three positive singles make a true triangle \(a,b,q\); its station vector is exactly the fold by equal norm and inner product. This is the literal type, unlike the \(m=3\) zero-contact case.

For \(e=5\), \(m=4\) or \(5\) would force at least \(2m+(5-m)\ge9\) empty cells among the \(5\) by \(5\) paired-edge blocks, from the two complete opposite good misses per good edge and from the cap-paired bad diagonal. Hence the signed cross edges among matched endpoints number at most 32. But the ten positive matched endpoints have 50 negative contacts, of which at most 16 go to the four negative isolates (each sees four positives). This requires at least 34, a contradiction. At the zero-defect pure-DDD endpoint, all admissible five-edge orientations therefore have \(m=0\) or \(m=2\). This is not an assertion that all physical 028s are admissible or that the surviving terminal face is excluded.
