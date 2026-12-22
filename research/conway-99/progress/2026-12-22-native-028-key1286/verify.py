from math import comb,ceil
from fractions import Fraction as F
def beta(n,w):
 q,r=divmod(w,n)
 return n*comb(q,2)+r*q
def inputs(c,n0):
 h=9-c-n0;S=28;t=S+h;uf=72+6*h;sg=[4]*(12+c)+[6]*(16-2*c)+[8]*c
 for i in range(6*h):sg[sg.index(min(sg))]+=1
 P=sum(comb(v,2)for v in sg);ds=162-2*c
 allF=comb(t,2)-uf-ceil(F(P-(24+6*h),2));sep=ds+13*h+comb(h,2)-ceil(F(beta(28,6*h),2))
 A=912+4*c;v=max(0,8-n0);H=h*(comb(v,2)-v//2)
 blind=56*n0-comb(n0,2)
 assert 0<=h<=9 and min(allF,sep,ds)>=0
 unusable=max(A-ds,A+H-min(allF,sep))
 return 2112-blind-unusable
def count(B,de,t,c,priced=0):
 p,k={20:(95,-1462),21:(167,-2359)}[t]
 return ceil((ceil(F(p*B+4158*k,3))-(t-14)*1286*de-priced)/c)
if __name__=='__main__':
 vals=[(inputs(c,n),c,n)for c in range(5)for n in range(10-c)]
 assert max(vals)==(1286,4,0);print('key cap and maximizing (c,n0):',max(vals))
 assert max((1568+28*e)/(5-e)for e in range(4))==826
 z=[count(B,de,21,17)for B,de in [(99381,149),(99382,150),(99383,152),(99384,153)]]
 print('nonnative r<=20 at lowest B:',z)
 print('separate delta100 r<=19,20; under C335=3 remaining r<=18/unpriced19:',count(99381,100,20,F(95,7)),count(99381,100,21,17),count(99381,100,20,F(95,7),6912))
