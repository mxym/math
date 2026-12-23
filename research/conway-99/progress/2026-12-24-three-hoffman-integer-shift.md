# Shifting between three physical Hoffman cocliques

In a putative SRG(99,14,1,2), write $d_x=3e_x-Ae_x$, $D_B=\sum_{x\in B}d_x$. Use coordinate dot products; an integer field of charge $q$ has $Av=-4v-2q\mathbf1$ and sum $-11q$. For every 22-coclique $C$, a vertex outside $C$ has exactly four neighbors in $C$. Thus $1_C$ has charge $-2$. No rank, phase, or missing-shell hypothesis is used below.

Let $C_0,C_1,C_2$ be actual 22-cocliques. For distinct $i,j,k$ put $J=C_0\cap C_1\cap C_2$, $B_i=(C_j\cap C_k)\setminus C_i$, $b_i=|B_i|$, and $r_k=22-|C_i\cap C_j|$. The sets $B_i,B_j,J$ are pairwise disjoint and their union (indeed $P=J\cup B_0\cup B_1\cup B_2$) is independent: each pair belongs to a common coclique. For every integer $n$ the actual integer field
$$
 V_{ij}(n)=D_{B_i}-D_{B_j}+n(1_{C_i}-1_{C_j})
$$
has charge $\delta=b_i-b_j$ and
$$
 \|V_{ij}(n)\|^2=2r_k n^2+(21-14n)(b_i+b_j)+2\delta^2. \tag{1}
$$
Indeed the Gram matrix of the station fields on $P$ is $21I+2J_{\rm all}$, giving $21(b_i+b_j)+2\delta^2$ for the first difference. The indicator difference has squared norm $2r_k$ and charge zero. Its pairing with $d_x$ is seven times its value, which is $-1$ at $B_i$ and $+1$ at $B_j$. This gives the cross term in (1). This is a genuine field, not a 3-point relaxation. When $n=3$ it vanishes on all of $P$: $D_{B_i}(x)+3\mathbf1_{C_i}(x)=3$ there, for every $i$. As a numerical check, $b_i=22-r_i-|J|$; if $r_k>0$, even real Gram positivity implies $49(b_i+b_j)^2\le42r_k(b_i+b_j)+4r_k\delta^2$. An integer value of $n$ may give a stronger integral short-shell restriction; a zero norm is not excluded unless one separately knows the resulting field is nonzero.

**Distance $(11,12,12)$.** Number so that $r_0=11$ and $r_1=r_2=12$. Formula (1) at $n=3$ with $(i,j)=(0,1)$ gives $42|J|-223\ge0$, hence $|J|\ge6$. At equality $b=(5,4,4)$; $P$ is a 19-coclique. With $Y_i=D_{B_i}+3\mathbf1_{C_i}$, put $y_i=Y_0-Y_i$ for $i=1,2$. Then each $y_i$ has charge one, squared norm 29; $y_1-y_2$ has charge zero, squared norm 30; $y_1\cdot y_2=14$. All vanish on $P$. This applies in particular to the surviving all-018 two-return 335 configuration, but is not its exclusion.

Here each of the two 129 fields and the 030 field takes only $0,\pm1,\pm2$, with at most one double of either sign. For the entry bound translate toward zero by one station and use the neutral minimum 14 (nonzero), charge-one minimum 21 and the coordinate-sum lower bounds. In more detail, any entry of absolute value at least three in 129 gives a translated charge zero norm at most $29+23-2(21+2)=6$ (zero would mean the original is a norm-23 station), or charge two norm at most $29+23+2(-21+2)=14$. For 030 the corresponding norm of charge one is at most 11. If a 129 has two positive doubles, subtracting the two stations gives charge $-1$ of norm at most $29+50-64=15$; two negative doubles give charge three of norm at most $29+50-48=31$. In 030 two same-sign doubles yield absolute charge two of norm 24 (nonadjacent) or 10 (adjacent); raw charge two norm 24 is unconditionally excluded (`research/conway-99/unpublished-neighbor-sieve/affine-witness.md`, charge-two obstruction). The two opposite doubles of a 129, if both occur, must be adjacent: in the nonadjacent case shift by $-d_x+d_y$ to obtain charge one norm $29+42-56=15$.

**Two forced exterior signatures.** For a site $x\notin C_0\cup C_1\cup C_2$ set $s=|N(x)\cap J|$, $n_j=|N(x)\cap B_j|$. Then $y_i(x)=n_i-n_0$, $s+n_0\in\{2,3\}$, and $s+n_1+n_2\le4$. To see the middle assertion without referring to a classification: for the exchange of $C_1,C_2$, put $S=C_1\setminus C_2$, $R=C_2\setminus C_1$, both size 11. Each opposite-shore vertex has four $S$-neighbors and each $S$-vertex has ten neighbors outside both cocliques. For the 66 outside sites let $h=|N(x)\cap S|$, then $\sum h=110$, $\sum\binom h2=2\binom{11}2-11\binom42=44$, so $\sum (h-1)(h-2)/2=0$. Thus $h=1,2$, and $s+n_0=4-h$. The final inequality uses the four neighbors in $C_0$.
- If $y_i(x)=2$, then $s+n_i=4$, $s+n_0=2$, $n_j=0$ for $j\ne0,i$. Now $|n_i-n_j|\le2$ by the 030 entry bound, so $s=2,n_i=2,n_0=n_j=0$, in particular $y_j(x)=0$.
- If $y_1(x)=y_2(x)=1$, then $s=2,n_0=0,n_1=n_2=1$. Indeed $s+2n_0+2\le4$ and $s+n_0\ge2$.
Thus in both situations exactly four neighbors are in $P$, including two in the common six; the site has no neighbor in $C_0\setminus(C_1\cup C_2)$.

To identify the common positive four: $A_0=C_0\setminus(C_1\cup C_2)$ has eight sites. Each has $n_0=2,3$ by the same distance-11 count, and $n_1=n_2=0$. All 20 edges from $B_0$ into $A_0$ are counted (every $B_0$-site sees four sites in $C_0$, none in $P$). So four sites have $n_0=2$ and $y_1=y_2=1$; the other four have value zero. These four are independent. No unit status for either 129 is claimed.

