#!/usr/bin/env python3
"""Replay all 320 original-coordinate integer incidences.
Usage: python3 verify.py triple-duals.json.gz (or the base64 text instead)."""
import sys,hashlib,gzip,json,base64
from pathlib import Path
import itertools as I,collections as C
words=set()
for a in I.product((-1,0,1),repeat=8):
 d=tuple(-a[i]-a[(i+1)%8] for i in range(8));m=sum(d[::2])
 if min(d)>=0 and sum(d[i]*(d[(i+3)%8]+d[(i+5)%8]) for i in range(0,8,2))-a.count(1)==m*(m-1):words.add(d)
def data(tw):
 e={(2*i,2*i+1) for i in range(4)}|{tuple(sorted((2*j+k,2*((j+1)%4)+(k^(tw if j==3 else 0))))) for k,j in I.product(range(2),range(4))}
 nb=[set(y for y in range(8) if tuple(sorted((x,y))) in e) for x in range(8)]
 labels=[]
 for x,y in I.combinations(range(8),2):
  m=2-int((x,y) in e)-len(nb[x]&nb[y])
  if m:labels.append(((1<<x)+(1<<y),m))
 factors=[]
 for h in I.combinations(sorted(e),4):
  if len({v for ab in h for v in ab})!=8:continue
  M=[(1<<x)+(1<<y) for x,y in h]
  def nh(x,y):return len([(i,j) for i in range(8) for j in range(8) if x>>i&1 and y>>j&1 and j in nb[i]])
  if not all(nh(a,b) in (0,2) for a,b in I.combinations(M,2)):continue
  order=next([M[0],*p] for p in I.permutations(M[1:]) if nh(M[0],p[0]) and nh(p[0],p[1]) and nh(p[1],p[2]) and nh(p[2],M[0]))
  factors.append(order)
 return labels,factors
S=[data(t) for t in (0,1)]
from functools import lru_cache
@lru_cache(maxsize=None)
def rel(t,s,ua,va,off):
 U=S[t][1][ua];V0=S[s][1][va];V=[V0[((-1 if off>=4 else 1)*j+off)%4] for j in range(4)]
 return {(i,j) for i,(a,_) in enumerate(S[t][0]) for j,(b,_) in enumerate(S[s][0]) if tuple(int((v&x).bit_count()) for u,w in zip(U,V) for v,x in [(u,a),(w,b)]) in words}
def candidates(shape,axes,off):
 a,b,c=shape;u,v,w=axes
 AB=rel(a,b,0,0,0);AC=rel(a,c,u,0,0);BC=rel(b,c,v,w,off)
 L=[S[x][0] for x in shape]
 return L,[(i,j,k) for i,j in AB for k in range(len(L[2])) if (i,k) in AC and (j,k) in BC]

raw=Path(sys.argv[1]).read_bytes()
if raw[:2]!=b'\x1f\x8b':raw=base64.b64decode(raw,validate=False)
print('gzip',len(raw),hashlib.sha256(raw).hexdigest())
rec=json.loads(gzip.decompress(raw));assert len(rec)==320
expect={(sh,ax,off) for sh in I.combinations_with_replacement((0,1),3)
        for ax in I.product(*(range(len(S[t][1])) for t in sh)) for off in range(8)}
assert len(expect)==320 and [len(S[i][1]) for i in (0,1)]==[3,1]
seen=set();hist=C.Counter();sign_checks=0
for sh,axes,off,level,h in rec:
 sh=tuple(sh);axes=tuple(axes);k=(sh,axes,off);assert k in expect-seen;seen.add(k)
 assert level in range(4);hist[level]+=1
 ls,inds=candidates(sh,axes,off)
 X=[(tuple(ls[s][q][0] for s,q in enumerate(z)),1) for z in inds]
 if level==3:X.extend((tuple(1<<q for q in z),0) for z in I.product(range(8),repeat=3))
 rows=[];rhs=0;unique=set()
 for row,v in h:
  row=tuple(row);assert type(v)==int and v and row not in unique;unique.add(row)
  t=row[0];arg=row[1:];m=0
  if t==0:
   s,d=arg;assert s in range(3) and d in dict(ls[s]);m=dict(ls[s])[d]
  elif t==1:
   assert level==3 and len(arg)==1 and arg[0] in range(24);m=6
  else:
   assert t in (2,3,4) and len(arg)==(3 if t==4 else 2) and tuple(sorted(set(arg)))==arg and all(j in range(24) for j in arg) and arg[0]//8!=arg[-1]//8
   assert (t==2 and level==3) or (t==3 and level in (1,2)) or (t==4 and level in (2,3))
   if t>=3:assert v>0
   m=1 if t==4 else 2
  rhs+=m*v
  if t==0:rows.append((t,arg,v))
  else:rows.append((t,sum(1<<i for i in arg),v))
 assert rhs<0
 for z,positive in X:
  mask=z[0]|(z[1]<<8)|(z[2]<<16);tot=0
  for t,u,v in rows:
   if t==0:ok=z[u[0]]==u[1]
   else:ok=(mask&u)==u and (t!=1 or not positive) and (t!=4 or positive)
   if ok:tot+=v
  assert tot>=0,(k,z,positive,tot);sign_checks+=1
assert seen==expect
print('PASS: all',len(seen),'cases from four shape multisets; levels',sorted(hist.items()),'terms',sum(len(r[-1]) for r in rec),'column checks',sign_checks)
