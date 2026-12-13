# The 22-endpoint boundary: eight cubics with six external arms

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

**Proposition.** At $e=6$, if $(i,j,k,t,f)=(0,0,6,8,0)$ then $l>6$. This does not exclude the higher values of $l$, other profiles, or $e=6$ in general.

If $l<6$, the evenness of $12-l$ gives $l\le4$ and $\|S\|^2\le-64+48<0$. Suppose $l=6$. Then $\|S\|^2\le8$. Each coordinate of $S$ is even (eight sign rows), so $\|S\|_1\le4$.

Pick any K-row $w$ and write $s$ for its number of cubic neighbours. Its product with $S$ is
$$
 w\cdot S=8-12s-8p_T(w)-4q_T(w),
$$
where the last two counts refer only to its marks and contacts into $T$. As $w\cdot S\ge-4$, every $s\le1$. Their sum is six and there are exactly six K-rows. Thus **all six** have $s=1$, no mark or contact with $T$, and $w\cdot S=-4$.

This implies $\|S\|_1=4$; by even entries and $\|S\|^2\le8$, exactly two coordinates are nonzero, both of absolute value two. In particular $\|S\|^2=8$ and $c=0$. Every K-row has signs opposite to $S$ at **both** of these same two positions.

We have $x\le l=6$ and $u\le25+c=25$, so $S\cdot a\ge80-24-50=6$. It is even and its square is at most $8\cdot6=48$, so it is exactly six. The two entries of $a$ at the nonzero positions of $S$, read relative to the signs of $S$, sum to three. Their squares sum to at most six, so they are $2,1$ in some order. The remaining norm budget of $a$ is exactly one, so there is exactly one further nonzero coordinate of $a$, a signed unit.

Each of the six K-rows consequently has product $-3\pm1$ with $a$. There are no internal $T$ contacts and no $T$-to-K contacts, so all contacts incident to $T$ count once; equality $S\cdot a=6$ above forces $u=25$. Thus no contact is incident to **any** K-row. On every such row $d_w=16-4p_w$ is divisible by four. It must be $-4$, not $-2$, forcing all six K-rows opposite to $a$ on that **same third coordinate** as well.

Their squared sum norm is at least $3\cdot6^2=108$. But there are $(12-l)/2=3$ arms among them, so it is at most $6(20+6)-24\cdot3=84$. This contradiction proves the proposition.

An optional **sh replay.sh** checks the integer bounds in Python 3.10+ with assertions enabled. No earlier proof is rerun.

Reproduction archive: `binary-a21-k68-22-ends-six-external-arms-20261213.zip`, SHA-256 `053a1a98c8f9f327cd16aaf81a44e08c3822ef30f5b2af37fe23f802c10473ea`.
