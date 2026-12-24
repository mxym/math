from itertools import product
from collections import Counter
D={}
for a in product(range(2),repeat=4):
 def E(i,j):return a[2*i+j]
 e=sum(a); ds=Counter()
 if e==4:ds['full']=2
 else:
  for u,v in product(range(2),repeat=2):
   if E(u,v):continue
   n=2-E(1-u,v)-E(u,1-v)
   ds[{0:'unit',1:'single',2:'double'}[n]]+=1
   if n==2 and not E(1-u,1-v):ds['bad']=1
 typ=('2m' if a[0]==a[3] else '2s')if e==2 else str(e)
 if typ in D:assert D[typ]==ds
 else:D[typ]=ds
assert D=={'0':{'double':4,'bad':1},'1':{'single':2,'double':1},'2m':{'unit':2},'2s':{'single':2},'3':{'unit':1},'4':{'full':2}}
for n,neg,expect in [(6,28,[5,3,2,0]),(5,27,[3,2,0])]:
 assert [((n*(n-1))-(8*n-neg)-3*e)//2 for e in range(len(expect))]==expect
assert 3*(10*4-20)//2==30 and 3*3-6==3
assert (13-1)*(13-5)==96 and 12*(12-5)==84
assert 50+40-56==34 and 50+38-56==32
assert 40-14==26 and 38-14==24
print('PASS all 16 reverse-cell masks; unit and nonunit prices; charge-two root counts')