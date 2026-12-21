# Negative-path inverse into raw351 and blind-root flags

Zhang, Yongxian

Let \(B\) be the graph-wide population of genuine charge-three norm37 fields in a hypothetical \(\operatorname{srg}(99,14,1,2)\) without true unit026, and let \(\Theta=\sum_b \theta_b\), where \(\theta_b\) is the number of triangles on the negative shore of \(b\). The two positive sites are nonadjacent, and their two common neighbors are negative by the [unit 026–337 transfers](2026-12-20-unit-26-37-transport.md). No rank or triangle condition is needed except for the atlas normalization in the last section.

## An unmarked raw field reads the path and source

For a physical induced path \(S=\{a,m,c\}\) on the negative shore of \(b\), with center \(m\), put \(u=-b-D_S-\mathbf 1\). Here \(d_x=3e_x-Ae_x\) and \(D_S=\sum_{x\in S}d_x\). The station sum has charge three and norm \(21\cdot3+2\cdot3^2-14\cdot2=53\). Its product with \(b\) is \(-3\), so \(u\) has charge three and norm \(37+53-6+99-132=51\). The two endpoints have \(u=-2\), and the center has \(u=-1\).

On an exterior site \(x\),
\[
 u(x)=d_S(x)-1-b(x).
\]
Consequently the only additional negative doubles of \(u\) are the old positive roots which miss the entire path; call these roots *blind* for the path. All its negative doubles are independent, because the ends are nonadjacent, the roots are nonadjacent, and each blind root misses the path.

Conversely, any signed \((-2,-1,-2)\) induced path of a raw351 yields \(b=-u-D_S-\mathbf 1\). Its charge is three and its norm is \(51+53+2(-8-1-8)+99-132=37\); all three marked sites are negative. This is a true337: defect four rules out \(+2\); at any \(-2\) site its neighbor sum would have to be \(2\), but the signed defect would leave at most one positive single. Thus the field is unit.

In an output from the forward construction there is exactly one eligible marked path. A second common neighbor of the original two endpoints would be exterior to \(S\) and would have \(u=d_S-1-b\ge 0\). If one instead uses one endpoint and one blind root as the outer pair, any common neighbor is exterior to \(S\), sees the path, and is not old positive because the two old positive roots are nonadjacent. It again has \(u\ge0\), so it cannot be the new center. Finally two blind roots have only the two old common hats as common neighbors, both old negative, again with \(u\ge0\). This proves genuine injectivity into **unmarked** raw351 fields at the same graph-wide scope.

## Blind witnesses and the two raw counts

The negative degrees of a genuine 337 are \(2,3,4\) on \(17,16,2\) negative sites, respectively, by the eigenfield row and the signs of the two shared hats. Thus each field has 45 negative edges and exactly
\[
 17\binom{2}{2}+16\binom{3}{2}+2\binom{4}{2}-3\theta_b=77-3\theta_b
\]
induced negative paths, marked by their physical center and unordered ends.

Fix either old positive root \(p\). Its ten negative neighbors have total negative degree \(8\cdot3+2\cdot4=32\). Their matching link induces at least three edges (only four of the fourteen link sites are zero). Thus the 25 negative sites far from \(p\) induce at least \(45-32+3=16\) edges. For their degrees \(d_x\), the sum of \(\binom{d_x}{2}\ge d_x-1\) is at least seven. There are in fact **no** negative triangles in this far set. Set \(g=b-d_p\). It has charge two, norm \(37+23-2(13)=34\), a negative double at \(p\), and value \(-1\) at all of these far negatives. If a far negative triangle \(T\) existed, \(g+D_T\) would have charge five and norm \(34+39+2\cdot3(-7+4)=55\); this attains its signed mass floor but retains the negative double at \(p\), impossible. Thus both positive roots of \(b\) meet every negative triangle, and the seven counted paths really are induced. If \(L\) is the sum of the number \(k\in\{0,1,2\}\) of blind roots over all original path flags, then \(L\ge14B\).

Let \(R_2\) count all raw351 nonadjacent unordered pairs with both entries \(-2\), and \(R_3\) all raw351 independent unordered triples with all entries \(-2\). An injected image with \(k\) blind roots contributes exactly \(\binom{2+k}{2}\ge1+2k\) to \(R_2\), and \(\binom{2+k}{3}\ge k\) to \(R_3\). The image injectivity precludes multiple use of a field. Thus
\[
 R_2\ge105B-3\Theta,\qquad R_3\ge14B.
\]
Both can retain more nonnegative slack: if \(L_2\) counts the flags with both roots blind, the right sides before substituting for \(L\) are \(77B-3\Theta+2L+L_2\) and \(L+2L_2\). No numerical exclusion is claimed from these rows.

