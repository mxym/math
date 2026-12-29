# The complete 014/016/018 pair ledger on raw 026, and its physical 221 coordinates

Zhang, Yongxian

For a putative Conway graph of rank at most 38 over F7 (using K=27I+J−9A), **a nonunit raw neutral 026 has no two-field representation by actual 014, ordinary 016 or genuine 018 fields**. This allows arbitrary palettes. For real directions, with signs oriented to the short difference, all six necessary absolute products are as follows:

| input norms | required absolute product | theorem |
|:--|--:|:--|
| 14,14 | 1 | [all six actual Fano intersection types](../2026-12-21-fano-angle-one-026-price/README.md): the unique type at product one has just one common support site, hence no opposite under acute orientation; all ranks |
| 14,16 | 2 | [physical mixed angle two](../2026-12-28-genuine-fano016-angle-two/README.md), always unit at all ranks |
| 14,18 | 3 | [Fano and 018](../2026-12-29-fano-018-angle3-forces-unit026/README.md), always unit at all ranks |
| 16,16 | 3 | impossible for ordinary lines at all ranks ([ordinary product three](https://github.com/mxym/math/commit/eac5d31ca95e2b789fd2dd6a778a86a2e35dd204)) |
| 16,18 | 4 | [ordinary and 018](../2026-12-29-mixed-016-018-angle4-forces-unit026/README.md), always unit at rank at most 38 |
| 18,18 | 5 | [two 018 lines](../2026-12-29-018-angle5-forces-unit026/README.md), always unit at rank at most 38 |

There is no equal-line exception: equal or opposite fields have sum/difference of norm zero or four times the common norm. The table concerns actual pairs, **not** arbitrary integral representations by three fields, or emptiness of a raw shell. In particular a positive marker x of a genuine 121 Y gives h=d_x−Y of norm 26 with h(x)=2.

**Signed positive marker rule.** Take any such Y, and orient a field v of norm s∈{14,16,18} with Y·v=j≥0. Since Y−v has charge one, j≤s/2. If Y(x)=1 and v(x)=−1, then the neutral u=h+v has norm 12+s−2j, value 1 at x and u·v=s−7−j. For j≥s/2−3 the norm is respectively 18,16,14 or12. The last is impossible; each of the others gives a signed-unit field since a double shifted by a station would give a charge-one field below its minimum 21. But u−v=h is nonunit, contradicting the table. Thus on all palettes j≤s/2−4, or individually **3,4,5**. This cuts only oppositely signed positive markers, not angles in isolation. For s=14 this corollary is rank-free, since all pair rows containing 14 are rank-free.

**No genuine 026: original 221 box variables.** Write a_j,b_j,x_j for actual pair counts of 018/018, ordinary/ordinary and ordinary/018, respectively. The table gives a5=b3=x4=0. On this entrance the three pure and eight mixed extra coordinates below are also individually zero. For the pure two-splitting box h=p+q=p'+q' of genuine 018s, the axes are h, p−p', p−q'. All three are signed sums of two actual 018s, so each norm-26 slot would require a5. In the [physical original box convention](../2026-12-24-rank38-thirteen-physical-boxes/README.md), the unordered lengths add to 72; the native index shown after each triple is zero:
~~~
(16,26,30);  (20,26,26);  (22,24,26).
~~~
For an oblique box take genuine 018s a,a' and ordinary 016s f,f' with h=f+a=f'+a'. The three lengths before sorting the first two are s=||h||², t=||f−a'||² and d=||f−f'||²=||a−a'||²; they sum to 68. The first two are actual mixed axes, and d is an actual same-family axis in both species. Thus 26 at s or t would require x4; 26 at d would require both a5 and b3. In the original oblique index order the eight triples are:
~~~
(26,26,16); (22,26,20); (20,26,22); (18,26,24); (14,28,26);
(18,24,26); (20,22,26); (14,26,28).
~~~
All eleven coordinates vanish without assuming absence of genuine 121, without deleting any raw 026 term, and without interpreting an auxiliary variable as an unrestricted shell stock. Some of the pure and mixed zero rows may already be implied by other census inequalities. We claim no support elimination from this list by itself.

Run `python3 -IB verify.py` for the complete input-product and original category-index arithmetic. The first six rows rely on the separately published physical theorems, not this arithmetic check.
