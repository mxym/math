from fractions import Fraction as Q
r=range(4);A=[[int((i<2)!=(j<2))for j in r]for i in r];x=[1,1,-1,-1]
assert all(sum(A[i][j]*x[j]for j in r)==-2*x[i]for i in r)
z=Q(63*4,27+18)
d=14-Q(2*63,27)-z;j=4-z
assert (d,j)==(Q(56,15),Q(-8,5))and d-abs(j)>0
for c in (1,2):
 rank=43-25+c-2
 srank=43-29+c-2
 assert srank//3==4 and rank+srank//3==20+c
 print('PASS cubic components',c,'overall rank limit',rank,'singular label rank',srank,'J<=',20+c)
