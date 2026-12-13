# Large numbers of distance-eighteen pairs at the 68/25 boundary

Let an even binary code of length 21, size 44 and minimum distance at least ten have exactly four unordered pairs at distance twenty. Append a column of ones to the sign matrix, giving $U$, and put $U^\top U=44I+2P$, $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Suppose $K=68$. Delete the eight paired endpoints, leaving 36 rows $Z$. Assume exactly $E=25$ unordered pairs in $Z$ have distance twelve. Let $h$ count the **endpoints** in $Z$ of pairs at distance eighteen.

* **Theorem 1.** Under these assumptions $h\ge28$ is impossible.
* **Theorem 2.** Under the same assumptions $h=26$ is impossible.

No smaller $h$ is excluded here. Neither the contact threshold nor the overall size bound is changed. Run **sh replay.sh** in a clean directory (Python 3.10+ with assertions enabled, sha256sum and cmp) for a short arithmetic check. The earlier results cited below are mathematical inputs, not rerun.

## 1. Identities

Use contacts, marks, arms and H-pairs for distances twelve, fourteen, sixteen and eighteen in $Z$. All distances between distinct words are even, at least ten, and at most eighteen since every distance-twenty pair was removed. Write $H$ for the H-endpoints, $W=Z\setminus H$, $w=36-h$. By perimeter at most 42 on each triangle, H-pairs are disjoint and have no incident arms; all arms are inside $W$. Thus $h$ and $w$ are even. At a vertex the sets of five agreement places of incident arms are disjoint; the other ends, called siblings, have distance ten. Let $\delta_v$ be the arm degree. Define
$$
 b=3w-\sum_{v\in W}\delta_v,\qquad
 a=\tfrac12\sum_{v\in Z}v,\qquad e=\|a\|^2,
$$
with ordinary sign vectors of length 21. Let $P_*$ be the sum of mark degrees on $Z$, $A$ that on $H$. By Four108 Section 1 (d4bf565dc8279714fbfb5506d689b38e16950fa1), before its restriction to larger column energies,
$$
 3b+h+2E+e=130-K/2,\qquad P_*=25+K/4+3b+3h.
$$
Hence $b$ is even, $3b\le46-h$ and $P_*=42+3b+3h$.

Write $S=\sum_{v\in W}v$. Its entries are even, so $\|S\|_1\le\|S\|^2/2$. With $C_W,M_W$ the numbers of unordered contacts and marks internal to $W$ and $q_W(v),p_W(v)$ their degrees,
$$
 \|S\|^2=w(w+20)-12(3w-b)-8C_W-16M_W,
$$
$$
 v\cdot S=w+20-12\delta_v-4q_W(v)-8p_W(v)\qquad(v\in W).
$$
Indeed $v\cdot v=21$, and the baseline product one for a distance-ten pair drops by four, eight or twelve at a contact, mark or arm respectively.

The arm graph has girth at least six. A triangle would violate the perimeter bound. The two diagonals of a square have distance ten, so its four signs sum to zero (squared norm $84+2(-44+2)=0$). Each of the 32 outside rows then has total distance 42 to these four, forcing one contact each, contradicting $E=25$. In a pentagon the number of agreements in each column is odd and no two consecutive edges can agree there. It must be one, giving 21 agreements instead of 25.

## 2. Theorem 1: $h=28,30,32$

| $h$ | $w$ | maximum even $b$ | minimum arms | upper bound on $\|S\|^2$ |
|---:|---:|---:|---:|---:|
| 28 | 8 | 6 | 9 | 8 |
| 30 | 6 | 4 | 7 | $-12$ |
| 32 | 4 | 4 | 4 | 0 |

At $h=28$ some row has $\delta_v\ge3$, since the degree sum is at least eighteen. Then $v\cdot S\le28-36=-8$, impossible since $|v\cdot S|\le\|S\|_1\le4$. At $h=30$ the negative bound is impossible. At $h=32$ the norm bound of zero alone is not a contradiction: rather, at least four edges on four vertices imply a cycle of length at most four.

## 3. Theorem 1: $h=34$

Two rows permit at most one arm, so $b\ge4$. The upper bound $3b\le12$ forces $b=4$: one arm and $e=0$. Thus the ordinary signs of $Z$ sum to zero.

Each of these two degree-one rows has mark degree at most five: dotting it with $a=0$ gives $0=28-6-4p_v-2q_v$ with $p_v,q_v$ its mark and contact degrees in $Z$. Therefore $A\ge P_*-10=156-10=146$.

Call a pair with $p$ marks between its endpoints an H$p$; a marked row meets only one endpoint by perimeter. Every such pair has $p\le10$ by the mark-sum argument in Section 4 below. At the present budget H10 is impossible: the four-deleted-pair exterior bound for H10 (970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2) on the empty exterior set requires $0\le E-27$. Thus among seventeen pairs at least $146-17\cdot8=10$ are H9.

