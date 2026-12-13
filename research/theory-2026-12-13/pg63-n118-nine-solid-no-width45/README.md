# Nine-point solids cannot occur inside width 45

Author: Zhang, Yongxian.

## Statements

1. For any 118-cap in PG(6,3), every hyperplane of width at least 45 is free of nine-point solids. Here width means the number of cap points. No ambient maximum-width restriction is required for this statement.
2. Suppose in addition the ambient maximum hyperplane width is ≤46. Then there is a nine-point solid, and **every** such solid is in a width-44 hyperplane. Each width-44 hyperplane containing such a solid meets each projective four-space in at most 18 points. A covering list of 16 explicitly marked presentations is given in sixteen.txt. These are not 16 distinct isomorphism classes.

The result is a local obstruction and a reduction, not an exclusion of the entire 118-point case. References below are commits of mxym/math.

## Initial geometric bounds

Use the nine-point solid bound 9c7b21213266e25a8e82eb2ea91e4128d77532de and property P from 159e902e6994813f1d06b7287a688b1244bc9c62: no four-space of width at least 19 contains such a solid. In particular no four-space has more than twenty points: the local nineteen-point completion result in commoncut (add49445486c2b428dcb3683525174fd72d747e7) precludes two additions retaining the eight-point solid bound to a nineteen-point subset of a larger such four-space. This is the local deduction used in c1cca1edf560da89e161c2891263e87070e6de32.

Within a hyperplane of width h containing a marked nine-point solid J, the four four-spaces through J have widths summing to h+3·9. Each has width at most 18, so h≤45. For h=45 all four widths must be 18; for h=44 there are three 18s and one 17. Accordingly the four ray sizes outside J are (9,9,9,9) or (9,9,9,8). For the local calculation we **retain genuine 20-cuts** elsewhere. The ambient no-20 reduction will come later.

## Covering both sizes in one calculation

We use the coordinates and solid census of c9729be8fb1d93dea4840dcdbb4af959d56c1cf8. The census is repeated in verify.py. In V=F₃⁴ take J₀={(1,x,y,x²+y²)} as the nine points of the marked solid, enumerating x,y over F₃. To verify uniqueness, note first that a plane cap has size at most four: a hypothetical five-arc has no tangent by the four lines at each of its points, incompatible with partitioning five into pairs at any external point. Thus a nine-cap in a solid spans. Place a basis at the coordinate points. The census checks all possible additions of five points avoiding secants and collinear triples. All 144 sets equal images of J₀ through ordered independent four-tuples and the eight relative sign choices. The 288 linear stabilizer maps of the native enumeration are checked to be distinct bijections preserving ±J₀. For v=(x,y) their formula is

    (w,v,r) ↦ ε(w,Mv+w t,q r+2tᵀMv+w tᵀt),   MᵀM=qI, q=±1, ε=±1.

The group is exhausted: the independent census counts 144 maps up to overall sign taking J₀ to a fixed normalized set. Such maps are recovered from the preimages of the coordinate rays and the relative signs.

Choose quotient representatives e,f,e+f,e−f for the four rays, with affine labels A,B,C,D in V. The first three have size nine; D has size eight or nine. As PGL₂(3) induces every permutation of the four rays, choose the first three in increasing order of their single-bank orbit indices. Signs on the ray representatives do not affect the single-bank index. Labels are indexed by 27w+9x+3y+r.

