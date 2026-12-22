# A fixed polynomial certificate for the disk inequality

This is an alternative to the adaptive interval calculation in [Section 4 of the two-amplitude proof](upper-disk.md#4-三个标量参数的闭区间检验). It uses three polynomials and eight fixed boxes in total. All coefficients are computed exactly. The [short Python replay](upper-coefficients-check.py) only needs the standard library. The matrix estimates and the separate two-row allocation certificate remain prerequisites.

## 1. Normalization and three combinations

Use the notation of [the disk argument](upper-disk.md). For clarity,
$$
 \begin{gathered}
 q^2+p^2=1,\quad 0.3276\le p^2\le1/2,\quad p,q>0,\quad
 m=q/2,\quad n=p/2,\\
 a=1/2-h,\quad 0\le h,\quad m\le P\le a,\quad
 b=P^2/a,\quad t=1-a-b,\quad Q^2=at,\\
 \Delta=P^2-m^2+h^2=n^2-Q^2,\quad U=(\Delta-p^2h^2)/a,\\
 B=\Delta/n-(P-m),\qquad g_0=B/(m+t+B),\\
 X=1/q-1-2h-U/q^2,\qquad Y=1/p-1-2h+U/p^2,\\
 c_x=(1-q)^2/(2q),\qquad c_y=(1-p)^2/(2p).
 \end{gathered}
$$
Assume $w=h+P-m>0$. Here $Y>0$, since $2h\le1-q$ and $1/p-2+q>0$. Replace $L_0=\Delta Q/((n+Q)a)$ in the earlier inequalities by the smaller quantity
$$
 L=\frac{\Delta}{a}\frac{2Q^2}{n^2+3Q^2}.
$$
This follows from $z/(1+z)\ge2z^2/(1+3z^2)$ for $z=Q/n$, by $z(1-z)^2\ge0$. Define
$$
 \begin{aligned}
 f&=[\Delta(m-Q^2/P)-n(P-m)(m+t)]/w,\\
 g&=U/2+L-c_y h-p^2 Y q^2/[2(1+p^2)],\\
 j(c)&=[XYh+(X-Y)U/2+Y(b-t)g_0+XL-hc]/w .
 \end{aligned} \tag{1}
$$
The necessary inequalities (5), (9) of the disk argument say $f\le0,\ g\le0$. If $X>0$, its (10) also requires $j(\max\{Yc_x,Xc_y\})\le0$.

Put
$$
 x=\frac p{1+q},\qquad u=\frac{2w}{1-q},\qquad v=\frac h w.
$$
We have $31/100\le x\le83/200$ and $0\le u,v\le1$. The upper bound on $u$ uses $P\le a$. In these parameters all three of the following expressions are strictly positive:
$$
 \begin{aligned}
 &X+\tfrac74 f+\tfrac58 g,\\
 &j(c)+64(83/200-x)u f+36(x-31/100)u g,\qquad
                 c=Yc_x,\ Xc_y .
 \end{aligned} \tag{2}
$$
This will give the contradiction. The first expression forces $X>0$ and the other two force both choices of $j$ to be positive.

## 2. Clearing the denominators

We give all expressions used in the coefficient calculation so that it can be reproduced independently. Write
$$
 \begin{gathered}
 k=1+x^2,\quad l=1-x^2,\quad q=l/k,\quad p=2x/k,\\
 A=k/2-x^2 uv,\qquad T=l/2+x^2u(1-v),\\
 D=(1-v)(T+l/2)+x^2uv^2,\qquad z=1-uD,\quad S=x^2 z,\\
 N=k^2D-4x^4uv^2,\quad B_0=D-x(1-v),\\
 E=Al/2+S+xuAB_0,\qquad r=1+3z,\quad M=k^2+4x^2 .
 \end{gathered}
$$
In the original domain
$$
 a=A/k,\quad P=T/k,\quad Q^2=S/k^2,\quad
 E=Ak(m+t+B),\quad U/w=N/(Ak^2),\quad L/w=2Dz/(Ar).
$$
In particular $J_0=x l^2 k^3 A T r M$ and $J_1=x A E J_0$ are positive. Multiply the first expression of (2) by $J_0$ and the other two by $J_1$. The following formulas for the resulting polynomials use
$$
 \begin{aligned}
 X_0&=2x^2lkA-2x^2uvl^2 A-x^2uN,\\
 Y_0&=(1-x)^2 kA/2-2x^3uvA+xuN/4,\\
 F&=DA(lT/2-S)-x(1-v)T(Al/2+S),\\
 G&=x^2 u M[x N r/2+2xDz k^2-(1-x)^4 k A r v/4]-2x^2 l^2Y_0 r.
 \end{aligned}
$$
Indeed $X=X_0/(l^2 k A)$, $Y=Y_0/(x k A)$, $f=F/(k^2 T A)$, $g=G/(x k^3 A r M)$. The polynomials to test are
$$
 \begin{aligned}
 P_1&=X_0 x k^2 T r M+7F x l^2 k r M/4+5G l^2 T/8,\\
 J&=X_0Y_0 x k v E r+(X_0x-Y_0l^2)N x E r/2\\
   &\qquad +Y_0(T^2-S)B_0 l^2 k^2 A r+2 X_0 D z x^2k^2 E,\\
 Z&=64(83/200-x)uF x^2 l^2 k A E r M
       +36(x-31/100)uG x l^2 A E T,\\
 P_2&=(J-2vY_0x^5 l k A E r)T M+Z,\\
 P_3&=(J-v(1-x)^4 X_0 x k A E r/4)T M+Z.
 \end{aligned}
$$
These expressions are polynomials even at $u=0$. Only positivity on the original domain is needed, and we check it on a full rectangular box.

## 3. Coefficient certificate

Let $I=[62/200,83/200]$, $B=[0,1]$. Use subscripts $0,1$ for the left and right closed halves, respectively, iterating when there are two subscripts. For example $B_{10}=[1/2,3/4]$. All entries of the table refer to the coordinates $x,u,v$ in this order.

For a polynomial of degree $n$ in one of its variables, on the interval $[a/d,b/d]$ in that variable substitute $(a+bs)/(d(1+s))$ and multiply by $d^n(1+s)^n$. Apply this to all three variables with independent new indeterminates. The coefficient matrix for a single substitution has entry in row $i$ and column $j$
$$
 d^{n-j}\sum_{\ell}\binom j\ell a^{j-\ell} b^\ell
                  \binom{n-j}{i-\ell} ,
$$
with $\ell$ ranging over the valid binomial indices. The normalized coefficients are obtained by dividing each row by $d^n\binom ni$ along each axis. The last column below gives the minimum normalized coefficient, multiplied by $10^8$ and rounded down. The integer common denominators before substitution are $128,3200,3200$ for the three polynomials.

| Polynomial | Degrees | Box | Number of coefficients | Scaled minimum |
|---|---|---|---:|---:|
| $P_1$ | $(22,6,7)$ | $I,B,B$ | 1288 | 58170 |
| $P_2$ | $(31,11,11)$ | $I,B_0,B$ | 4608 | 71212 |
| $P_2$ | $(31,11,11)$ | $I,B_1,B_0$ | 4608 | 108955 |
| $P_2$ | $(31,11,11)$ | $I_0,B_1,B_1$ | 4608 | 4617 |
| $P_2$ | $(31,11,11)$ | $I_1,B_1,B_{10}$ | 4608 | 7132 |
| $P_2$ | $(31,11,11)$ | $I_1,B_1,B_{11}$ | 4608 | 2553 |
| $P_3$ | $(31,11,11)$ | $I,B,B_0$ | 4608 | 89293 |
| $P_3$ | $(31,11,11)$ | $I,B,B_1$ | 4608 | 2544 |

All normalized coefficients are strictly positive. The polynomial is a convex combination of them at each point of its closed box by the binomial theorem. For each polynomial the listed boxes cover $I\times B\times B$. Thus (2) holds, excluding $w>0$ as asserted. Running `python3 -B upper-coefficients-check.py` verifies the table with integer and rational arithmetic. Verification of the matrix reduction and the algebra leading to the three polynomials remains separate.
