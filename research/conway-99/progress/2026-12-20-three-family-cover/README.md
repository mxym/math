# Three families cover every graph and every maximal extension

Zhang, Yongxian · 20 December 2026

**Theorem.** Every SRG$(99,14,1,2)$ must admit at least one of the following three vectors $b$, with all other coordinates zero. Here $A$ is the adjacency matrix.

| Code | Entries $+1$ | Entries $-1$ | Required equation |
|---|---:|---:|---|
| 018 | 9 | 9 | $Ab=-4b$ |
| 026 | 13 | 13 | $Ab=-4b$ |
| 337 | 2 | 35 | $Ab=-4b-6\mathbf1$ |

This strengthens the [rank-38 three-family theorem](../../unpublished-neighbor-sieve/shared-norm-18/norm18-rank38-three-family.md) to **all ranks**, even separately inside each maximal determinant-49 extension. All three types have only unit entries on their support. In particular the second type excludes raw norm-26 fields having a doubled coordinate. No prior exclusion of a norm-16 deck or hypothesis on automorphisms is needed.

Thus one way to finish the graph problem is to rule out just these three kinds of marked graphs. They need not be disjoint cases. This result establishes coverage and leaves the individual existence questions open.

## Quantitative version

For each row below count actual eligible signed-unit vectors, with both orientations for neutral types and only the displayed charge otherwise. A code $100a+t$ means $Ab=-4b-2a\mathbf1$ with $t$ nonzero entries. Use the following disjoint groups.

* $X$ counts 018, 026, 337.
* $Y$ counts 016, 024, 125, 228, as in the [affine witness](../../unpublished-neighbor-sieve/affine-witness.md).
* $Z$ counts 020, 121, 127, 230.

The bounds hold for **every** choice of extension. In particular the same bounds apply to whole-graph counts, with an absence in the left column understood graph-wide.

| Absent among eligible vectors | $X$ at least | $Y$ at least | $X+Y$ at least | $Z$ at least |
|---|---:|---:|---:|---:|
| No hypothesis | 2 | 50 | 164 | 0 |
| 016 | 98 | 392 | 662 | 0 |
| 016 and 018 | 940 | 392 | 1,579 | 42 |

For example, a graph avoiding both short neutral types 016 and 018 must contain at least 940 vectors of the last two types in the theorem alone. The joint lower bound then requires at least 1,579 vectors from five specified types, and the third group is also compulsory.

For the stronger whole-graph version multiply each table entry by $p/8$ and round up, where $p=7^{(44-r)/2}+1$ and $r$ is the Seidel rank modulo seven. Indeed each counted type has nonzero quadratic value at seven. A fixed vector is eligible in a fraction $8/p$ of the extensions by the [finite-space averaging formula](../../unpublished-neighbor-sieve/short-shell-moments.md). Averages of the per-extension inequalities therefore give these bounds. For $r=42$ this multiplier is one.

## The inputs in a fixed extension

