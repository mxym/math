# Active slots of five-mark rows: at most 19 contacts at energy 76

**Theorem.** In an even binary code of size 44, length 21 and minimum distance at least ten, let there be exactly four pairs at distance twenty. Put $K=\sum_{i<j}P_{ij}^2$ where $U^\top U=44I+2P$ and $U$ is the sign matrix with a constant positive column adjoined. Suppose $K=76$. Then, after removal of the eight paired endpoints, the remaining 36 rows $Z$ have at most **19 unordered pairs at distance twelve**. This does not rule out energy 76 or the full code.

## 1. The case of 20 contacts

Use **Two contact counts eliminated by pairing lower-degree rows**, commit dbbb44c, archive SHA-256 5c4cd3db13b8ec01771cfdaf14d82ef2042d586e4bae9bd06f13c795e8783775. Thus $E\le20$, where $E$ counts the unordered contacts at distance twelve inside $Z$. Suppose $E=20$.

Marks, arms and H-pairs are at distances fourteen, sixteen and eighteen respectively in $Z$. The $h<36$ H-endpoints constitute class $H$ and the remaining rows $W$ have counts $i,j,k,t,f$ at arm degrees zero through four. Write $T$ for cubic rows and call degree-two rows K-rows. At a row $v$ let $q_v,p_v$ denote its contact and mark degrees. At cubic $v$ let $l_v$ count arm neighbours of lower degree; $p_v\le l_v$. Let $l=\sum_T l_v$. The mark sums in $H,T,W\setminus T$ are $A,x,B$ and the contact sums $y,u,R$, respectively. Put $a=\sum_{Z}v/2$ in ordinary signs and $e=\|a\|^2$. At K-rows and cubic rows, respectively,
$$
 d_v=v\cdot a=16-4p_v-2q_v,\qquad
 d_v=10-4p_v-2q_v.
$$
By integrality, $|d_v|\le\|a\|_1\le e$. A TT root is a K-row with both arm neighbours cubic.

Run the initial, joint, projection, fixed-list and mark deficit tests of the preceding paper at $E=20$. These use $A\le4h$ and apply the TT5 threshold at $2E+e\le56$ as before. Counts after the four stages (joint and projection together) are 85,203, 83,482, 83,433 and 3,925. In all remaining tuples $i=f=0$ and $j\le1$. The arithmetic below is also in screen.py.

### 1.1. Assigning the excess above three marks

A TT root has at most five marks. By Four84, Section 2.2, commit 3101c24304c60ec369cbfba553f5e816e3ec5ddc, a TT4 root (exactly four marks) at $E=20$ has at least three contacts. A TT5 root has at least seven by the deletion argument of the preceding paper ($z\le26-E$ is impossible). Thus the total positive excess of TT roots over three is at most $\lfloor R/3\rfloor$. It is zero for $e\le4$, since then a TT4 or TT5 would have $d_v\le-6$. It is also zero for $e\le16,j=0,l=x$, by the TT5 threshold and the two saturated sides exclusion for TT4 (no leaf grandchildren).

There are $s=(j+2k-l)/2$ arms between noncubic rows. Let $n$ be the number of non-TT K-rows marked at least four times, so $n\le\min(2s,k)$. Assign each such row to one incident noncubic arm. At least $r=(n-s)_+$ arms receive two assignments. Take exactly $r$ of them; these are vertex disjoint. Put $L$ equal to the sum of their $2r$ sign rows. The minimum distance gives
$$
 \|L\|^2\le 2r(2r+20)-24r=4r(r+4),
$$
since each chosen arm has product $-11$ rather than the upper bound one. Consequently the sum of the mark degrees of these $2r$ rows is at most $8r+\lfloor\sqrt{er(r+4)}/2\rfloor$ by the product formula and Cauchy. For the other $n-2r$ use the ordinary K-row cap $c=\min(6,\lfloor(16+e)/4\rfloor)$. With $J$ the TT excess bound above, one needs
$$
 B\le 3k+j\lfloor(22+e)/4\rfloor+J+(c-3)(n-2r)+2r+\lfloor\sqrt{er(r+4)}/2\rfloor .
$$
Try every $n$ over the indicated range; this leaves 52 tuples. All have $j=0$ and $J=0$. The table gives all groups, with the complete rows in TABLE.txt.

|$h$|$k$|$t$|$e$|$l$|$x$|$B$|Rows|
|---:|---:|---:|---:|---:|---:|---:|---:|
|16|10|10|6|10|10|48|5|
|18|10|8|4|10|10|46|14|
|20|8|8|8|8|8|40|5|
|22|8|6|6|8|8|38|10|
|24|8|4|4|8|7|37|5|
|24|8|4|4|8|8|36|6|
|24|8|4|4|8|8|37|1|
|24|8|4|4|10|10|34|6|

## 2. Heavy pairs

For $e=4$ or $6$, call a K-row heavy if it has five marks. This is the maximum and such a row has $d_v\le-4$. Every heavy row is incident with a K-K arm, since $J=0$. Call the slots where $a$ is nonzero active and interpret signs relative to the sign of $a$ there. This is just notation, not a change of the even words.

**Energy four.** In the presence of a heavy row all four active slots must be unit slots and the heavy row negative on all four. As in the preceding proof, with three or more heavy rows there cannot be an arm between any two: their half-sum has product at least $4-1=3$ with the third row, but at most one by minimum distance. Thus with at least three heavy rows their count is at most $s$.

