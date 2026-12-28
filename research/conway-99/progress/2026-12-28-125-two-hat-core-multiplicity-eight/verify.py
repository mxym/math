from itertools import combinations,permutations,product
from math import comb
import json
from pathlib import Path
Y=(1,1,-1,1,0,-1,0,1,-1,0);U=(1,1,-1,0,1,0,-1,-1,1,0)
def build(t,a,b,c):
 L=23-t-c;n=(2,c,L,5-c-a,5-c-b,18-L-b,18-L-a,a,b,0);n=n[:-1]+(99-sum(n),);assert min(n)>=0
 ids=[j for j,v in enumerate(n)if v];pairs=list(combinations(ids,2));rhs=[n[j]for j in ids]+[0]*len(pairs)+[4*comb(n[j],2) for j in ids]+[2*n[j]*n[k]for j,k in pairs];rows=[];stars=[]
 for i in ids:
  mx=[v-int(i==j) for j,v in enumerate(n)]
  for k in range((2 if i in (2,9)else 0)+1):
   if k>mx[0]:continue
   for g in range(min(mx[1],4)+1):
    for h in range(min(mx[7],4)+1):
     for l in range(min(mx[8],4)+1):
      for x in range(min(mx[3],(1 if Y[i]==1 else 4 if Y[i]==-1 else 3)-k-g-h)+1):
       for y in range(min(mx[4],(1 if U[i]==1 else 4 if U[i]==-1 else 3)-k-g-l)+1):
        py=k+g+x+h;pu=k+g+y+l
        for j in range(min(mx[2],7)+1):
         neg1=2+4*Y[i]+py-j-l;neg2=2+4*U[i]+pu-j-h
         if not (0<=neg1<=mx[5]and 0<=neg2<=mx[6]):continue
         d=[k,g,j,x,y,neg1,neg2,h,l];z=14-sum(d)
         if not (0<=z<=mx[9]):continue
         d.append(z)
         if i==0 and (j!=6 or z!=8):continue
         if i in (2,9) and t+c==13:
          if i==2 and k<1:continue
          if i==9 and k==2:continue
         col=[int(v==i)for v in ids]+[int(i==j)*d[k]-int(i==k)*d[j]for j,k in pairs]+[d[j]*(d[j]-1)+int(i==j)*d[j]for j in ids]+[d[j]*d[k]+int(i==j)*d[k]for j,k in pairs];rows.append(col);stars.append((i,d))
 return rows,rhs

def cycle_type(p):
 seen=set();out=[]
 for i in range(4):
  if i in seen:continue
  a=0
  while i not in seen:seen.add(i);a+=1;i=p[i]
  out.append(a)
 return tuple(sorted(out))
def run():
 ix,ps,z=json.loads((Path(__file__).with_name('c1.json')).read_text());assert ix==[12,2,2,1]
 cols,rhs=build(*ix);p=[0]*len(rhs)
 for i,k in ps:p[i]=k
 bill=lambda v:sum(x*y for x,y in zip(p,v))
 assert len(rhs)==110 and len(cols)==1200 and min(map(bill,cols))>=0 and bill(rhs)==z==-5846325
 diag={}
 for pi in permutations(range(4)):
  ns=[{i,i+4}for i in range(4)]+[{i,pi[i]+4}for i in range(4)]
  rev=[{i for i in range(8)if j in ns[i]}for j in range(8)]
  ret=[]
  for S,T in product(combinations(range(8),3),repeat=2):
   a,b=set(S),set(T)
   if sum(len(ns[i]&b)for i in a)!=1:continue
   if any(len(rev[j]&a)!=1 for j in set(range(8))-b)or any(len(ns[i]&b)!=1 for i in set(range(8))-a):continue
   ret.append((S,T))
  k=cycle_type(pi);v=(len(ret),len({s for s,t in ret}),len({t for s,t in ret}))
  assert diag.get(k,v)==v;diag[k]=v
 assert diag=={(1,1,1,1):(0,0,0),(1,1,2):(0,0,0),(1,3):(12,6,6),(2,2):(0,0,0),(4,):(16,8,8)}
 assert comb(11,2)*8==440 and 900*2-220==1580
 print('PASS c1 all 1200 columns price',z,'; 24 permutations x 3136 S/T choices, true S capacities:',diag)
if __name__=='__main__':run()
