# A shorter seven-cycle certificate from variable-length cylinder blocks

We construct a code in $C_7^{\boxtimes285}$ whose 285th-root rate exceeds **3.258838843069525**. This is higher than the rate $3.258838705444608832\ldots$ of [Leo Tang's explicit 680-coordinate construction](https://github.com/gomyway/c9-shannon-c7-lower-bound-certificate/tree/b5d6c2c2c981f89f5c62f3db9d26dab045464f81), using fewer than half as many coordinates. It is not a shortest-length assertion. Separately we prove the asymptotic bound
$$
\Theta(C_7)>3.258840890111856.
$$
The [preceding free-cylinder certificate](https://github.com/mxym/math/blob/a503e6937a675bfec97d746d402ed42ab84ffea7/research/euclidean-tensor-geometry/ShannonC7FreeCylinders.md) gave $3.258840558337903$. No upper bound on the unknown capacity or optimality statement is inferred.

## Finite witnesses

| Seven-cycle coordinates | Decimal digits of the code size | Strict lower endpoint for its root |
|---:|---:|---:|
|285|147|3.258838843069525|
|300|154|3.258839042091124|
|340|175|3.258839612722958|
|680|349|3.258839661343723|

For each displayed finite rate the strict upper endpoint is one unit higher in the last printed place. The table concerns particular independent sets, not the independence numbers. The 285-coordinate comparison uses exact integer-power tests for our code and Tang's published fixed code, not a comparison with a conjectured capacity.

## How to build the short codes

Let $Y$ be the induced five-coordinate subchannel separated from the two selector words $700,11554$; the two selectors are mutually separated. Use the reduced input of the [parity sidebook construction](https://github.com/mxym/math/blob/ddfb281670951fac418c3e82277d7c8e02f2c2c7/research/euclidean-tensor-geometry/ShannonC7ParitySidebooks.md), built on [Tandon's heterogeneous Gao theorem](https://arxiv.org/html/2608.30273v1) and the cited Buys–Polak–Zuiddam seven-family representation. A unit of width below is one copy of $Y$. The profile $(a,t,s,o,h,v)$ has seven family sizes $(a-t,o,v,h,t,t,t)$ in order $B,N,A,D,O,H,V$. Two distinct labels guarantee separation exactly when our table declares it: $BO,BH,BV,NA,ND,NO,NH,NV,AD,AH,DV$ and their reverses. We use no inference from missing pairs.

The finite [witness menu](shannon_c7_short_cylinder_certificate.json) specifies three ingredients.

1. **Child profiles.** A `main` row is the recorded ordinary left gadget in its named pattern. A `spine` starts with that same left gadget and the recorded neutral book. To extend, append the ordinary base as in the preceding parity construction: advance the ordinary main on this pair but take the new neutral book to be its heterogeneous auxiliary on that same pair. The two sides come from the pure parity book of the present width, except at width 2 where both use the original H-side. This is valid even for an initially swapped base factor: swapping transversal roles does not change the neutral/nonneutral split, so the ordinary left always has the pure even-parity reference. Apply the last stated base orientation only on the last append. An outside `swap` exchanges transversal names on the result. Tags `g1`, `g3`, `g5`, `g7` use the already certified *left* context, including its ordered neutral-book construction and sides; the right child is the actual tagged row, not the original sibling. The heterogeneous theorem permits any right gadget. Its six integer formulas give every entry. The verifier rebuilds these contexts from the pinned input instead of trusting numeric profile outputs.
2. **Short independent codes.** At each width 1 through 16 the witness chooses a main/auxiliary code, a product of shorter codes, or an explicitly listed pairwise-separated three-letter terminal on three tagged children. Denote its actual size by $A_d$. Thus a finite star in a child of width $d$ can be filled with $A_d$ physical words, independently of its other positions. It supplies no letter-level separation.
3. **Marked types.** On each tagged triple apply one of three literal templates. Use the earlier four-mark rule unchanged (including `N*A,N*D`). For the two- and five-mark rules, first remove $J=B\cap N$ from every family, then pool the residual $N,A,D$. In the two-mark case replace $BVD,HVD$ by $*VD$ and $NVA,NBA$ by $N*A$; in the five-mark case replace $NHA,NBA$ by $N*A$. Put in the new $A$ every pooled word separated from every $H$ word, and the remainder in $D$. In all three rules the checker verifies separation inside every family, from all marks, and across the pairs $BH,BV,AD,AH,DV$. These conditions alone suffice; the replacements do not require that the new code contain all earlier fillings.

For a type $i$ write $d_i$ for its width, $j_i$ for the number of separated marks, $b_i$ for its $B$ mass, $x_i=a_i+d'_i$ for the sum of its $A,D$ masses, and $h_i$ for each of its two equal endpoint masses $H,V$. One unmarked use gives an independent set of size $p_i=\max(b_i+h_i,x_i,a_i+h_i,d'_i+h_i)$. For two ordered types use the five separated words $BB,HA,VD,DH,AV$ to get
$$Q_{it}=b_ib_t+h_ix_t+x_ih_t.$$
This is valid for different widths and different child contexts. One separated single-use code has size $j_i+p_i$. Build filler counts $L_d$ from the $A_d$, these single-use codes, and their concatenations; every chosen value is attained.

Let $F(k)$ count a constructible free code with $k$ units left, and $U_i(k)$ one with an earlier unmarked type $i$ still to resolve. Start with $F(0)=1,U_i(0)=p_i$. A filler $d$ supplies $L_dF(k-d)$ or $L_dU_i(k-d)$. A type $t$ supplies the alternatives
$$
j_tF(k-d_t)+U_t(k-d_t),\qquad
j_tU_i(k-d_t)+Q_{it}F(k-d_t).
$$
Take the largest available integer separately for each state. The marked and unmarked branches differ in the same new, allocated block. In the pending state a new mark leaves the old pending block in its original position; an unmarked new block resolves it. Thus induction constructs actual independent sets even when the next type differs by state. A fixed locator or an optimality proof for this menu is not needed. Finally choose the $k$ active elementary blocks among $n$ in order and put either selector elsewhere. This gives the explicit integer
$$M_{5n}=\sum_{k=0}^n{n\choose k}2^{n-k}F(k).$$
Each step resolves ties by taking any one maximizing witness, never by adding incompatible codes. The menu freezes only inputs, not an asserted solution of an optimization problem.

## Separate asymptotic certificate

Use the four-mark rule with child widths **$1,16,13$**, not the previously used $7,15,12$. The first child is the base; the second and third are the outer swaps of the width-9 contexts `g3` and `g7`, respectively, with swapped P10A pure spines of widths 7 and 4 as right children (unswapped base on the final append). The marks and $B,H,V$ have no stars. Only the middle letter of the two boxes `N*A,N*D` is free; it now represents $Y^{\boxtimes16}$. Write $x$ for the ordinary $A,D$ mass and $c$ for the sum of the fixed-coordinate multiplicities of the two starred boxes. With $\lambda=\Theta(Y)$ the same disjoint-union and product proof as in the free-cylinder lemma gives
$$
(\lambda^{30}-j)^2\ge b^2+2h(x+c\lambda^{16}),\qquad \lambda^{30}\ge j.
$$
For $t_0=(3.258840558337903)^5-2$, the earlier direct lower bound on $\lambda$ applies. Integer arithmetic shows $t_0^{30}>j$ and $60t_0^{14}(t_0^{30}-j)>32hc$. The polynomial given by the left side minus the right side is therefore strictly increasing on $[t_0,\infty)$. At $t=u^5-2$ its signs are negative and positive for $u=3.258840890111856,3.258840890111857$. Since $\Theta(C_7)^5\ge2+\lambda$, the claimed strict lower bound follows. Only the threshold of this construction is bracketed from both sides.

Run `python3 verify_shannon_c7_short_cylinders.py` in this directory. The replay checks pinned inherited data, every finite terminal, the new root signs, and the length and SHA-256 of each integer code size against explicit rational-power endpoints. It uses no network, nonlinear optimizer, or floating point.
