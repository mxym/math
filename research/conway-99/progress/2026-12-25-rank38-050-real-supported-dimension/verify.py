from itertools import product
from fractions import Fraction as F
from math import comb,ceil
def pure(d):
 def ip(v,w):return (sum(x*y for x,y in zip(v,w))+2*v[-1]*w[-1])%7
 Q=[v for v in product(range(7),repeat=d)if v[0]==3 and ip(v,v)==1]
 E=[sum(1<<j for j,y in enumerate(Q)if ip(x,y)in(3,4))for x in Q]
 best=0
 def walk(P,k):
  nonlocal best
  best=max(best,k);p=P;n=0;o=[]
  while p:
   n+=1;a=p
   while a:
    b=a&-a;i=b.bit_length()-1;p^=b;a^=b;o.append((i,n));a&=~E[i]
  for i,n in reversed(o):
   if k+n<=best:return
   walk(P&E[i],k+1);P^=1<<i
 walk((1<<len(Q))-1,0)
 return len(Q),best+1
def upperdim(e):
 n=50;M=100+4*e;t1=F(200,9);t2=F(41650+126*M,3969);tops=[]
 for n3 in range(17):
  for n2 in range(51-n3):
   n1=4*e-3*n3-2*n2;n0=50-n1-n2-n3
   if min(n0,n1)<0:continue
   var=sum(v*(1+2*i)**2 for i,v in enumerate((n0,n1,n2,n3)))
   trimin=(n2+3*n3+2)//3
   t3=(27*n+18*M-6*trimin+F(var,3)+F(n,27)*(3*n-2*M)+F(n**3,729))/343
   assert t1+t3>2*t2
   tops.append((t1*t3-t2*t2)/(t1+t3-2*t2))
 return max(tops).__floor__()
def cap(d,K):
 ok=[]
 # U has at most 24 actual signings by the previous triangle result.
 for s in range(1,25):
  c=comb(s,2);minimumY=sum(comb((s+i)//K,2)for i in range(K));a=c-minimumY
  if (50*s)**2<=d*(2500*s+72*c+128*a):ok.append(s)
 return max(ok)
if __name__=='__main__':
 assert pure(5)==(350,6)and pure(4)==(42,4)
 D=[upperdim(e)for e in range(13,26)]
 assert D==[9,9,9,10,10,10,11,11,11,11,12,12,12]
 labels={d:(cap(d,6),min(18,cap(d,4)))for d in set(D)}
 assert labels=={9:(13,12),10:(15,14),11:(17,17),12:(20,18)}
 for s,v in [(15,15),(16,37),(17,62),(18,90),(19,121),(20,154)]:
  assert ceil((F((50*s)**2,12)-2500*s-72*comb(s,2))/128)==v
 print('PASS: all 13 edge levels, projector dimensions 9/10/11/12, pure-ten cliques 6/4; all U <=20.')
