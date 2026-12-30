from fractions import Fraction as F
from math import comb,ceil
def bin(n,i):return comb(n,i)if 0<=i<=n else 0
def K(n,j,w):return sum((-1)**i*bin(w,i)*bin(n-w,j-i)for i in range(j+1))
fq=lambda s: [F(x)for x in s.split()]
def cert(n,weights,cost,a,co):
 for w in weights:
  v=a[0]+a[1]*(w==0)+a[2]*(w==6)+sum(x*K(n,j,w) for j,x in enumerate(co,1))
  assert v<=cost(w),(n,w,v,cost(w))
 assert min(co)>=0
 print('PASS length',n,'weights',weights)
def small(n):return [0]+[w for w in range(8,n+1,2)if w!=10]
a=fq('87/640 -54/5 -9/4');cert(25,[0,6,8,12,14,16,18,20,22,24],lambda w:int(w==8),a,fq('33/640 17/1280 3/1280'))
for n,b,c in [(17,'-2688/53','27/53 17/106 3/106'),(18,'-896/11','20/33 7/33 1/22'),(19,'-5376/37','29/37 11/37 3/37')]:
 cert(n,small(n),lambda w:-1,[0,F(b),0],fq(c))
 assert -F(b)<2**(n-11 if n<19 else 8)
a19=fq('-223/464 -581/29 0');cert(19,small(19),lambda w:-int(w==8),a19,fq('0 1/29 7/464'))
L=[ceil(a[0]*512+a[1]+a[2]*h)for h in range(5)]
assert L==[59,57,55,53,50]and -(a19[0]*64+a19[1])<51
mu=F(19,2);variance=F(19,4)
assert (mu-9)*(19-mu)==variance and (128*(mu-9)/10).denominator!=1
print('PASS dimension-nine weight-eight lower counts',L,'one-six shortened dimension 7 impossible')

