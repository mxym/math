from fractions import Fraction as F
def abs7(x):
 c=(x.numerator*pow(x.denominator,-1,7))%7;return min(c,7-c)
for q,flags,rel,tr in [(22,[1,3,5,9],[2,1,3,3],[(22,24,26),(22,22,28),(20,22,30),(16,22,34)]),(26,[1,3,7],[3,2,0],[(22,24,26),(20,26,26),(16,26,30)])]:
 Q=F(q,4);N=18-Q
 rods=[i for i in range(1,60,2)if all(abs(Q+j*F(i,2))<=10 and abs(Q+j*F(i,2))!=9 for j in (-1,1))]
 assert rods==flags
 assert [abs7(F(i,2)/N) for i in flags]==rel
 assert [tuple(sorted([q,2*N+i,2*N-i])) for i in flags]==tr
for t,P in [(F(1,2),[F(-1,48),F(-1,48),F(5,96),F(-1,48)])]:
 assert -F(140,99)<t<F(140,99) and [(-1+t)/24,-F(1,48),F(1,24)+t/48,-t/24]==P
 assert (P[2]+F(1,48))*48==F(7,2)
t=F(2,3)
assert -F(140,99)<t<F(140,99)
P=[(1+t)/25,F(1,50),(-2+t)/50,-t/25]
assert P[2]==P[3]==-F(2,75) and P[0]==F(1,15) and (P[0]+F(2,75))*F(75,2)==F(7,2)
assert (1+F(75,2))//1==38
print('PASS: two rational sphere kernels, seven exhaustive half-products and axis classes; 38 bound')
