from itertools import product
from collections import Counter
# Finite scalar identities used in the proof; no search for an actual 99-site graph.
def check():
 vals=[h for h in range(-10,11)if 43-14*h>=23 and 59+14*h>=33];assert vals==[-1,0,1]
 assert 29+23+2*(2-14)==28
 assert [(p,n)for p in range(30)for n in range(40)if p-n-2==-11 and p+n+4==29]==[(8,17)]
 for i in (0,1):
  coords=(3-i-1-1,3-(1-i)-1-1,3-1-0-1)
  assert coords==(1-i,i,1)
 for a,b in product((0,1),repeat=2):
  k=a+b;z=1-k;v=k-1
  if k!=1:assert max(z,v)==1 and 1-5+2>-3
  else:
   overlap=[(p,n,x,y)for p,n in product(range(2),repeat=2)for x in range(7)for y in range(2,18)if p+n<=1 and x<=4-p and p-n-x+y==-3]
   assert overlap==[(0,1,4,2)]
 ways=[(q,e,j)for q,e,j in product((0,1),repeat=3)if q-2-e==-1+j]
 assert ways==[(1,0,0)]
 one=[(i,j,a,b)for i,j,a,b in product((0,1),repeat=4)if min(i-2-a,j-2-b)>=-2 and (i-2-a==-2)+(j-2-b==-2)<=1]
 assert len(one)==5 and all(i+j>=1 and (i!=0 or(j==1 and a==b==0))for i,j,a,b in one)
 print('PASS 228 floor, native single-arm/twin overlap, all 8 cross-phase tuples, five one-repeat ordered singleton patterns.')
if __name__=='__main__':check()
