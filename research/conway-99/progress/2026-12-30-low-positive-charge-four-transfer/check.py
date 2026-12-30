from itertools import combinations
def ncr(n):return n*(n-1)//2
for t in (1,2,3):
 for i in range(4,24):
  q=15-i;n=44+2*t-2*i
  if n<0:continue
  for e in range(4):
   norm=9*((44+2*i+2*t)-88+99)+2*i*i+21*i-14*e-36*i-66*i
   assert norm==2*q*q+3*q+18*t-14*e
   if t==1 and not e:assert (2*q,norm*2)==(n-16,n*n-29*n+244)
for n,cost in [(8,38),(10,27),(12,20),(14,17),(16,18),(18,23),(20,32)]:
 q=(n-16)//2;assert cost==(n*n-29*n+244)//2
 assert (cost < (21 if abs(q)==1 else 11*abs(q)))==(n<16)
for n,unit,pmax,nhit,wmax in [(16,True,9,(0,2),22),(18,True,6,(0,2),18),(18,False,5,(2,),18),(20,True,5,(2,),14),(20,False,4,(4,),18)]:
 i=23-n//2;kvals=tuple(k for k in range(0,5,2)if -k//2>=(-2 if n==20 and not unit else -1)and 6-k//2<=pmax)
 assert kvals==nhit and max((i-6+k//2)*(i-7+k//2)//4 for k in kvals)==wmax
# for t3 disallow two shared positive sites across an adjacent I pair
for t in (1,2,3):
 a=list(range(t));pairs=[(x,y)for j in range(2,t+1)for x in combinations(a,j)for k in range(2,t+1)for y in combinations(a,k)if len(set(x)&set(y))<=1]
 assert bool(pairs)==(t==3)
 assert all(len(x)==len(y)==2 and len(set(x)&set(y))==1 for x,y in pairs)
print('PASS all low-positive transfer identities; singleton weights <16 excluded; n=16/18/20 flags and square caps 22/18/18')

# Norm-23 charge-one triple: exact zero correction would force the station.
assert 23+23-2*(7*3+2)==0 and min(6-k//2 for k in (0,2))>3
