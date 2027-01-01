"""Exact graph-domain reconstruction and integral separation. No solver or third-party module."""
from itertools import combinations, permutations, product
from pathlib import Path
from collections import Counter
import json
def pc(x): return int.bit_count(x)
def loc(x): return [i for i in range(x.bit_length()) if x>>i&1]
def sm(xs): return sum(1<<i for i in xs)
Q=(14,13,3,3,5,6,9,10) # 0,1 triples; 2..7 doubles
EDGE=tuple(combinations(range(2,8),2))
def graph(A):
 return [sm(j+4 for j,t in enumerate(Q) if t>>i&1) for i in range(4)] + [p+(a<<4) for p,a in zip(Q,A)]
def generate():
 # This time use every one of the 2^15 labelled graphs directly, no graph augmentation.
 ren=[]
 for u in permutations(range(4)):
  permQ=[sm(u[i] for i in loc(k)) for k in Q]
  if sorted(Q)!=sorted(permQ):continue
  for flip in (0,1):
   image=[(Q.index(k) if k!=3 else 2+((i-2)^flip))for i,k in enumerate(permQ)]
   ren.append([EDGE.index(tuple(sorted((image[i],image[j]))))for i,j in EDGE])
 assert len(ren)==8
 out={};total=0
 for e in range(1<<len(EDGE)):
  A=[0]*8
  for k in loc(e):
   i,j=EDGE[k];A[i]|=1<<j;A[j]|=1<<i
  G=graph(A)
  if any(pc(G[i]&G[j])>2-(G[i]>>j&1) for i in range(12) for j in range(i)):continue
  total+=1
  if any(sm(p[k]for k in loc(e))<e for p in ren):continue
  out[e]=tuple(A)
 return out,total
def check(A,price):
 G=graph(A)
 r={(i,j):12*(i==j)+2-((G[i]>>j)&1)-pc(G[i]&G[j])for i in range(12)for j in range(i+1)}
 assert all(v>=0 for v in r.values())
 types=[]
 for t in range(1<<8):
  mis=3&~t
  if pc(mis)>1 or any(A[k]&t for k in loc(t)):continue
  w=pc(t)+pc(t&3)-7
  if w not in (0,1) or (w and mis):continue
  if any(pc(t&sm(j for j,s in enumerate(Q) if s>>i&1))>4 for i in range(4)):continue
  types.append((t,w,mis))
 rhs={};ineq=set()
 def row(key,v=0,ub=False):
  assert key not in rhs
  rhs[key]=v
  if ub:ineq.add(key)
 row('lines',10);row('miss',2,True)
 for a,v in r.items():
  if v:row(a,v)
 row('sites',87)
 for i,(t,w,m)in enumerate(types):
  row(('pos',i));row(('ten',i),0,True);row(('nol',i),0,True)
  for j in loc(t):row(('contact',i,j))
 row('8/10',5,True)
 names=sorted(rhs,key=ineq.__contains__)
 Z={names[i]:a for i,a in price}
 assert len(Z)==len(price)and all(0<=i<len(names)and isinstance(a,int)and a!=0 for i,a in price)
 assert all(Z.get(k,0)>=0 for k in ineq)
 gap=-sum(Z.get(k,0)*v for k,v in rhs.items())
 assert gap>0
 seen=0
 def val(k):return Z.get(k,0)
 for i,(t,w,m)in enumerate(types):
  cost=val('lines')+bool(m)*val('miss')-5*val(('pos',i))-val(('ten',i))-(not m)*val(('nol',i))
  cost+=sum((pc(Q[j])-4)*val(('contact',i,j))for j in loc(t))
  assert cost>=0;seen+=1
 for mask in range(1<<12):
  if pc(mask&15)>1:continue
  S=loc(mask); ht=mask>>4
  if any(not r[max(i,j),min(i,j)]for i,j in combinations(S,2)):continue
  if any(pc(mask&g)>2-(mask>>i&1)for i,g in enumerate(G)):continue
  if any(pc(mask&G[i])>1 for i in S):continue
  s=val('sites')+sum(val((i,j))for i in S for j in S if i>=j)
  assert s>=0;seen+=1
  if mask&15:continue
  choices=[];add={}
  for i,(t,w,m)in enumerate(types):
   x=ht&~t
   if ht&m or pc(x)>1 or (x and m)or pc(ht&t)>4:continue
   a=val(('pos',i))+pc(x)*val(('nol',i))+sum(val(('contact',i,j))for j in loc(t&ht))
   assert s+a>=0;seen+=1;choices.append(i);add[i]=a
  for ni,i in enumerate(choices):
   f=types[i][0]
   for j in choices[ni:]:
    g=types[j][0];both=f&g; nc=pc(both)
    if nc>5:continue
    ten=sum(pc(Q[k])+((ht>>k)&1)for k in loc(both))+2*(5-nc)>=15
    low=nc<=3
    if ht&3:low=low and (f|g)==255 and (ht&~both)==0
    if not(ten or low):continue
    a=s+add[i]+add[j]
    if not low:a+=val('8/10')+val(('ten',i))+val(('ten',j))
    assert a>=0;seen+=1
 return seen,len(Z),gap

def main():
 D,n=generate()
 rec={}
 for p in sorted(Path(__file__).parent.glob('prices-*.json')):
  for e,rr in json.loads(p.read_text()):
   assert e not in rec;rec[e]=rr
 assert set(D)==set(rec)and len(D)==97
 stats=[check(A,rec[e])for e,A in sorted(D.items())]
 print('PASS: labelled / orbits',n,len(D),'columns / terms / minimum gap',sum(v[0]for v in stats),sum(v[1]for v in stats),min(v[2]for v in stats))
if __name__=='__main__':main()
