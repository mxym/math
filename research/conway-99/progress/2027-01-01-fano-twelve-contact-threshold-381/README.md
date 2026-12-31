# The twelve-contact threshold and a second-entrance lower bound of 381

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), let N and T count genuine unoriented 018 and 026 axes. Then **T + 12N ≥ 381**, with no other palette assumption. In particular, when there is no genuine 018 there are at least 381 genuine 026 axes. This is a necessary inequality, not an exclusion of the entrance.

The two local statements used here concern Fano axes whose supports pass through **one vertex**, not necessarily a common edge. On any six or seven of them at most twelve pairs have absolute inner product two. Moreover, if there are exactly twelve such pairs, at least two pairs have absolute product four. The assertions concern distinct genuine unoriented axes and are valid on a selected subfamily as well.

## Local enumeration

Use the [six-label bound](../2026-12-31-fano-six-twelve-contacts/) and the [seven-label bound](../2027-01-01-fano-seven-thirteen-cap45/) as inputs. Write b_x,h_x for counts at the selected vertex of absolute products two and four respectively. Six labels already give b_x≤12; for seven labels it remains to exclude exactly b_x=13. For the second assertion test b_x=12 with h_x=0 or 1 for each number of labels.

The three scripts specialize the same pinned [seven-label physical enumeration](../2026-12-31-fano-seven-light-sixteen/). The coverage argument is unchanged. Orient the fields positively at x. The terminal four-sets have intersection sizes 0,1,2 for products one, two, four. Generate every non-two graph up to the stated edge limit by adding vertices and taking actual permutation representatives; color the non-two edges one or four. Retain necessary Gram rank/discriminant over F7, then the indicated exact b_x,h_x. For seven labels remove triangles and four-cycles in the four-graph as in the seven-label bound. Construct all column multisets, group them into seven physical mate pairs and canonicalize by actual changes of labels. The six-label version uses an extra empty label only for the canonical key, dropping it before constructing the signed fields. For the seven-label versions we use the [published matching source](../2026-12-31-rank38-fano-seven-fourteen-376/). Every overlap at two tips uses the heavy alternative as proved in the [four-pair theorem](../2026-12-31-fano-four-no-cheap-edge/). All templates, blind masks and their joint filters are the same as in the two input bounds. As there, incomplete individual lists are discarded rather than used to reject a chart. Search limits retain possible completions. Generation overruns abort rather than proving anything.

Here are the counts for seven labels at b_x=13. The columns are retained Gram inputs, multisets of terminal columns, mate lists, canonical keys, signed charts and survivors of the three physical passes.

~~~
h_x   Gram    bags   matched    keys    signed    templates   blind   joint
 0      19       0         0       0         0            0       0       0
 1      96       7      1226     462       136            6       0       0
 2     355     352     59865   17135      4196          447       0       0
 3     658    1298    252613   71124     66022         3859       0       0
 4     570    1476    309288  120395    310135        24739      58       0
 5     336    1073    159734   76242    409629        38286     166       0
 6     110     397     33580   13859     62457         2597      10       0
 7      16     222      9632    4293     20526          782      56       0
 8       1      44      1168     294      1358            0       0       0
sum   2161    4869    827106  303804    874459        70716     290       0
~~~

At b_x=12, h_x=0 there are no terminal multisets for either size. At h_x=1 the counts are

~~~
size  Gram    bags   matched    keys    signed    templates   blind   joint
 6      11      10      3208     706      5536         4124    1546       0
 7     193       1       104      28       128            8       0       0
~~~

## Counting stations that attain twelve

Now take the full Fano population F. Let a,b,h denote the total numbers of pairs of absolute product one, two and four; write p=binom(F,2)=a+b+h. Let k count supports at a vertex and extend b_x,h_x to the actual local counts. As in the seven-label bound, k≤7, Σk=14F, and support intersections have sizes one, two and four, respectively. Hence
~~~
Σ b_x=2b,    Σ h_x=4h,    S=Σ k(7−k)=2(a−F(F−43)−2h).
~~~
For k=0,…,7 the upper bounds B(k) on b_x are 0,0,1,3,6,10,12,12. In particular
~~~
7 B(k) ≤ 12k+2k(7−k),      14b ≤ 168F+2S,
18a+6h ≥ 11F²−347F.
~~~
Using T≥a+2h gives 18T≥11F²−347F+30h. Also keep the [previous population and inventory bounds](../2027-01-01-fano-seven-thirteen-cap45/):
~~~
F≤45,  h≤4F,  b≤14F,
T ≥ max(0,2h,F(F−43)+4h,p−14F+h),
2399T ≥ 1460913+292(p−h)−18600F−30223N.
~~~
For N=0,…,38, F=0,…,45 and 0≤h≤min(p,4F), the integer minima already imply T+12N≥381 for positive N and T≥380 at N=0. Larger N are immediate.

Suppose N=0 and T=380. Enumerate 0≤a≤380−2h and retain the preceding bounds including 0≤S≤6(693−14F). The upper bound on S follows from k≤6 whenever 7−k is positive. Seven rows remain. If n_k is the number of sites with exactly k supports, define
~~~
L=168F+2S−14b = Σ c(k) n_k + 7r,
c(k)=12k+2k(7−k)−7B(k) = 0,24,37,39,30,10,0,0,
r=Σ (B(k)−b_x) ≥ 0.
~~~
Enumerate n_1,…,n_5 using these five positive costs and require a nonnegative integral r. The value of S then fixes n_6; the total 14F fixes n_7, and the site count fixes n_0. Require all counts nonnegative integers. Only these two rows remain:
~~~
F   h    a    b    (n0,n1,n2,n3,n4,n5,n6,n7)    r    min Σh_x    4h
43  46  287  570   (3,1,0,0,0,0,64,31)          0      190      184
44  26  327  593   (0,0,0,0,0,0,77,22)          2      194      104
~~~
At least n_6+n_7−r sites have twelve two-contacts, since any such site falling short uses at least one unit of r. Each attaining site needs at least two four-contacts by the second local assertion. Both rows contradict Σh_x=4h. This proves the stated inequality.

## Reproduction

Run `python3 -IBu verify.py`, `python3 -IBu low6.py`, `python3 -IBu low7.py`, and `python3 -IB frontier.py`. The first three accept the path to the seven-light-sixteen source directory as an optional first argument; the seven-label scripts also take the path to the earlier match.cpp as an optional second argument. Defaults use the sibling directories in this repository. Python 3.10+ and GNU C++17 with 128-bit unsigned integers suffice. Each physical replay uses a fresh temporary directory. The frontier script checks only the final exact integer argument.

