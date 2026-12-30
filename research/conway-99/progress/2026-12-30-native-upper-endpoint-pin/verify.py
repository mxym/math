from fractions import Fraction as F
from math import comb
P=lambda x:(x+2)**2*(x+6)
assert 18//4+1==5
s=12;q,r=divmod(5*s,19)
assert q==3 and r==3 and (19-r)*comb(q,2)+r*comb(q+1,2)==comb(s,2) and 13*r%5
for J in (29,30):
 assert J-5>=24 and J>4+4*(7-3)
 occ=[m for m in range(1,14)if m==4 or 14-m==4];assert occ==[4,10]
assert P(6)+128*14-10*180-24*30==40
gaps=[]
for m in range(4,30,2):
 D=174-m;gaps.append(P(F(D,29))+128*13-10*D-24*29)
assert min(gaps)>0
for e,s in ((8,3037),(10,3036)):
 q=F(36*(162-e)+60*e+25*(10-e),36*27+25*2)
 assert q==F(s,511)and P(q)>752
n=29;r=13;D=n*6
powers=[n-r-1,-6-2*r,D-36-4*r,-216-8*r]
a=[sum(comb(j,i)*2**(j-i)*powers[i] for i in range(j+1))for j in range(4)]
assert a==[15,-2,18,-68]
assert 10*D+24*n-P(6)-128*r==4
p1,p2,p3=a[1:];e1=p1;e2=(e1*p1-p2)//2;e3=(p3-e1*p2+e2*p1)//3
assert(e1,e2,e3)==(-2,-7,-6)
assert (-4)**3-e1*(-4)**2+e2*(-4)-e3==2
assert (-4)**4-e1*(-4)**3+e2*(-4)**2-e3*(-4)==-8
assert 18-F(34,9)**2<4 and 16*F(4,3)**3<64
print('PASS 3/4-pin caps 12/5, 29/30 common station excluded,',len(gaps),'mean bounds plus two quotient and one regular-spectrum check')