Fix a maximal totally isotropic subgroup $H$ at seven as in the [marked lattice construction](../../maximal-marked-lattice/README.md). Eligibility means that the seven-component belongs to $H^\perp$. The quotient $H^\perp/H$ is an anisotropic plane. For an arbitrary integral label set $a$ by the equation above and $t=b^\top b$. Its sum is $-11a$. Write $x_{at}$ for the folded population, i.e. the eligible count divided by eight when $9t-11a^2$ is nonzero modulo seven, with divisor one otherwise. Use the [four unit corrections](../../unpublished-neighbor-sieve/short-shell-moments.md#when-the-nonzero-labels-must-all-be-signed-units) on 125, 127 and 026. Specifically subtract $8x_{016}$, $9x_{018}+2x_{226}$ and $8x_{121}$ respectively from their raw entries. The corrections preserve eligibility by the zero-class site translations. On all three groups this gives the signed-unit population divided by eight. Other coordinates below are raw.

In this notation $x_{000}=1$. The following four forms are nonnegative.

$$
\begin{aligned}
 S&=x_{123}-99-7x_{014},\\
 E&=x_{339}-231-22x_{222}-S,\\
 R&=4-x_{014},\\
 L&=x_{127}-x_{016}.
\end{aligned}
$$

* The [ordinary, coclique and extra marks](../../unpublished-neighbor-sieve/shared-norm-18/coclique-sidon-cut.md) give $S,E\ge0$ in the same extension. In particular each extra signed-unit 123 field yields a separate 339 field by shifting at the ends of an edge in its negative set.
* Eligible 014 vectors have zero residual class by anisotropy. Distinct lines are orthogonal by the [Fano overlap bound](../../../../conway99/2026-12-20-norm14-fano-overlap-four.md) since their products vanish modulo seven. [Three orthogonal Fano lines cannot coexist](../../unpublished-neighbor-sieve/README.md#three-orthogonal-fano-configurations-cannot-coexist).
* To check $L$ **locally**, use the [injective switch](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127). For $f=1_P-1_N$ of type 016 its output $b=A1_P-3\,1_N-\mathbf1$ is of type 127. Put $d_i=(3I-A)e_i$ and $u_i=d_i+\mathbf1/9$ in centered graph coordinates. Then
$$
 b+\mathbf1/9=3f-\sum_{i\in P}u_i.
$$
  Every $u_i$ has zero seven-component, as $3u_i$ is an original mark. Consequently an eligible input gives an eligible output. Both populations use divisor eight.

Finally let $K(a,t,i)$ be the raw folded population at site value $i$, averaged over the 99 sites. Put
$$
 D=99\bigl(K(-4,44,2)+K(-2,34,-1)\bigr)\ge0 .
$$
The negatives indicate actual negated charge, with coordinates negated as well. The first term even vanishes since the sum and squared norm are both 44.

## The three-family identity

In the [single-site harmonic system](../../unpublished-neighbor-sieve/shared-norm-18/site-degree-ten.md), retaining all unit populations, the following equality holds.

$$
\begin{aligned}
 2759184x_{018}+142056x_{026}+309680x_{337}
   &= 204390 +337368x_{020}+62664x_{024}+209904x_{125}\\
   &\quad+885906x_{222}+19776x_{232}+370536x_{333}\\
   &\quad+213048x_{335}+20511x_{446}\\
   &\quad+22611E+45024L+19980R+2432D .
\end{aligned}
$$

Every term on the right is nonnegative and the constant is positive. This proves the cover. If 018 occurs it contributes at least two by sign reversal. Otherwise $309680X\ge8\cdot204390$ gives $X\ge6$.

To see which site information enters, the specified sum of frequencies satisfies
$$
\begin{aligned}
D={}&696x_{018}+288x_{020}+42x_{026}+576x_{121}+42x_{127}+174x_{226}\\
 &+168x_{230}+34x_{337}-8988-1554x_{016}-78x_{024}-126x_{125}\\
 &-414x_{228}-252x_{014}-156x_{022}.
\end{aligned}
$$
This is one additional nonnegative expression in scalar populations. One can check the three-family equality after this substitution using the scalar rows alone.

## When short neutral fields are missing

Put $a=X/8$ and $b=Y/8$ in this section. The [exact verifier](verify.py) supplies nonnegative decompositions for each of these inequalities, in the same units.

$$
\begin{aligned}
16x_{016}+x_{024}+2x_{125}+x_{228}&\ge98,\\
33764(a+b)&\ge691810,\\
272x_{018}+13x_{026}+34x_{337}+210x_{016}&\ge3313,\\
3958(a+b-x_{016})+35876x_{016}&\ge327446,\\
48x_{026}+88x_{337}+692x_{016}+960x_{018}&\ge10332,\\
1584(a+b-x_{016}-x_{018})+28032x_{016}+16464x_{018}&\ge312642,\\
18x_{018}+9x_{020}+12x_{121}+2x_{127}+4x_{230}&\ge63+68x_{016}.
\end{aligned}
$$

In the first line $Y=49$ cannot suffice since the number of 016 vectors is even, so at most 48 of 49 could carry coefficient 16. With 016 absent all coefficients there are at most two. In the third line, absence of 016 gives $272X\ge8\cdot3313$. In the fifth, absence of both 016 and 018 gives $88X\ge8\cdot10332$. The last line gives $Z\ge42$ whenever 018 is missing. The other three lines give the joint bounds directly.

## Exact check

Run `python3 -B verify.py` with Python 3.10+ and python-flint. The checker regenerates the [scalar equations](../../unpublished-neighbor-sieve/shared-norm-18/higher-moments.md), site translations, the first two site moments and the harmonic rows through degree ten. It checks the rank of the homogeneous system on 172 site orbits over the rationals. Adjoining the nine displayed or expanded identities leaves the rank at 155. There is no graph search, absences are imposed only after the identities are certified, and no numerical optimization is used in the proof.
