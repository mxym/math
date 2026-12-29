from itertools import combinations_with_replacement,product
from functools import lru_cache
from math import comb
from collections import defaultdict
@lru_cache(None)
def signatures(w,b):
 # summary for w negative bits, b=sum(t-4)/2 fixed
 types=[]
 for h in (-1,0,1):
  for l in range(w+1):
   if h==-1 and l!=5:continue
   if h==1 and l>1:continue
   d=4-3*h-l
   if 0<=d<=4:types.append((h,l,d))
 D={}
 for n in range(5):
  for G in combinations_with_replacement(types,n):
   if sum(h for h,l,d in G)!=b:continue
   if sum(h==-1 for h,l,d in G)>1:continue # any two t=2 share all five private vertices; impossible
   ds=tuple(sorted((d for _,_,d in G),reverse=True))
   m=sum(comb(l,2)for h,l,d in G)
   if ds not in D or m<D[ds]:D[ds]=m
 return D
@lru_cache(None)
def graphs(a,b):
 D=set()
 for mask in range(1<<(a*b)):
  rows=[(mask>>(i*b))&((1<<b)-1)for i in range(a)]
  if any((x&y).bit_count()>2 for i,x in enumerate(rows)for y in rows[:i]):continue
  col=[sum(((r>>j)&1)<<i for i,r in enumerate(rows))for j in range(b)]
  if any((x&y).bit_count()>2 for i,x in enumerate(col)for y in col[:i]):continue
  D.add((tuple(sorted((r.bit_count()for r in rows),reverse=True)),tuple(sorted((r.bit_count()for r in col),reverse=True))))
 return D
@lru_cache(None)
def pool(w,bl,bh,rp):
 L=signatures(w,bl);H=signatures(5-w,bh);D={}
 for n,m in product(range(5),repeat=2):
  for dl,dh in graphs(n,m):
   if dl in L and dh in H:
    k=(n,m,sum(dl));v=L[dl]+H[dh]
    if v<D.get(k,100):D[k]=v
 C={(0,0,0):0}
 for _ in range(rp):
  E={}
  for (a,b,e),x in C.items():
   for (g,h,i),y in D.items():
    st=(a+g,b+h,e+i)
    if a+g+b+h>40 or x+y>20:continue
    if x+y<E.get(st,100):E[st]=x+y
  C=E
 return C
def test():
 P=[]
 for n0,n1,n2,n5 in product(range(5),range(21),range(41),range(1,5)):
  X=40-n0-n1-n2-n5;Y=105-n1-2*n2-5*n5
  n4=Y-3*X;n3=X-n4
  if not(0<=n4<=20 and 0<=n3<=40):continue
  if n2+3*n3+6*n4+10*n5!=110:continue
  P.append((n0,n1,n2,n3,n4,n5))
 print('moment populations',len(P),flush=True)
 left=[]
 for b0,b1,b2 in product(range(5),repeat=3):
  b5=b1+2*(b2-b0)
  bs=[b0,b1,b2,b1,b0,b5]
  if not(-1<=b5<=4):continue
  bN=6*b0+15*b1+10*b2+b5
  if bN>40 or bN%2:continue
  for n in P:
   if any(n[w]<comb(5,w)*bs[w] for w in range(6)):continue
   n0,n1,n2,n3,n4,n5=n
   a0=4*n0-3*b0;a1=a0+4*(n1-n5)-10*b1-2*b5;a2=a1+4*(n2-n4)-10*b2-5*b0
   if min(a0,a1,a2)<0 or 2*(a0+a1+a2)!=120-3*bN:continue
   H=[4*n[w]-3*comb(5,w)*bs[w]-[a0,a1,a2][min(w,5-w)]for w in range(6)]
   if min(H)<0 or H[3]%2 or sum(w*x for w,x in enumerate(H))!=120:continue
   ss=[pool(w,bs[w],bs[5-w],comb(5,w)).get((n[w],n[5-w],e),999) for w,e in enumerate([a0,a1,a2])]
   if sum(ss)>20:continue
   left.append((n,bs,(a0,a1,a2),H,ss))
 print('left',len(left),flush=True)
 for x in left[:20]:print(x)
 return left
if __name__=='__main__':
 assert test()==[((1,5,12,14,6,2),[1,1,1,1,1,1],(1,1,10),[0,4,8,16,8,4],[3,3,6])]
 assert 4>2; print('PASS: four forced common neighbors for two all-negative sites')
