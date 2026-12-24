# A positive-semidefinite tilt of the genuine rank-44 price

Zhang, Yongxian. Work at rank 38 with the raw 016 and 026 shells absent. Keep exactly the actual \(a\) oriented 018s and their unordered pair counts \(e_j\) in [the rank-44 calculation](https://github.com/mxym/math/commit/7dea2dfa736d5746be014ab75288f67fe167da57), separately at every \(H\). In particular \(e_6,e_8,e_7\) average to \(E_6/1075,E_8/1075,E_7/1075\); there is no change of inventory. Nonzero \(t\) gives additional valid rows. For instance at \(t=2\),
\[
25605261a^2+103874918e_8
 \ \le\ 857870244a+270317124e_4+405471290e_6+150798186e_7 .
\]
The negative \(e_8\) coefficient before rearrangement is intentional. These are supplementary necessary inequalities, not a rank exclusion.

Write \(m=\sum k_i^2,\ z=a_La_R\) as before and define \(L=21a-3m+14e_4,\ K=z-7e_6+7e_8\). We have \(L\ge r K,\ r=140/99 <\sqrt2,\ m\ge (a^2-2z)/2\). Let \(P\) be the \(a\)-by-\(a\) matrix pulled back under the map from fields to their four sectors from the block matrix with diagonal blocks \(I_2\) and off-diagonal block \(rJ/2\); \(J\) is the signed \(2\times2\) Hadamard matrix used to define \(K\), with transpose in the opposite corner. Since \(\|J\|=\sqrt2\), this and its pullback are positive semidefinite. For the real Gram matrix \(G\),
\[
 \operatorname{tr}P=a,\quad \operatorname{tr} P^2=m+\tfrac12r^2 z,\quad
 \operatorname{tr}(GP)=L+rK .
\]
Indeed inside a sector \(P\) is all ones and the opposite sector on the same side contributes zero. The two orders of each cross pair contribute \(r\) times its Hadamard-signed Gram entry to the last expression.

Let \(\Pi\) be the orthogonal projection onto the column space of \(G\), of dimension at most 44. Then \(0\le\operatorname{tr}(\Pi P)\le a\). For \(0\le t\le18,\ \beta=(18-t)a/44\ge0\), expand \(\|G-\beta\Pi-tP\|_F^2\ge0\) and use \(\operatorname{tr}G=18a,\ G\Pi=G\). It gives
\[
 \operatorname{tr} G^2\ge (18-t)^2a^2/44+2t(L+rK)-t^2(m+\tfrac12r^2z).
\]
Use the exact trace identity \(\operatorname{tr}G^2=315a+9m+14e_4+2z+70e_6+126e_8+98e_7\). After subtraction the right-side price on \(m,z\) is \(3u, (2-rt)^2/2\) respectively, where
\[
 u=(3+t)^2/3,\qquad v=[ru-(2-rt)^2/2]/(3-r).
\]
Use any \(t\) in the stated range for which \(v\ge0\). In \(3um=3(u+v)m-3vm\), bound the first summand from above by \((u+v)(21a+14e_4-rK)\), and the other by \(-3v(a^2-2z)/2\). This cancels \(z\) exactly. The six rational coefficients in the order \(p,b,d,c,f,98\), with \(pa^2\le ba+de_4+ce_6+fe_8+98e_7\), are
\[
 p=(18-t)^2/44+3v/2,\quad b=315-42t+21(u+v),\quad
 d=14-28t+14(u+v),\quad c=70+14rt+7r(u+v),\quad f=126-14rt-7r(u+v).
\]
Thus \(t=0\) recovers the published row and \(t=1/2,1,3/2,2\) give the integer rows in the verifier. The trace proof uses the same ordinary real eigenspace and physical sectors for every parameter; it makes no independence assumption about the inventories in different rows.

## Exact arithmetic replay

```python
from fractions import Fraction as F
from math import lcm,gcd
from functools import reduce
r=F(140,99)
def gen(t):
 u=(3+t)**2/3;v=(r*u-(2-r*t)**2/2)/(3-r)
 assert v>=0 and 0<=t<18
 p=(18-t)**2/44+3*v/2;b=315-42*t+21*(u+v);d=14-28*t+14*(u+v);c=70+14*r*t+7*r*(u+v);f=126-14*r*t-7*r*(u+v)
 X=[p,b,d,c,f,F(98)];dd=lcm(*(k.denominator for k in X));Y=[int(x*dd)for x in X];g=reduce(gcd,Y)
 return [y//g for y in Y]
expected={F(0):[1170,50292,9350,14025,10153,12089],F(1,2):[286367103,10959564924,2480834664,3721247600,1104294352,2412770976],F(1):[11905245,424345284,110556072,165833480,6507304,86170392],F(3,2):[41605839,1422643068,412257384,618381680,-82210352,268085664],F(2):[25605261,857870244,270317124,405471290,-103874918,150798186]}
for t,row in expected.items():
 u=(3+t)**2/3;v=(r*u-(2-r*t)**2/2)/(3-r)
 assert (2-r*t)**2/2-r*(u+v)+3*v==0
 assert row==gen(t)
print('PASS: original and four tilted rank-44 rows, including negative e8 prices.')

```
