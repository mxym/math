from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter,deque
def packed(j,pairs,mask):
 B=tuple(tuple(22 if i==k else 1+7*((mask>>pairs.index(tuple(sorted((i,k)))))&1) for k in range(j)) for i in range(j))
 roots=set(); valid=[]
 for t0 in product(range(3),repeat=j):
  if t0 in roots:continue
  ts={t0}; work=deque([t0]); trans={}; ok=True
  while work and ok:
   t=work.popleft(); trans[t]=[]
   for i in range(j):
    if t[i]!=2:continue
    u=tuple((4 if i==k else (B[i][k]+6)//7)-t[k] for k in range(j))
    if min(u)<0 or max(u)>2: ok=False;break
    trans[t].append((i,u))
    if u not in ts:ts.add(u);work.append(u)
   if t.count(2)>4:ok=False
  roots|=ts
  if not ok:continue
  init=(t0,1); cs={init:(0,)*j};w=deque([init]); edg=set()
  while w:
   key=w.popleft();t,s=key;c=cs[key]
   for i,u in trans[t]:
    nxt=(u,-s); dd=tuple(int(a==i)-v for a,v in enumerate(c))
    edg.add(tuple(sorted((key,nxt))))
    if nxt in cs:
     assert cs[nxt]==dd
    else:cs[nxt]=dd;w.append(nxt)
  bb=tuple(7*x-3 for x in t0);gr=[[23]+list(bb)]+[[bb[i]]+list(B[i]) for i in range(j)]
  keys=list(cs);ys=[[k[1]]+list(cs[k]) for k in keys]
  gy=[tuple(sum(v*z for v,z in zip(a,row)) for row in gr) for a in ys]
  for a,b in combinations(range(len(keys)),2):
   v=sum(x*y for x,y in zip(ys[a],gy[b]))
   if v not in (-12,-5,2,9) or (v==-12)!=(tuple(sorted((keys[a],keys[b]))) in edg):ok=False;break
  if ok:valid.append((t0,keys,ys,gr,edg))
 return valid
if __name__=="__main__":
 for j in range(1,6):
  pairs=list(combinations(range(j),2));types=Counter();sopts=[]
  for mask in range(1<<len(pairs)):
   # Degree-orders can be omitted to verify every labeled graph.
   dg=[sum((mask>>e)&1 for e,ab in enumerate(pairs) if i in ab) for i in range(j)]
   # Relabeling vertices into nondecreasing degree covers every graph.
   if dg!=sorted(dg):continue
   for t0,keys,ys,gr,edg in packed(j,pairs,mask):
    n=len(keys);m=len(edg)
    if n==15:
     assert j==5 and mask==(1<<10)-1
     sigs=[key[0] for key in keys]
     A={tuple(0 if k==i else 2 for k in range(5)) for i in range(5)}
     B={tuple(2 if k in (i,l) else 0 for k in range(5)) for i,l in combinations(range(5),2)}
     assert len(set(sigs))==15 and set(sigs)==A|B
     for alpha in range(2):
      assert 80-10*alpha<2*(95-10*alpha)-3*(36-3*alpha)
     continue
    d=[k[0].count(2) for k in keys];dm=max(d)
    p2=p9=p5=0
    ds={}
    for (i,a),(k,b) in combinations(enumerate(ys),2):
     h=tuple(x-y for x,y in zip(a,b))
     h=min(h,tuple(-x for x in h))
     dot=sum(a[q]*b[r]*gr[q][r] for q in range(len(a)) for r in range(len(a)))
     if dot==2:ds[h]=ds.get(h,0)+1;p2+=1
     p9+=dot==9;p5+=dot==-5
    # All differences counted here have positive norm. If the formal expressions of
    # two opposite-parity differences happen to agree as physical vectors, grouping
    # formal coordinate tuples could undercount. Always group by *Gram equality*;
    # for two differences a,b, norm(a-b)=0 iff they are the same physical vector.
    assert all(v<=3 for v in ds.values())
    if ds:
     canon=[]
     for da,n_a in ds.items():
      matches=[]
      for i,(db,n_b) in enumerate(canon):
       for signs in (-1,1):
        x=[a-signs*b for a,b in zip(da,db)]
        q=sum(x[i]*x[k]*gr[i][k] for i in range(len(x)) for k in range(len(x)))
        assert q>=0
        if q==0:matches.append(i)
      assert len(matches)<=1
      if matches:
       ii=matches[0]; db,n_b=canon[ii];canon[ii]=(db,n_b+n_a)
      else:canon.append((da,n_a))
     ds=dict(canon)
    # If opposite parity and same H-projection when the outside component vanished,
    # this tuple representation would not be unique; those cases are separately ruled out by parity.
    trip=sum(v==3 for v in ds.values())
    assert all(v<=3 for v in ds.values())
    types[n,m,dm,trip]+=1;sopts.append((F(2*m,n),mask,t0,n,m,dm,p2,p9,p5,trip))
  caps=[0,F(1),F(4,3),F(2),F(12,5),F(18,7)]
  sizes=[0,2,3,6,10,14]
  thirds=[0,0,0,F(1,6),F(2,5),F(1,2)]
  assert max(z[0] for z in sopts)==caps[j]
  assert max(z[3] for z in sopts)==sizes[j]
  assert max(F(z[-1],z[3]) for z in sopts)==thirds[j]
  print(j,"max size",sizes[j],"mean degree",caps[j],"triple-line/site",thirds[j])
