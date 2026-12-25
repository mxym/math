from itertools import combinations
from collections import Counter
from math import comb
def supported(g):
 n=len(g)
 if n>=3 and any(not(g[i]>>j&1 or g[i]>>k&1 or g[j]>>k&1)for i,j,k in combinations(range(n),3)):return False
 return not any((g[i]&g[j]).bit_count()>1 for i,j in combinations(range(n),2)if g[i]>>j&1)
def tariff(g):
 n=len(g);green=sum(x.bit_count()for x in g)//2;red=comb(n,2)-green
 tr=[sum(1<<a for a in (i,j,k))for i,j,k in combinations(range(n),3)if g[i]>>j&g[i]>>k&g[j]>>k&1]
 tau=min(h.bit_count()for h in range(1<<n)if all(h&t for t in tr))
 return green,red,tau
def sf(n,k,d):
 q,t=divmod(k*d,n);return(n-t)*q*(d-q)+t*(q+1)*(d-q-1)
def run():
 assert (2*sf(8,4,5)+sf(54,17,5))//2==187<19*10
 g=[()];counts=[];bounds={}
 for m in range(1,8):
  g=[x for v in g for e in range(1<<(m-1)) if supported(x:=tuple(h+((e>>i&1)<<(m-1))for i,h in enumerate(v))+(e,))]
  counts.append(len(g))
  if not g:break
  t=max(0,m-2);vals=[]
  for x in g:
   a,b,c=tariff(x);vals.append((a,b+c))
   assert c==(2 if m==6 else int(any(x[i]>>j&1 and x[i]&x[j]for i,j in combinations(range(m),2))))
   assert a>=t+(m==5)+2*(m==6)and b+c>=t+2*(m==5)+4*(m==6)
   if m<6 or a in (8,9):assert a>=t+(m==5)+4*(m==6)
  bounds[m]=tuple(min(row[j]for row in vals)for j in (0,1))
 assert counts==[1,2,7,34,157,340,0]
 assert bounds=={1:(0,0),2:(0,0),3:(1,1),4:(2,2),5:(4,5),6:(6,8)}
 print('PASS graph domains',counts,'minimum (green,red+dirty) by m',bounds,'four possible partners per dirty endpoint')
if __name__=='__main__':run()
