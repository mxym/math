# A fifth root mark between saturated branches, and at most 31 contacts at energy 68

Consider 44 even binary words of length 21 and minimum distance at least ten. Suppose exactly four pairs have distance twenty. Delete their eight endpoints and call the remaining 36 words $Z$. Count distances twelve, fourteen, sixteen, eighteen in $Z$ as contacts, marks, arms, H-pairs, with respective degrees $q_v,p_v,\delta_v,\eta_v$. All graph degrees without qualification count **arms**. For a cubic vertex $v$ let $l_v$ count its neighbours of lower degree.

**Local theorem.** A degree-two vertex $o$ with two cubic neighbours and **at least four marks** cannot have both neighbours saturated, meaning $p_v=l_v$, if all four further neighbours through them have degree two or three. This includes the new case of five marks. No column-energy or contact budget is used.

**Application.** Append a positive constant column to the original 44 sign rows, obtaining $U$, and put $U^\top U=44I+2P$, $K=\sum_{i<j}P_{ij}^2$. At **$K=68$**, the number $E$ of **unordered** contacts within $Z$ satisfies $E\le31$. We make no exclusion of $E=31$ or of four distance-20 pairs in general, and no claim about the maximum code size.

## 1. The extra mark occupies one completion slot

Call the two cubic neighbours of $o$ the children, and each one's two further neighbours its grandchildren. Call a degree-two vertex a K-row, and a K-row with two cubic neighbours a TT root. A TT root has at most five marks by Four108 Section 3.2 at d4bf565dc8279714fbfb5506d689b38e16950fa1 (sixth.cpp, testing all sixth marks). With exactly four, the local theorem is proved at the following fixed versions:

* The two marked branches test, 8e0ee9b, archive SHA-256 83278e566258a9576b0ba36eb1b3aa99752345644b4dfb9cd918628f8ab71fa0, README 1e01394fdab4a4151c3094933739ed36119878185315ef124822d38041c558c6. Use **Sections 2–3** and the terminal records of the local test, not its energy-76 application.
* A four-mark root cannot have two saturated branches, f1a0326, archive 7b10795aa5b1c634003a4ea7f05cafce40820fd8646e2b1a4986908f3876ce80, README dd48e6d99bbabb297c3f41c947ac670e0467cef71315f2664939e3fae9558368.

Assume five marks and translate $o$ to zero. Select **any four** of its five marks. The eleven anchors are $o$, both children, the four grandchildren and the four chosen marks. The 421,150 lists and 18,986 charts of the first test require only the displayed rows for their coverage. In particular gen.py does not assert absence of a fifth mark. Nor do the chart symmetries require fixing a missing fifth row: apply the same isometry to it. We explain precisely why the later weight-ten-or-twelve restriction is safe with one slot released.

For either child $C$, its further two neighbours have types I (both cubic), II (one cubic, one K-row), III (two K-rows). Saturation at $C$ prescribes one, two or three marks, respectively. On each side select the five additional rows as in those proofs: the marks of $C$ and the further arm neighbours through the two grandchildren. They are disjoint from the eleven anchors; across sides the two lists may overlap. Every selected additional row has weight ten or twelve relative to $o$, **without** using exhaustion of the marks of $o$:

* A mark of $C$ has this property by the triangle perimeter bound with the arm $oC$.
* Relative to $C$, a descendant through a grandchild has support a whole agreement five-block plus five slots meeting each other block at least twice. Thus it meets the block for $o$ twice or three times, giving distance ten or twelve to $o$.

Consequently the fifth mark, of weight fourteen, cannot be among those rows. The further restrictions on either list from the old pool are still necessary: the children already have all arms specified, the grandchildren have arms, and the marks are in $Z$. All within-side and cross-side tests still follow from the same geometry. The subsequent search for four compatible distance-20 pairs is unchanged: it uses the eleven anchors and the two additional lists, not the absence of a fifth mark. Ignoring the fifth mark there only relaxes the comparisons. The pairs themselves are not deleted from the requirement of extending to 44.

