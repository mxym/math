# Completing the $A=94$ exclusion below 25 contacts

Let $C$ be 44 even binary words of length 21, minimum distance at least ten, with exactly four unordered pairs at distance twenty. Remove the eight endpoints of those pairs, leaving $Z$. Assume that the ordinary sign rows of $Z$ sum to zero. In $Z$ call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Let $E$ be the **unordered** count of contacts in $Z$, $H$ the set of H-endpoints and $W=Z\setminus H$. Let $p_v,q_v,\deg(v)$ be the mark, contact and arm degrees. Write $A=\sum_{v\in H}p_v$ and call a pair with $b$ incident marks an H$b$.

**Theorem.** Suppose $E\le25$, $|H|=22$, and the vertices of $W$ have arm degrees given by either six cubics and eight degree-two rows, or seven cubics, six degree-two rows and one leaf. Then $A\le93$.

The only new domain needed for the theorem is $E<25$, $A=94$. This is not an exclusion of all profiles at 25 contacts, and does not change the overall code size bound. Run **sh replay.sh** with Python 3.10+, assertions enabled, sha256sum and cmp. The only input table is the unchanged COUNTS from binary-a21-zero-sum-six-nine-five-eight-20261213.zip (3a79f3acb984dcc509f5bdd56fac31bae6eb494b). Its generation and the other earlier results cited below are not rerun.

## 1. Parity and the contact threshold

Use 023457bb14f253b94d96ef0abbb739905b201c0c for $A\le94$, with equality only at six H9 and five H8, and 3a79f3ac… for exclusion of this case at $E=25$. Assume $A=94$ hereafter. We have
$$
 q_v=14-3\deg(v)-4[v\in H]-2p_v
$$
by zero sum. The arm degree sum is 34 in each profile and no H-endpoint is incident to an arm. The total mark degree is therefore $157-E$, which must be even. This excludes **24 and every even $E$**.

For every set $D$ exterior to an H9 anchor (the pair with its nine marked rows), the input in 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2 as recalled in 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4 gives
$$
 F(D)=\sum_{v\in D}(q_v-2)-\#\{\text{contacts inside }D\}\le E-23 .
$$
A cubic has $p_v\le2$ and misses at least one of the six anchors, so $q_v\le E-21$. For $E\le21$ this is impossible as $q_v=5-2p_v$ is odd and nonnegative.

Now $E=23$. Each row of $W$ has $p_v\le5$ and misses an anchor, so $q_v\le2$. In particular every cubic has two marks and one contact. A degree-two row cannot have two marks.

## 2. The nonstar case at 23

Write $M,c$ for unordered marks and contacts within $H$ and $m,c_W$ for the corresponding counts within $W$. We have total mark degree 134, hence $M-m=94-67=27$. Since the contact degree on $H$ is $6\cdot2+5\cdot4=32$, $c_W=23-32+c=c-9$. For an H-pair $i$ let $J_i$ be its three agreement positions and $g_i$ the half-sum of its sign rows. Let $o$ count positions used oddly often among the eleven supports. The identity in 3a79f3ac… Section 1 gives
$$
 o\le\left\|\sum_i g_i\right\|^2=143-4M-2c=35-4m-2c\le17 .
$$
In particular, if $c_0$ is the lower bound on $c$ used in the old table, we must have **$o+2c_0\le35$**.

A star has one common centre and all remaining places distinct. Suppose the six H9 do not form a star. The 309 FINAL lines of COUNTS cover this case: the generation in 3a79f3ac… Section 2 uses the six H9 and five H8, their incidence constraints, 36 rows and minimum distance, not the threshold 31 of the final rejection at $E=25$. In particular all terminal lists are printed before any deletion by that threshold. Each integer mask denotes a position, and its bits denote the labels using it (bits 0 through 5 for H9, 6 through 10 for H8). The lower bound $c_0$ sums 1 per disjoint pair or size-two intersection, 2 per identical support pair, and zero per size-one intersection, as justified in the previous proof.

File filter.py checks the old table checksum, recovers all eleven supports and recomputes $o,c_0$. Exactly 250 lists pass the threshold 35, split as $(c_0,o)=(13,9),(14,7),(15,5)$ with multiplicities 25, 150 and 75. For each of these 250, WITNESSES gives the 1-based FINAL line number, $c_0,o$, three H8 labels (0-based), one common position (0-based), and their three pairwise intersection sizes. The three supports contain that common position, each pair meets in **at least two** positions, yet the three are **not all identical**. This is precisely the forbidden triple of 3a79f3ac… Section 1, point 3. That obstruction uses the four contacts of each H8 and its eight marked rows, unchanged here.

## 3. The star case at 23

Now suppose the six H9 form a star. The following checks specify the changes to 3a79f3ac… Section 3.

* The cases with fewer than five centred H8 use only the H-pair contact degrees, the triple obstruction, 17 arms on 14 vertices and the centre-sign matching bound. These are all unchanged. In particular, any surviving case with a centred H8 would give a seven-support star sending at most four contacts into $W$, insufficient for ten or more opposite arms needing two apiece.
* For all five H8 centred, three disjoint petal edges would yield a nine-support star. On an arm between opposite centre signs its endpoints need at least four contacts to that star, since each untouched support contributes exactly one petal difference and $16\le1+9+\text{contacts}+2$. Each cubic has at least two opposite arms by disjointness of its incident agreement blocks. Its one contact and a neighbour's at most two give a contradiction. Thus the petal classification in Section 3.1 still leaves only a five-cycle or a triple edge with two further intersecting edges.
* On a five-cycle, differing centre signs would force at least two transitions, giving squared norm at least $13+2\cdot4=21$, still impossible. For constant centre sign let $u$ count H9 of the opposite sign. There are at most $u(11-u)$ internal marks since marks require opposite signs and are unique per such pair. Now $u(11-u)\ge M\ge27$ gives $u\ge4$ but at most **three** missing marks among these pairs. Thus some H9 still marks each of the five H8. The two endpoints chosen to send the respective marks must alternate: consecutive H8 have opposite signs at their shared petal, and each marked row must disagree there. This is impossible on a five-cycle.
* For the triple edge, select its representative, one of the other two H8, and all six H9. This eight-support star sends at most $Y=12+0+3=15$ contacts into $W$: the repeated H8 has spent all four contacts, and the other selected H8 has at least one spent. Use the charge in 023457bb… Section 1. With $d_v$ the number of contacts from $v$ to the star, truncated at three, it gives
$$
 120\le5Y+\sum_{v\in W}\big((4\deg(v)-5)d_v-\min(6,4d_v)\big).
$$
  A cubic contributes at most three since $q_v=1$, any other row at most zero since $q_v\le2$. Thus the right side is at most $75+3\cdot7=96$.

This completes the proof without any new support generation.

Reproduction archive: `binary-a21-zero-sum-six-nine-below25-20261213.zip`, SHA-256 `9554936a38f401c78cfcc3aa518e9346f4d6a24bbb284558aeea7739db43169a`.
