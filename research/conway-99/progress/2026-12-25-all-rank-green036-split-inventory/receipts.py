from pathlib import Path
from collections import Counter,defaultdict
import json
here=Path.cwd()
deck=[53,77,83,106,154,166,169,212];A=[t<<8 for t in deck]+[sum(((r>>i)&1)<<j for j,r in enumerate(deck))for i in range(8)]
charts=[list(map(int,l.split()))for l in (here/'charts.txt').read_text().splitlines()]
ixm={i:(p,n)for i,p,n in [list(map(int,s.split()))for s in (here/'splits.txt').read_text().splitlines()]}
bb=lambda p:[j for j in range(16)if p>>j&1]
def data(idx,bag):
 P,Q,*gg=charts[idx];mc=gg[:16];ext=[0]*11+list(bag)
 col=[*mc,*[(p&Q).bit_count()-(p&P).bit_count()for p in ext]]
 xp,xn=ixm[idx];x=[0]*99
 for sign,k in [(1,xp),(-1,xn)]:
  h=[i for i,v in enumerate(mc)if v==sign]+sorted([i for i in range(16,99)if col[i]==sign],key=lambda i:ext[i-16])
  assert len(h)==18
  for j,i in enumerate(h):
   if k>>j&1:x[i]=sign
 y=[u-v for u,v in zip(col,x)]
 for f in [x,y]:assert sum(t*t for t in f)==18 and sum(f)==0
 return P,Q,ext,x,y
def local(idx,bag,k):
 P,Q,ext,x,y=data(idx,bag);v=k+16;m=ext[k];r=[2-(m>>i&1)-(A[i]&m).bit_count()for i in range(16)]
 tar=r+[14-m.bit_count()]+[-4*f[v]-sum(f[i]for i in bb(m))for f in (x,y)]
 cols=[[q>>j&1 for j in range(16)]+[1,x[i+16],y[i+16]] for i,q in enumerate(ext)if i!=k and (m&q).bit_count()<=1 and all(r[j]for j in bb(q))]
 return tar,cols
def strict(t,cols,w):
 assert len(w)==len(t) and all(type(a)is int for a in w)
 return sum(a*b for a,b in zip(w,t))-sum(max(0,sum(a*b for a,b in zip(w,c))) for c in cols)
pr=json.loads((here/'localprice.json').read_text());full=json.loads((here/'full.json').read_text())
assert len(full)==240 and len(pr)==len({i for i,k,w in pr})==92
margins=[strict(*local(*full[i],k),w)for i,k,w in pr];assert min(margins)>0 
print('individual 036 integer certificates',len(pr),'minimum margin',min(margins))
parts=json.loads((here/'rawbags.json').read_text());rows=json.loads((here/'finalsingle.json').read_text())
def task(row,idxs,k):
 ext=parts[row]+[0]*11;m=ext[k];fs=[a+[0]*11 for idx in idxs for a in rows[row][idx][1:]];r=[2-(m>>i&1)-(A[i]&m).bit_count()for i in range(16)]
 tar=r+[14-m.bit_count()]+[-4*f[k+16]-sum(f[i]for i in bb(m))for f in fs]
 cols=[[q>>j&1 for j in range(16)]+[1]+[f[i+16]for f in fs] for i,q in enumerate(ext)if i!=k and (m&q).bit_count()<=1 and all(r[j]for j in bb(q))]
 return tar,cols
import itertools
pr=json.loads((here/'multicut.json').read_text());bad=defaultdict(list)
for row,idxs,k,w in pr:
 assert sorted(set(idxs))==list(idxs) and all(0<=i<len(rows[row])for i in idxs)
 assert strict(*task(row,idxs,k),w)>0
 bad[row].append(set(idxs))
counts=Counter()
for i,rr in enumerate(rows):
 counts[max(len(z) for s in range(len(rr)+1) for z in itertools.combinations(range(len(rr)),s) if not any(Q<=set(z)for Q in bad[i]))]+=1
print('simultaneous exact integer prices',len(pr),'full fixed 016 chart capacities:',dict(sorted(counts.items())))
assert sum(counts.values())==1820
cap=int((here/'cap.txt').read_text());assert max(counts)==cap
print('PASS: >=',20-cap,'globally additional 036 for each 016, all ranks')