The extra four modes II/II, II/III, III/III and I/III have **zero** compatible quartets before the completion step, by extra.log. For I/I and I/II, the original terminal list contains 6,800 quartet records on 407 charts. If $b'$ distinct rows occur in the two additional lists, then the previous calculation required $25-b'$ more rows of $Z$. Now the **one** fifth mark occupies one such slot. All other $24-b'$ rows still have weight ten or twelve (arms and all five marks exhausted; no H-mate), so each lies in the recorded old remaining pool. In particular we do not ask for $25-b'$ such rows, and do not assume the fifth mark itself fits the old pool.

The original minimum shortfall was two. After allowing one extra slot, the minimum is **one**, at line 806. File tt5.py verifies $24-b'>|\text{pool}|$ for every record, recomputing $b'$ from the actual masks. It explicitly checks weights, the deleted-pair endpoints and their comparisons to the lists and pool. The original list and log are supplied unchanged; the earlier full coverage and independent literal regeneration of the pools remain inputs. This proves the local theorem.

## 2. New inequalities

### 2.1. Full marked and deficient cubic vertices

Let $h$ count H-endpoints, $w=36-h$, and $(i,j,k,t,f)$ count degrees zero through four outside H. Denote the cubic set by $T$ and let $l=\sum_T l_v$. For $H,T$ and all remaining rows the mark sums are $A,x,B$, the contact sums $y,u,R$. A **full** cubic has $l_v=0$. If marked it has exactly one mark. At every nonfull cubic $p_v\le l_v$ by Four108 Section 2. Let $F$ be the number of full marked cubics. By the maximum-degree-one result at 83d293ff427f01b02d1cec1b6611e707c1ade5b9 (README 7629f9d858ae4cd187483f6fe108edfac4583c45d2cd1addf225c2eb2ae6d8cc), each of them has at least two neighbours among the other cubics. At $E\le33$ there are at least three by Four84 Section 2.1 (3101c24304c60ec369cbfba553f5e816e3ec5ddc). This latter test assumes four deleted pairs but no specific column energy. Its no-square condition holds: an arm square requires $K\ge100$ by 90f1730f978584bf660831e1e85b1c4c1c7b9b10 Section 1. Thus counting the available incidences $3(t-F)-l$ gives
$$
 F\le F_*=\left\lfloor(3t-l)/(5+[E\le33])\right\rfloor,\quad
 \sum_{v\in T,\ l_v>0}(l_v-p_v)=l+F-x\le\Delta=l+F_*-x.
$$

Apply the following only for $j=0$. Then $f=0$, and each grandchild of any TT root has degree two or three. Let $n_4,n_5$ be the counts of TT roots with four and five marks. Put $r_v=l_v-p_v$ on nonfull cubics and give each incidence from such a cubic the weight
$$
 \kappa_v=\begin{cases}
 0&r_v=0,\\
 1&r_v=1,\ l_v\ge2,\\
 2&\text{otherwise}.
 \end{cases}
$$
At a TT4 root the two weights sum to at least two. Indeed both cannot vanish, and a zero with a one would be a saturated side opposite $(l_v,p_v)=(2,1)$ or $(3,2)$, excluded by the local part of 7eef29a (archive c9c1d5169c0eb74d5343d19ebca5745ad1dece8fdded3798c6f5eb07cf627a8b). At a TT5 root their sum is at least one by Section 1; we do not need the one-unit lemma for TT5. Each cubic contributes to at most $l_v$ such roots and $l_v\kappa_v\le3r_v$. Consequently
$$
 2n_4+n_5\le3\Delta .
$$

### 2.2. The sign constraint at $e=4$

Let $a$ be half the sum of the 36 ordinary sign rows, $e=\|a\|^2$. Then
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |d_v|\le\|a\|_1\le e.
$$
A TT5 root has $d_v=-4-2q_v$. Thus none exists for $e<4$. At $e=4$, every TT5 root has signs **opposite** to $a$ at every nonzero coordinate of $a$, and $\|a\|_1=4$ if there is such a root. Each TT5 root must touch a positive-deficit cubic. When $r_v=1,l_v=3$, a cubic touching two such roots would have to be opposite to both roots on the support of $a$ (agreement blocks of neighbours are disjoint). Then $d_v=4$, whereas $p_v=2$ gives $d_v\le2$. Such a cubic therefore touches at most one. Other positive-deficit cubics touch at most $l_v\le2r_v$ of the TT5 roots. Hence $n_5\le2\Delta$ at $e=4$.