At $h=18$ the heavy count is at least $B-4k=6>s=5$, impossible. At $h=24$ at most $2s$ rows are non-TT, hence there are at least $B-3k-2s$ heavy rows. This is at least four in all cases and exceeds $s$ unless $l=x=8,B=36$. In this last case equality is required throughout: the four K-K arms are a matching, each joining one heavy to a four-mark row. Indeed all eight K-rows must be non-TT, with precisely four heavy rows and no row below four marks. We return to this case in Section 4.

**Energy six.** At $h=16,22$ there are at least $B-4k$ heavy rows: at least five and at least $s+2$ in each case. By assignment as in Section 1.1 there are two disjoint K-K arms with all four endpoints heavy, and a fifth heavy row outside them.

If the active entries have absolute values $2,1,1$, every heavy row is negative on those three slots. The arm half-sums $C,D$ each have signed support of size five, and $C\cdot D\le1$. Thus the other two slots of each must be the same two slots with opposite signs across the two half-sums. The fifth heavy row would have to oppose both half-sums on both remaining slots, as its product with either is at most one. This is impossible.

Otherwise all six active entries are units. Each heavy row is positive on at most one of them. The two endpoints of either heavy arm agree negatively on at least four active slots. They cannot agree positively on an active slot, since then they would agree on all six. If they agree negatively on five, the fifth heavy row has product at least three with their half-sum. Thus each half-sum has four negative active entries and one outside entry. Their active supports overlap in at least two slots. Since $C\cdot D\le1$, the outside entries must be at the same slot with opposite signs. The fifth heavy row contributes at least two on the active part of its product with each, hence must oppose each on that same outside slot, again impossible.

## 3. The equality case at $h=20$

Let $L$ be the sum of all eight K-rows. There are four K-K arms. Thus $\|L\|^2\le8\cdot28-24\cdot4=128$. But $L\cdot a=16k-4B-2R=-32$, as $R=0$ by the screen. With $e=8$ we have equality in Cauchy, $L=-4a$.

For a cubic $v$, there are no contacts to K-rows. Write $p'_v$ for its marks to them. Then
$$
 -4d_v=v\cdot L=8-12l_v-8p'_v.
$$
Since $d_v$ is even, $l_v$ is even. Some $l_v\ge2$ since $l=8$. But then $d_v=-2+3l_v+2p'_v\ge4$ whereas $p_v=l_v$ by $x=l$, giving $d_v\le2$.

## 4. Two small cut inequalities and opposite orientations at $h=24$

Use the last case of energy four in Section 2. Each K-K arm extends uniquely to a three-edge chain between cubics. At the four unit slots its heavy endpoint is always negative and its other endpoint, with four marks, is negative in at least two slots. In either of these common negative slots both cubic ends must be positive: along any arm graph the equal-sign edges in a column form a matching (the agreement blocks at a row are disjoint). Thus every cubic row with a K-neighbour has $d_v\ge0$, and hence $l_v=p_v\le2$. As $l=8$, all four cubics have $l_v=2$; their two remaining internal arms form a matching, say 01 and 23.

Each three-edge chain goes from $\{0,1\}$ to $\{2,3\}$ by the girth bound of six (no loop or chain parallel to an arm). Its multiplicities form a two-by-two matrix with all margins two, hence either every entry one, or two doubled entries up to interchanging 2 and 3.

### 4.1. A norm upper bound

For either arm graph let $D_{ij}$ be 16 on an arm and 10 otherwise. File cuts.py gives integer coefficients $w_{ij}$ and $r_0$ with $w_{ij}\ge0$ on nonarms, verified to satisfy
$$
 \sum_{i<j}(2-w_{ij})[b_i\ne b_j]\ge r_0,\qquad
 21r_0-\sum_{i<j}(2-w_{ij})D_{ij}=16
$$
for every allowed column $b$ of the twelve rows of $W$. The program checks all columns up to complement satisfying the matching condition (50 and 72 respectively). The weights are generated by permutations solely for convenience and rechecked on all pairs and columns. Summing over 21 columns gives
$$
 2\sum_{i<j}(\operatorname{dist}(i,j)-D_{ij})\ge16,
$$
since distance is fixed on arms and at least ten elsewhere. Therefore $S=\sum_W v$ satisfies
$$
 \|S\|^2\le12\cdot32-24\cdot14-4\cdot8=16.
$$

### 4.2. Active columns

Now $S\cdot a=10t-4x-2u+16k-4B-2R=-8-2(u+R)$. By Cauchy $u=R=0$ and $S=-2a$. Each of the four active columns thus has exactly five positive entries in $W$ relative to $a$. Every cubic row has $d_v=2$, hence is positive on three active slots. No active column can have four positive cubics: the two internal arms would force all K-neighbours negative, giving only four positives, not five. Thus every active column has exactly three positive cubics and two positive K-rows.

Each cubic is negative in exactly one active column. In that column each of its two incident chains has a positive four-mark K-row: otherwise its two K-rows would both be negative, forcing the cubic positive as above. At the other end of either chain the cubic and its cubic mate are both positive. Thus the K-row adjacent to that other end must be negative. The four-mark K-row on the chain must consequently be the one adjacent to the negative cubic. Applying this at the opposite end in its own negative column requires the same four-mark row to be at the opposite end of the chain. This is impossible, finishing the proof.

## Replay

Run **sh replay.sh** with Python 3.10+, sha256sum and cmp. Both the profile list and the two certificates are computed and compared with the included outputs. All tests here are integer tests.
