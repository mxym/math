"""An ordinary-integer, from-scratch coverage and short-field audit."""
from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
import json
pairs=[3,5,9,6,10,12]
def wing(i):
 allow=(15^(1<<((i+2)%4)));root=1<<i
 for n in (0,2,4,6):
  for O in combinations_with_replacement([0]+[b for b in pairs if b&allow==b],n):
   p=O.count(0);a=2+p-n//2
   if a<0:continue
   single=tuple((4 if j==i else 5 if allow>>j&1 else 0)-a*(allow>>j&1)-sum(w>>j&1 for w in O)for j in range(4))
   if min(single)<0:continue
   assert sum(single)+a+n==10 and p<=5
   yield (O,p,a,single)
W=[tuple(wing(i))for i in range(4)]
def canonical(C):
 S=tuple(row[0]for row in C)
 for a in range(4):
  for d in (-1,1):
   T=[None]*4
   for i,O in enumerate(S):T[(a+d*i)%4]=tuple(sorted(sum(1<<((a+d*j)%4)for j in range(4)if k>>j&1)for k in O))
   if tuple(T)<S:return False
 return True
def wings(pre,t,minus):
 if len(pre)==4:
  if not t and canonical(pre):yield pre
  return
 for w in W[len(pre)]:
  p=w[1];nz=len(w[0])-p
  if p<=t and nz<=minus and t-p<=5*(3-len(pre)):yield from wings(pre+(w,),t-p,minus-nz)
def overlap(C,i,bits):
 O,p,a,_=C[i];return (a if (bits>>(i+2)%4)&1==0 else 0)+sum(b&bits==bits for b in O)
def checkopp(C,f,trip,lower):
 for b in (5,10):
  vs=[i for i in range(4)if not(b>>((i+2)%4)&1)];assert len(vs)==2
  if not lower<=sum(overlap(C,i,b)for i in vs)+f[pairs.index(b)]+int(bool(trip)and(trip&b)==b)<=6:return False
 return True
def far0():
 out={}
 for f in product(*(range(2 if b in (5,10)else 4) for b in pairs)):
  y=tuple(5-sum(v for b,v in zip(pairs,f)if b>>j&1)for j in range(4))
  if min(y)<0:continue
  out.setdefault(sum(y),[]).append((f,y))
 return out
def empty():
 FF=far0()
 for C in wings((),8,4):
  r=12-sum(len(w[0]) for w in C)
  for f,y in FF.get(r,[]):
   if not checkopp(C,f,0,3):continue
   for i in range(4):
    j=(i+1)%4;b=(1<<i)|(1<<j);v=f[pairs.index(b)];a=overlap(C,i,b);c=overlap(C,j,b)
    if abs(a-c)>1 or a+c+v>10 or (v==3 and min(a,c)<3):break
   else:yield C,f,y
def pole():
 for C in wings((),8,2):
  if sum(len(w[0])for w in C)!=10 or any(b in(5,10)for w in C for b in w[0]):continue
  for miss in range(4):
   z=15^(1<<miss)
   for a in product(range(6),repeat=4):
    if sum(a)!=8:continue
    f=tuple(dict(zip((3,6,12,9),a)).get(k,0)for k in pairs)
    y=tuple(5-((z>>j)&1)-sum(v for b,v in zip(pairs,f)if b>>j&1)for j in range(4))
    if min(y)>=0 and sum(y)==1 and checkopp(C,f,z,0):yield C,f,y,miss
def select(C,y,d):
 for p in product(range(3),repeat=4):
  de=sum(p)-4
  if de in (0,1) and de<=y[d] and all(p[i]<=w[1] and 2-p[i]<=w[3][d]for i,w in enumerate(C)):yield p,de
def chart(C,f,y,miss=None,p=(0,0,0,0),delta=0):
 S=[];N=[];z=miss is not None
 def add(x,w,h=0):
  if not w:return
  assert w>0;S.append(tuple(x+([h]if z else [])));N.append(w)
 def addrole(c,b,w,h=0):add([-int(i==c)for i in range(4)]+[-(b>>i&1)for i in range(4)],w,h)
 for i in range(4):add([3 if i==k else -((i-k)%2)for k in range(4)]+[0 if i==k else -1 if(i-k)%4==2 else 1 for k in range(4)],1)
 for i in range(4):add([-int(k in (i,(i+1)%4))for k in range(4)]+[-1]*4,1)
 for i,(O,t,a,single)in enumerate(C):
  for b,v in Counter(O).items():
   j=p[i]if z and b==0 else 0;addrole(i,b,j,-1);addrole(i,b,v-j)
  for j,w in enumerate(single):
   v=2-p[i]if j==miss else 0;addrole(i,1<<j,v,-1);addrole(i,1<<j,w-v)
  addrole(i,15^(1<<((i+2)%4)),a)
 for j,v in zip(pairs,f):addrole(-1,j,v)
 for j,w in enumerate(y):
  v=delta if j==miss else 0;addrole(-1,1<<j,v,-1);addrole(-1,1<<j,w-v)
 if z:addrole(-1,15^(1<<miss),1,3)
 fr=51-sum(f)-sum(y)-int(z);v=6-delta if z else 0;addrole(-1,0,v,-1);addrole(-1,0,fr-v)
 assert sum(N)==99 and len(set(S))==len(S)
 Q=(1,1,1,1,2,2,2,2)+( (1,) if z else ())
 for i,q in enumerate(Q):assert sum(n*r[i]for n,r in zip(N,S))==-11*q and sum(n*r[i]**2 for n,r in zip(N,S))==(23 if q==1 else 26)
 ww=[sum(r[4:8])-sum(r[:4])for r in S]
 assert sum(n for w,n in zip(ww,N)if w==1)==8 and sum(n for w,n in zip(ww,N)if w%2)==12 and sum(n for w,n in zip(ww,N)if w==-3)==int(z)
 return N,S,Q
def deny(q,c):return (abs(q),c) in {(0,16),(0,24),(0,26),(1,15),(1,17),(1,19),(1,21),(2,28),(2,30)} or c<11*abs(q) or (q==0 and 0<c<14)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def price(C,f,y,dirs,case=None):
 ns,rows,Q=chart(C,f,y,*(()if case is None else case));form=[]
 for d in dirs:
  q=dot(Q,d);v=[dot(d,r)for r in rows];n=sum(k*x*x for k,x in zip(ns,v))
  if deny(q,n):return 'field'
  form.append((q,n,v))
 for q,n,v in form:
  for x in v:
   for a in(-1,1):
    if deny(q+a,n+23+2*a*(7*x+2*q)):return 'one'
 raise AssertionError((C,f,y,case))
def main():
 A,B=json.loads((Path(__file__).parent/'directions.json').read_text());assert all(len(x)==8 for x in A) and all(len(x)==9 for x in B)
 count=Counter();np=Counter();k=0
 for C,f,y in empty():count['no pole',sum(y),price(C,f,y,A)]+=1
 for C,f,y,d in pole():
  k+=1;pp=list(select(C,y,d));np[len(pp)]+=1
  for p,de in pp:count['pole',de,price(C,f,y,B,(d,p,de))]+=1
 assert k==684 and sum(v for (a,b,c),v in count.items()if a=='no pole')==327 and sum(v for (a,b,c),v in count.items()if a=='pole')==897
 print('NO POLE',sorted((y,p,v) for (a,y,p),v in count.items()if a=='no pole'));print('POLE',k,sorted(np.items()),sorted((y,p,v)for(a,y,p),v in count.items()if a=='pole'));print('ALL',sum(count.values()),'rejected, 0 open')
if __name__=='__main__':main()