* Within each bank forbid differences in ±J₀ and triples summing to zero. For each projective normal p of V let m be the number of J₀ points killed by p, and f_Y(i) count Y labels of value i. Require m+f_Y(i)≤9 since that is the size of a solid. By increasing-order insertion one finds 179,712 nine-banks containing 0 before this last test. Translation minimization among shifts placing some point at 0, with the solid test, leaves 17,250 masks in 101 linear orbits.
* Choose A to be the first orbit's representative, meaning the representative of the smallest of the three chosen indices. Independent shears of e and f translate A and B. Place B at its minimum under translations and the linear stabilizer of A up to translation, restoring A if needed. C and D are not subsequently minimized, so no induced change of the remaining labels is lost. This gives 532,143 prefix pairs.
* C avoids A+B and D avoids A−B. For each eligible normalized C₀ enumerate all shifts putting it in the pool by intersecting the pool translated by −c for every c∈C₀. For each c in the shifted C prohibit d in D if −c−d∈A or d−c∈B. These are exactly cross-ray line conflicts. For each shared prefix use **separate** increasing-order D searches for sizes eight and nine. The preliminary greedy bound only requires room for eight, so it cannot reject a nine. Each greedy part intersects forbidden-difference neighborhoods of its already chosen members; at most one member of a part can be used.
* In addition to the four four-spaces through J the other 360 have widths

      m+f_A(i)+f_B(j)+f_C(i+j)+f_D(i−j),

  one for each p and i,j∈F₃. Require at most 20; if any displayed single-bank contribution plus m equals nine, require at most 18 by P. These same upper limits apply safely to partial sums. For each width 19 or 20 and each other normal whose restriction to V is independent of its own, sum the four widths on their dual line (the other two normals are their normalized sum and difference). This is h+3s for the common solid size s, so reject sums ≥h+27. When restrictions are proportional the common solid lies in a four-space through J, already covered by the single-bank test.

The original executable exited zero after 171,187,587 shifted C choices. Of these 8,102 reached the partial-width checks, then 351,987 complete D leaves were examined across both sizes and 83,337 passed the first width checks. The surviving marked presentations are:

| h | Maximum four-space width ≤18 | Maximum 19 | Maximum 20 |
|---|---:|---:|---:|
| 44 | 16 | 21,311 | 30,242 |
| 45 | 0 | 0 | 0 |

This excludes width 45 under the initial hypotheses. The file direct.cpp does not use the enumeration's mask tests. It reconstructs **all 51,569** surviving point sets from scratch in six coordinates, checks every secant, every four-space width, and every one of the 121 solids of each actual high four-space against the eight bound. These are 280,834 high incidences, of which 40,024 are of width 20, with multiplicities across presentations. For a fixed normal it uses projective second normals vanishing at the first normal's pivot, a complete system modulo its span. Thus an actual 20-cut is checked on all its solids, not just the initially marked J. These tests verify the positives; coverage for the negative result comes from the preceding enumeration.

## Applying the 46 upper limit

Now assume the ambient maximum width is at most 46. By 214d7cec3210e05c0e0932c12b3f656564011760 there is a nine-point solid. Property P holds. We have just proved the internal solid bound for all widths ≥45, so cda3c9acc690f7497e090f2ac5d1fc4cdfeef8d2 now excludes all remaining 20-cuts. By b152b2a70f5cc4c29b11ef2f01eca21f2632c840 every nine-point solid belongs to a 44- or 45-section. The latter is impossible.

If a marked 44-section had a 19-cut, use the six 19-pencil spectra of c1cca1edf560da89e161c2891263e87070e6de32 (its assumptions P, h≤46 and absence of nine-solids in widths ≥45 have now all been supplied). The two possible spectra containing 44 are (46,44,43,42) and (45,44,43,43). Both are impossible with the width-44 member marked, by 82d1201c486d95b6236bc93b62f2fc474d8be54f, since the 46 or 45 companion is internally free of nine-solids, and there is no 20-cut. Thus the marked member has four-space maximum ≤18, giving the stated covering list.

## Verification

Use Python 3 with assertions enabled and GNU C++17 supporting 128-bit unsigned integers and POPCNT. In the extracted directory:

    python3 -B -S verify.py
    python3 -B -S verify.py --full

The short command checks the file hashes, exit receipt and solid census. The full command additionally recovers the entire 5,989,243-byte catalogue and checks its digest and the complete 101-prefix record, re-extracts the sixteen entries verbatim, then runs the independent six-coordinate check on the catalogue. The original complete search used about 42 CPU seconds on one core. Nonzero prefix limits are diagnostic only.

Each OK line lists the prefix index, h, total number of high cuts, number of 20-cuts, then the four banks. R lines give the index, stabilizer size, prefix count, cumulative size-44 outputs, cumulative shifted placements, prefixes reaching the partial-width test, leaves, leaves reaching the dual-line test and, for 44 then 45, counts with no high cut, all surviving entries, and entries with a 20-cut. END omits the first four columns of R and adds the total prefix count before the cumulative counts.