Apply the **star theorem itself**, not either application, in 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa, Sections 1–3. Its assumptions are 36 even words of length 21 and minimum distance at least ten, zero sign sum, seven H9 and one further H8 or H9. There is no specified $h$. Here take any seven and an eighth H9. All H9 supports share one centre and have two fresh places each, so there are at most ten; with ten no H8 can occur. (It could neither use two fresh places nor pay seven disjoint-support contacts.) Hence $A\le10\cdot9+7\cdot7=139$, impossible.

## 4. Theorem 1: $h=36$

Now $b=0$ and $A=P_*=150>18\cdot8$. Fix an H-pair with $p\ge9$ marks, and let $g$ be its signed half-sum on its three agreement places. A marked row is opposite on those three places, since its distances to the pair are fourteen and ten. Adding $pg$ to the sum of the $p$ marked rows gives a vector zero on these places and of squared norm at most
$$
 p(p+20)-3p^2=2p(10-p).
$$
Thus $p\le10$. At $p=10$ equality is forced; at $p=9$ the other eighteen entries are odd, likewise forcing equality. Consequently all marked rows are at mutual distance ten. This argument for any H-pair did not require $h=36$.

Use the **four-deleted-pair variant** of 4a599f7f5df6cd3a9ac073f5d4664f7010cf175c Section 3, not its separate local theorem with contact independence number at most sixteen. Here is the exact interface. The anchor consists of the pair and its $p$ marked rows. Every one of those marks has its own distinct H-mate off the anchor because every row is in an H-pair. Adjoin those mates, obtaining the base of $2p+2$ rows with $c$ internal contacts. Of the $r=34-2p$ rows outside this base, remove one exterior endpoint per contact into the original anchor or between these $r$ rows. There are at most $25-c$ such contacts; contacts into the adjoined mates need not be used. Thus at least $r-(25-c)$ mutually clean rows, also clean to the original anchor, remain. Clean here means no contacts.

Four92 Section 3 (abd63f2778a88ced18a538cff535ec18a175ae85), with the **same four actual deleted pairs**, prohibits seven such rows at H9 and four at H10. Hence:
$$
 p=9:\quad 16-25+c\le6\ \Rightarrow\ c\le15,
 \qquad
 p=10:\quad 14-25+c\le3\ \Rightarrow\ c\le14 .
$$
This deduction does not treat the temporarily selected clean rows as a new code. It only bounds $c$ in the original base.

The tested bases of 4a599f7f… Sections 3–4 include **all** bases with $c\le19$; their extensions by the remaining $17-p$ H-pairs are tested at total contact budget 29. The actual cutoffs $15,14$ fit inside 19, and the actual exterior contacts, including all contacts into the base, cost at most $25-c\le29-c$. The tests on 303 and 33 anchor charts respectively have zero full extensions (933 and 27 bases pass the preliminary price test). Thus there is no such assignment. This completes Theorem 1.

## 5. Theorem 2: $h=26$

Here $w=10$ and even $b\le6$, so $W$ has at least twelve arms and
$$
 \|S\|^2\le300-24\cdot12=12,\qquad \|S\|_1\le6.
$$
Some $v$ has degree at least three since the degree sum is at least 24. For this row
$$
 -6\le-\|S\|_1\le v\cdot S\le30-12\cdot3=-6 .
$$
Thus $\|S\|_1=6$ and $\|S\|^2=12$. All inequalities in the norm cap are equalities: exactly twelve arms, $b=6$, $C_W=M_W=0$. Each nonzero entry of $S$ has absolute value two (equality in $2\|S\|_1\le\|S\|^2$), with **exactly three** such places.

Every row $u$ of $W$ now satisfies $-6\le30-12\delta_u\le6$, hence has degree two or three. The ten degrees sum to 24, giving precisely four cubics and six degree-two rows. At a cubic the product is $-6$, so it opposes $S$ at all three places. At a degree-two row it is $+6$, so it matches $S$ there.

Obstruction 1 of 40de0b258672ed3b3c1534bf02f802c50f348311, Section 2, excludes exactly this $W$. Its premises are an even 44-word length-21 code of minimum distance at least ten with exactly four distance-twenty pairs, deletion of their eight endpoints, at most 26 unordered contacts in the resulting $Z$, and $W$ (all rows without a distance-eighteen mate) consisting of four cubics and six degree-two rows. They all hold here, including $25\le26$. The obstruction has no zero-sum or small-$e$ premise; in fact here $e=46-26-18=2$. This proves Theorem 2.

Reproduction archive: `binary-a21-k68-25-contacts-at-most-twelve-h-pairs-20261213.zip`, SHA-256 `aea2ca092e881699d495d9feadbbdc7fd299e58867a6f707bca9d50154fa9c2c`.