## Rank-38 atlas normalization

In the published 138-coordinate station atlas, \((a,t)=(3,51)\) is nonnative (\(9t-11a^2=360\not\equiv0\pmod7\)). Thus each physical census is \(344\) times the \(W\)-sector average, multiplied by the number of physical patterns. Pair normalization is \(4158=\binom{99}{2}-693\). Independent three-set normalization is \(98406=\binom{99}{3}-231-8316-693\cdot72\), subtracting triangles, induced two-edge paths, and triples with one edge, respectively. Identical entries require no further order factor. The original canonical descriptors are
\[
\begin{array}{c|l|r}
 &\text{descriptor}&\text{physical count}\\
R_2 &[0,\mathrm W,(-4,58,2,2)]\quad\texttt{atom350}&344\cdot4158\,a_{350}\\
R_3 &[\mathrm T0,\mathrm W,(-3,51,2,2,2)]\quad\texttt{atom1421}&344\cdot98406\,a_{1421}.
\end{array}
\]
The already captured path identity is \(344\cdot8316\,a_{3488}=77B-3\Theta\), with descriptor \([\mathrm T2,\mathrm W,(-3,37,1,1,1)]\). In these coordinates \(\Theta=344\cdot231\,a_{3959}\), where the descriptor is \([\mathrm T3,\mathrm W,(-3,37,1,1,1)]\); it is distinct from the \(\mathrm T2\) path atom.


## Related exact raw234 three-station price

For this addendum assume in addition that there is no true121, as on the terminal six-type face. The transformation \(g=b-d_p\) is reversible on all nonunit raw234. A positive double can be removed by subtracting its station, yielding charge one norm21, necessarily a forbidden true121; larger positive entries yield cost below the signed floor. An entry \(\leq-3\) can be raised by adding its station, yielding charge three and cost below the signed floor. Thus any nonunit raw234 has a negative double. Adding its station gives charge three norm37 and hence a genuine337, with the pivot positive. Any other negative double would remain doubled or become more negative, so the pivot is unique. Conversely an old positive root \(p\) of a true337 creates precisely this sole negative double in \(b-d_p\).

The positive shore of such a raw234 consists of the other positive root and the four zero neighbors of \(p\), independent by the two 026–337 transfers. Its signed \(-1\) shore is exactly the 25 old far negatives, with precisely sixteen edges: the four isolated zero seats of the link are paired to distinct negative seats, leaving exactly three negative-negative link edges. In particular all triangles in its negative-single graph are absent, even without a global triangle-free assumption on 337.

Let \(G_{234}\) count raw234 graph-wide, and \(E_{234}\) count physical adjacent positive pairs. For each raw234 count a path on three negative singles by center and unordered endpoints, with its endpoints allowed to be adjacent; total this statistic as \(A_{234}\). Equivalently \(A_{234}=T_2(-1,-1,-1)+3T_3(-1,-1,-1)\). For a unit type, there are six positives and 28 negatives, and the negative-neighbor degree of a negative site equals its positive-neighbor degree. Their degree sum is \(48+2e_P\), and so their pair count is at least \(20+2e_P\), and at most \(30-e_P\) from positive common-neighbor slots. For a nonunit type the pair count is at least seven from its sixteen edges and 25 negative singles. It is at most fourteen: the five positive sites offer twenty pairs' common-neighbor slots, but the negative double occupies six, one for each of the six pairs among the four old near zeros. Negative singles miss that double, so their negative and positive degrees still agree.

There are exactly \(2B\) nonunit raw234 fields, one per old positive pivot. Consequently
\[
 20G_{234}+2E_{234}-26B\ \le\ A_{234}\ \le\
 30G_{234}-E_{234}-32B.
\]
On the terminal six-type face there is no raw neutral norm26 field (a nonunit one produces a forbidden true121). The reflection \(D_{\{x,y\}}-g\) at any positive edge of a raw234 would be precisely such a norm26 field, so \(E_{234}=0\) there. This extra zero is not needed for the stated inequality. In the same atlas, raw234 is nonnative, and \(A_{234}=344(8316a_{3347}+693a_{3873})\), \(E_{234}=344\cdot693a_{478}\). The corresponding descriptors are \([\mathrm T2,\mathrm W,(-4,58,2,1,2)]\), \([\mathrm T3,\mathrm W,(-4,44,1,1,1)]\), and \([1,\mathrm W,(-7,89,2,2)]\). The inequalities are statements about actual physical populations, not claims of a changed numerical ceiling.
