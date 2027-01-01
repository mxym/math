"""Pure integer 3+1 four-pin census for a graph with parameters (99,14,1,2)."""
from itertools import combinations,combinations_with_replacement,permutations
from math import factorial,comb,prod
from collections import Counter
from pathlib import Path
import json
def pc(x):return x.bit_count()
def loc(x):return [i for i in range(x.bit_length())if x>>i&1]
def sm(L):return sum(1<<i for i in L)
TIPPAIRS=tuple((1<<i)|(1<<j)for i,j in combinations(range(14),2) if i//2!=j//2)
def profiles():
 # A 0/1/2/3-bit incidence mask is put on either side of each physical tip pair.
 blocks=[(a,b)for a in range(8)for b in range(a,8)if not(a&b)and (a or b)]
 def types(B):
  return {tuple(sorted(tuple(sorted(sm(p[j]for j in loc(v))for v in ab))for ab in B))for p in permutations(range(3))}
 def labelled(B):
  return tuple(sm(2*i+j for i,ab in enumerate(B)for j,z in enumerate(ab)if z>>k&1)for k in range(3))
 D={};weight=0
 def grow(start,A,left):
  nonlocal weight
  if not any(left):
   B=((0,0),)*(7-len(A))+A
   C=types(B)
   if B!=min(C):return
   R=labelled(B)
   if len(set(R))<3:return
   num=factorial(7)*2**sum(a!=b for a,b in B)
   den=prod(factorial(k)for k in Counter(B).values())
   w=num*len(C)//(den*6)
   assert w*den*6==num*len(C)
   weight+=w;D[R]=w;return
  for j in range(start,len(blocks)):
   a,b=blocks[j];r=[left[k]-((a|b)>>k&1)for k in range(3)]
   if min(r)>=0:grow(j,A+((a,b),),r)
 grow(0,(),[2]*3)
 assert weight==comb(84,3) and len(D)==19
 return D
def verify(R,z,m):
 n=18;G=[0]*n
 def edge(i,j):G[i]|=1<<j;G[j]|=1<<i
 for i in range(14):edge(0,1+i);edge(1+i,1+(i^1))
 for j,p in enumerate(R,15):
  for i in loc(p):edge(1+i,j)
 rhs={};ub=set()
 def row(k,b,u=False):
  assert k not in rhs;rhs[k]=b
  if u:ub.add(k)
 row('Epair',2*m,1);row('norm',4*m*m+10*m+4*(m//2),1)
 row('sumtips',4*m);row('pos',2*m);row('neg',8*m)
 for i in range(14):row(('tip',i),1)
 for i in range(14):row(('ev',i),m*(1-sum(p>>i&1 for p in R)))
 for a in range(3):row(('far',a),-4*m)
 rem={}
 for i in range(n):
  for j in range(i+1):
   rem[i,j]=12*(i==j)+2-(G[i]>>j&1)-pc(G[i]&G[j])
   assert rem[i,j]>=0
   if i>=15 and rem[i,j]:row((i,j),rem[i,j])
 Y=[y for y in TIPPAIRS if y not in R];union=R[0]|R[1]|R[2]
 for y in Y:row(('debt',y),0,1)
 for y in Y:row(('label',y),1)
 keys=sorted(rhs,key=ub.__contains__);Z={keys[i]:v for i,v in z}
 assert len(Z)==len(z)and all(isinstance(i,int)and 0<=i<len(keys)and isinstance(v,int)and v!=0 for i,v in z)
 def val(k):return Z.get(k,0)
 assert all(val(k)>=0 for k in ub)
 gap=-sum(val(k)*v for k,v in rhs.items());assert gap>0
 cols=0
 for i in range(14):
  for c in range((0 if union>>i&1 else m)+1):
   t=val(('tip',i))+4*c*val(('ev',i))+c*val(('ev',i^1))+c*c*val('norm')+c*val('sumtips')
   t-=c*sum(val(('debt',y))for y in Y if y>>i&1)
   assert t>=0;cols+=1
 for y in Y:
  av=pc(y&~union)
  for a in range(8):
   h=pc(a);M=(y<<1)|(a<<15);L=loc(M)
   if any(pc(g&M)>2-(M>>i&1)for i,g in enumerate(G)):continue
   if any(rem[i,j]==0 for i in L for j in L if i>=j):continue
   if any(pc(G[i]&M)>1 for i in L):continue
   t=val(('label',y))+sum(val((i,j))for i in L if i>=15 for j in L if i>=j)
   for d in (range(-m,1) if a else (-1,0,1)):
    if d<0 and 2-h>av:continue
    r=max(0,-d);ep=(r if h+av==2 else max(0,r-2) if h==1 else 0)
    s=t+d*d*val('norm')+max(0,d)*val('pos')+r*val('neg')+max(0,2-h)*r*val(('debt',y))+ep*val('Epair')
    s+=d*(sum(val(('ev',i))for i in loc(y))+sum(val(('far',j))for j in loc(a)))
    assert s>=0;cols+=1
 return cols,len(z),gap
if __name__=='__main__':
 D=profiles();data=json.loads(Path(__file__).with_name('prices.json').read_text())
 Z={tuple(R):z for R,z in data};assert len(data)==len(Z)==19 and D.keys()==Z.keys()
 stats=[verify(R,Z[R],7)for R in D]
 print('PASS: labelled / orbits',sum(D.values()),len(D),'columns / terms / minimum gap',sum(c for c,l,g in stats),sum(l for c,l,g in stats),min(g for c,l,g in stats))
