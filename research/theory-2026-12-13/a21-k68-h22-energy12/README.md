# The 22-endpoint boundary: excluding half-sum energy twelve

Take 44 even binary words of length 21 and minimum distance at least ten, with exactly four unordered pairs at distance twenty. Append a constant column of ones to the ordinary sign matrix, giving $U$; put $U^\top U=44I+2P$ and $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Assume $K=68$. Delete the eight endpoints, leaving $Z$ with $E=25$ unordered pairs at distance twelve and exactly $h=22$ endpoints of pairs at distance eighteen.

Call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. By perimeter 42, H-pairs are disjoint, no arm meets an H-endpoint, and every vertex has at most four arms (their agreement five-sets are disjoint). Write $H$ for the H-endpoints and $W$ for the fourteen other rows. All degrees and neighbours not qualified otherwise refer to arms. Write $i,j,k,t,f$ for the counts of degrees zero through four in $W$, $T$ for the $t$ cubic vertices and $L=W\setminus T$. Degree-two rows are called K-rows.

Use $a=\tfrac12\sum_Z v$ with ordinary 21-place sign rows, $e=\|a\|^2$, $d_v=v\cdot a$. Write $p_v,q_v$ for mark and contact degrees. Write $A,x,B$ for the sums of mark degrees on $H,T,L$, $u=\sum_Tq_v$, $c$ for the number of unordered contacts within $T$. At a cubic let $l_v$ count neighbours in $L$ and $l=\sum_T l_v$. By Four108 at d4bf565dc8279714fbfb5506d689b38e16950fa1 Sections 1–2, and the local full marked test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2 ($E\le30$),
$$
 b=3i+2j+k-f,\qquad e=24-3b,\qquad A+x+B=108+3b,
$$
$$
 |d_v|\le\|a\|_1\le e,\qquad
 d_v=28-6\deg(v)-8[v\in H]-4p_v-2q_v,\qquad p_v\le l_v\ (v\in T).
$$
Here $a$ is integral. The constants use $h=22$, $2E=50$ and $K=68$. For $S=\sum_T v$ we have
$$
 \|S\|^2\le t(t-16)+12l-8c,\quad
 S\cdot a=10t-4x-2u,\quad u\le25+c .
$$
Indeed a sum over $t$ rows has baseline squared norm $t(20+t)$, with each unordered arm, mark or contact reducing it by 24, 16 or 8. There are $(3t-l)/2$ internal arms. In $u$ only internal contacts are counted twice.

**Proposition.** Under these assumptions $e\ne12$. No other positive value of $e$ is excluded by this proposition.

## 1. The short profiles

Assume $e=12$, so $b=4$ and $A+x+B=120$. Every degree-four vertex is the centre of an isolated four-arm star (Four108 Section 1), so $j\ge4f$ and $4=b\ge7f$. Thus $f=0$. We have $k=4-3i-2j$, $t=10+2i+j$ and $l\le j+2k=8-6i-3j$, with $j+2k-l$ even. The possibilities other than $i=j=0,l=8$ satisfy:

| $(i,j,k,t)$ | $l$ at most | $\|S\|^2$ at most |
|---|---:|---:|
| $(0,0,4,10)$ | 6 | $12-8c$ |
| $(0,1,2,11)$ | 5 | $5-8c$ |
| $(0,2,0,12)$ | 2 | $-24-8c$ |
| $(1,0,1,12)$ | 2 | $-24-8c$ |

The last two rows are impossible. In the first two, $c\le1$, hence $S\cdot a\ge100-24-2(25+1)=24$, contradicting Cauchy since $e\|S\|^2\le12^2$.

## 2. All four K-rows join two cubics

We are left with $t=10,k=4,l=8$, using all K-row incidences on cubics. Let $M,C$ count marks and contacts inside $H$, and $V=\tfrac12\sum_H v$. Then $M\ge A-60$ by subtracting the mark degree off $H$ from $A$ and dividing by two. Also
$$
 \|V\|^2=143-4M-2C .
$$
This follows directly from $22(22+20)/4=231$ minus eight for each of the eleven H-pairs, then the indicated mark and contact terms. Consequently $M\le35$ and $A\le95$.

A K-row with both neighbours cubic (a TT root) has at most five marks by Four108 Section 3.2. At a five-mark TT root, 17dc727c78f5dce3092c7f088fc5aa443bf1f39e gives $E+q_v\ge29$, so $q_v\ge4$. On the other hand,
$$
 -12\le d_v=16-4\cdot5-2q_v=-4-2q_v .
$$
Thus $q_v=4$ and $d_v=-12$. Equality in $|v\cdot a|\le\|a\|_1\le\|a\|^2=12$ means **exactly twelve** coordinates of $a$ are units in absolute value, all others zero, and $v$ is opposite to $a$ on all twelve. Two five-mark roots would agree in at least twelve places, contrary to minimum distance ten in length 21. Therefore $B\le5+3\cdot4=17$.

Now $120=A+x+B\le95+8+17=120$. Equality gives $x=l=8$, so every cubic has $p_v=l_v$ since these inequalities hold individually. Three TT roots must have exactly four marks. This violates the local four-mark root lemma at eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 1 and its inputs: both cubic neighbours would be saturated, with all four further neighbours of degree two or three. The required distinctness follows from no triangle and no square through a cubic: the diagonals of an arm square are sibling pairs at distance ten, so its four sign rows sum to zero by squared norm; each exterior row would have total defect $(d-10)/2$ of one to the square and thus have no arm into it. This contradiction proves the proposition.

The proof is analytic. An optional **sh replay.sh** checks the elementary integer inequalities in Python 3.10+ with assertions enabled, not the cited earlier results.

Reproduction archive: `binary-a21-k68-22-ends-energy12-20261213.zip`, SHA-256 `2eaf49a617cef7f264531886ff9fa93fb07221ffecf19d3a1b83915e3f5d4ca3`.