Set $M=\min(6,\lfloor(16+e)/4\rfloor)$ and
$$
 G=\big(B-i\min(15,\lfloor(28+e)/4\rfloor)-3k-(M-3)(2k-l)\big)_+ .
$$
With no leaves, at most $2k-l$ K-rows are non-TT. Therefore $G\le n_4+2n_5$. This gives three tests:

1. **Coarse:** $G\le6\Delta$, sharpened to $3\Delta$ at $e<4$, using $n_4+n_5\le3\Delta$.
2. **Weighted:** $2G\le3\Delta$ at $e<4$.
3. **Phase:** $2G\le9\Delta$ at $e=4$, since $2n_4+4n_5\le3\Delta+3n_5$.

They are skipped for $j>0$.

### 2.3. Three ten-mark H-pairs

An H-pair has at most ten marks. For a ten-mark pair $x,x'$, its mark set $S$ of ten rows is equidistant at ten, and $\sum_S v=-5(x+x')$. This follows from Four108 Section 2: the marks are opposite on the common agreement triple, so their squared sum norm is at least 300 and minimum distance makes it at most 300. Any row $z$ outside the pair and $S$ therefore satisfies
$$
 5(D_{zx}+D_{zx'})+\sum_{s\in S}D_{zs}=5,\qquad D_{ij}=(d(i,j)-10)/2\quad(i\ne j).
$$
Call an H-endpoint clean if it has no contacts in $Z$. Such an endpoint from another H-pair must belong to $S$, since otherwise all terms on the left are even (no arm is incident with H). At most one endpoint of that pair belongs to $S$.

Let $a_0=\max(0,A-9h/2)$; at least $a_0$ H-pairs have ten marks. If $a_0\ge3$, **among all the ten-mark H-pairs at most one endpoint is clean**. Indeed no single pair has two clean endpoints by applying a different ten-mark pair. If two different ten-mark pairs $x,x'$ and $y,y'$ have clean endpoints $x,y$, then $x,y$ both belong to the ten marks of a third pair. Thus $d(x,y)=10$. Each clean endpoint belongs to the opposite mark set, so $d(x,y')=d(x',y)=14$. Already $y,y'$ are both in the mark set of $x,x'$, contradicting its mutual distance ten since $d(y,y')=18$.

As an alternative check, the squared sum norm on these four rows is $4(4+20)-8\sum D$ over internal unordered pairs. Two H-edges and two marks already contribute $4+4+2+2=12$, forcing the norm zero and all remaining defects zero. Every one of the **32 exterior rows in $Z$** now has inner product zero with that sum, hence its total defect to the four is one. This requires 32 distinct contacts **incident with the four H-endpoints**, so $y_{\rm sum}\ge32$ (here $y_{\rm sum}$ denotes the entire H contact sum, not the row named $y$). To complete the contradiction without assuming a small total contact budget, use the two clean endpoints. Each exterior row has exactly one contact among the four and thus meets precisely one of $x',y'$ by a contact. In particular any mark of the first pair outside these four is impossible; the two cross marks use just two of its ten slots, leaving eight. This contradiction is independent of $E$.

The other H-pairs contain at most one clean endpoint each. The **H10 test** is therefore
$$
 a_0\ge3\quad\Longrightarrow\quad
 h-\left\lfloor y/(1+[e=0])\right\rfloor\le h/2-a_0+1 .
$$
Here $y$ again counts H contact incidences. At $e=0$ the formula for $d_v$ gives even $q_v$ on H, explaining the denominator. This is not a claim that 32 contacts alone violate $E$.

## 3. Integer domain at $K=68$

Repeat the arithmetic of Sections 4–5 of the maximum-degree-one proof at 83d293f, **not** its conclusion or numerical rows. By Four108 Section 1 the inputs now are
$$
 b=3i+2j+k-f,\quad e=96-3b-h-q,\quad
 P_*=\sum p_v=42+3b+3h,\quad q=2E .
$$
Here $j\ge4f$, since four-stars form separate components, so $b\ge0$. It follows that $E\le48$ directly. Test $E=32,\ldots,48$. Enumerate even $0\le h\le36$, nonnegative degree counts summing to $36-h$ with $j\ge4f$, $b$ even and $e\ge0$. Let $N=j+2k-4f$ and try $0\le l\le\min(N,3t)$ of the parity of $N$. Take all nonnegative class sums with $A+x+B=P_*,\ y+u+R=q$.

The initial caps are $A\le5h$, $x\le\min(3t,t+\lfloor2l/3\rfloor,l+F_*)$ and
$$
 B\le i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor)
 +4k+M_4+\min(N-l,M_8).
$$
For $d=4,8$, set $M_d=0$ if $e<d$, otherwise $k$ if $d^2\le e$ and $\min(k,\lfloor20e/(d^2-e)\rfloor)$ in the other cases. This bounds the number of K-rows at $d_v\le-d$ by Cauchy on their sum. Six marks require a non-TT row by Four108 Section 3.2. The bound on $x$ also uses $p_v\le3$ and $p_v\le1+2l_v/3$, immediate from the nonfull and full bounds. If $A>9h/2$, at least one ten-mark H-pair exists, and the clean-endpoint argument preceding the new test gives $y\ge(1+[e=0])(h-2-\min(10,h/2-1))$.

For the following classes let $d'$ be the sum of $d_v$, and $M'$ the indicated upper bound for the squared sum norm. Use $M'\ge0,\ |d'|\le e\cdot\text{size},\ (d')^2\le eM'$. The bounds use $n(n+20)-8\sum D$ on $n$ rows, subtracting for internal arms and H-pairs and for the minimum number of internal marks and contacts implied by each class sum. Here $m=w-t$.

| Class | $d'$ | $M'$ |
|---|---|---|
| H | $D_H=20h-4A-2y$ | $h(h+4)-8(2A-P_*)_+-8(y-E)_+$ |
| Outside H | $2e-D_H$ | $w(w-16)+12b-8(P_*-2A)_+-8(E-y)_+$ |
| Cubics | $D_T=10t-4x-2u$ | $t(t-16)+12l-8(u-E)_+$ |
| Other rows outside H | $2e-D_H-D_T$ | $m(m+20)-12(j+2k+4f-l)-8(2B-P_*)_+-8(R-E)_+$ |

## 4. Counts and verification

The following counts are cumulative. SCREEN.txt also gives each test in isolation on the initial assignments. In rows.txt every row lists the initial data followed by $F_*,\Delta,G,a_0$, the lower bound on clean H-endpoints and four Boolean survival flags.

| $E$ | Initial | Coarse | Weighted | Phase | H10 |
|---:|---:|---:|---:|---:|---:|
|36 through 48|0|0|0|0|0|
|35|12|0|0|0|0|
|34|223|1|1|0|0|
|33|207|2|0|0|0|
|32|1,550|74|18|6|0|

For example, the one assignment at 34 after the coarse test has $(h,k,t,e,l,A,x,B)=(6,6,24,4,12,27,22,29)$ and $\Delta=2,G=11$, failing phase. At 33 the two assignments have $(10,6,20,2,12,50,19,21)$, $\Delta=1,G=3$, failing weighted. The last six assignments at 32 have $h=10,e=4,A\in\{49,50\},y\le6$. At least four H-endpoints must be clean while at most two can be. These checks finish the proof of $E\le31$. As a deliberately weaker control at $E=31$, the same tests leave 278 out of 6,428 initial assignments. Such assignments are not examples of codes.

Run **sh replay.sh** with standard Python 3.10+, sha256sum and cmp, assertions enabled. The new calculations take only the archived records and arithmetic, not a repeated exhaustive search of the old branch lists. Full sources and earlier audits remain at the fixed input commits above.
