import json,collections,itertools,time,sys

R=[53,77,83,106,154,166,169,212];A=[t<<8 for t in R]+[sum(((r>>i)&1)<<j for j,r in enumerate(R)) for i in range(8)]
bb=lambda m:[i for i in range(16)if m>>i&1]
from functools import lru_cache
from itertools import combinations,permutations,product
B=lambda u:[i for i in range(u.bit_length())if u>>i&1]
p2=lambda a:sum(1<<x for x in a)
def remap(m,d):return p2(d[j]for j in B(m))
# Canonical 016 green four-root orbits. Within either two-roots order all 4 labelings.
std=[(3,33280),(5,34816),(10,36864)]
def produce(idx,bag):
 P,Q,ext,x,y=idx;g=[s+t for s,t in zip(x,y)];S=B(P|Q)
 f=[1]*8+[-1]*8+[0]*83
 p=next(i for i in B(P)if x[i]);r=next(i for i in B(Q)if x[i])
 def row(i,j):return (3*(i==j))-((A[i]>>j&1) if j<16 else (ext[j-16]>>i&1))
 h=[a+b-row(p,j)+row(r,j)for j,(a,b)in enumerate(zip(f,x))]
 assert set(h)=={-1,0,1}and sum(z*z for z in h)==16 and h.count(1)==8
 H=[i for i,u in enumerate(h)if u];assert [i for i in H if i<16]==S
 T=H[4:];allv=list(range(16))+T; inv={x:i for i,x in enumerate(allv)}
 splus=[i for i in S if h[i]>0];sminus=[i for i in S if h[i]<0]
 assert len(splus)==len(sminus)==2
 fr=[A[i]|p2(16+j for j,t in enumerate(T)if ext[t-16]>>i&1)for i in range(16)];extR=[ext[j-16]for j in T]
 need=collections.defaultdict(list);candidates=set()
 for j,t in enumerate(T):need[h[t],ext[t-16]&p2(S)].append(j+16)
 assert len(need)==6 and all(len(t)==2 for t in need.values())
 for pp,qq in std:
  for sp,sn in product(permutations(splus),permutations(sminus)):
   u=dict(zip(B(pp)+B(qq),sp+sn))
   pools=collections.defaultdict(list)
   for v in range(16):
    if v not in u:pools[1 if v<8 else -1,remap(A[v]&(pp|qq),u)].append(v)
   if set(pools)!=set(need):continue
   keys=sorted(need)
   for bits in range(64):
    z=u.copy()
    for k,w in enumerate(keys):z.update(zip(pools[w],tuple(reversed(need[w])) if bits>>k&1 else need[w]))
    rel=list(fr)+extR[:]
    for k in range(16):
     j=z[k]
     if j<16:continue
     rel[j]|=remap(A[k],z)
    rr=tuple(rel)
    if rr in candidates:continue
    candidates.add(rr)
 # Full 28 induced common-neighbor test; no isomorphism dropping of labelings of the full f.
 a=[]
 for rr in sorted(candidates):
  if all((rr[i]&rr[j]).bit_count()<=2-(rr[i]>>j&1)for i,j in combinations(range(28),2)):a.append(rr)
 keysoutside=collections.Counter(ext[v-16]for v in range(16,99)if v not in T)
 return h,allv,keysoutside,candidates,a

from pathlib import Path
def conclude():
 rows=json.load(open('finalsingle.json'));parts=json.load(open('rawbags.json'));allprices=json.load(open('multicut.json'))
 invalid=collections.defaultdict(list)
 for j,S,k,w in allprices:invalid[j].append(set(S))
 left=[(j,I)for j,rr in enumerate(rows)for I in itertools.combinations(range(len(rr)),3)if not any(q<=set(I) for q in invalid[j])]
 assert left==[(1254,I)for I in itertools.combinations(range(4),3)]
 # Every chart attaining even a single split has exactly one root of each sign in x.
 for j,rr in enumerate(rows):
  for (P,Q),x,y in rr:
   assert [sum(x[s]!=0 for s in bb(m))for m in (P,Q)]==[1,1]
   pos=next(i for i in bb(P) if x[i]);neg=next(i for i in bb(Q) if x[i])
   ext=parts[j]+[0]*11;f=[1]*8+[-1]*8+[0]*83
   d=lambda u,i:3*(u==i)-((A[u]>>i&1)if i<16 else (ext[i-16]>>u&1))
   h=[xi+fi-d(pos,i)+d(neg,i)for i,(xi,fi)in enumerate(zip(x+[0]*11,f))]
   assert sum(z*z for z in h)==16 and set(h)=={-1,0,1} and sum(h)==0
   assert {i for i in range(16)if h[i]}==set(bb(P|Q)) and sum(a*b for a,b in zip(h,f))==0
 row=1254;ext=parts[row]+[0]*11;opts=[];supps=[]
 for (P,Q),x,y in rows[row]:
  h,sv,eo,ca,rr=produce((P,Q,ext,x+[0]*11,y+[0]*11),None)
  assert len(ca)==640 and len(rr)==3
  opts.append(rr);supps.append(sv)
 U=sorted(set(sum(supps,[])));u={x:i for i,x in enumerate(U)};n=len(U)
 assert n==40
 base=[A[i]|sum(1<<j for j,v in enumerate(U[16:],16)if ext[v-16]>>i&1)for i in range(16)]+[ext[v-16] for v in U[16:]]
 k=[(1<<n)-1]*16+[65535]*(n-16)
 info=[]
 for sv,rr in zip(supps,opts):
  v=[u[i]for i in sv];bit=sum(1<<j for j in v);kk=[bit if j in v else 0 for j in range(n)]
  ed=[]
  for rs in rr:
   row=[0]*n
   for i,j in enumerate(v):row[j]=sum(1<<v[k]for k in B(rs[i]))
   assert all(((row[j]>>i)&1)==((row[i]>>j)&1)for i in range(n)for j in range(i))
   ed.append(row)
  info.append((kk,ed))
 spectrum=collections.Counter()
 for I in itertools.combinations(range(4),3):
  for ids in itertools.product(range(3),repeat=3):
   ed=base[:];kb=k[:];fail=False
   for index,ident in zip(I,ids):
    kk,bs=info[index];current=bs[ident]
    if any((a^b)&c&d for a,b,c,d in zip(ed,current,kb,kk)):fail=True;break
    ed=[a|b for a,b in zip(ed,current)];kb=[a|b for a,b in zip(kb,kk)]
   if fail:spectrum['inconsistent']+=1;continue
   if any((ed[i]&ed[j]).bit_count()>2-((ed[i]>>j)&1)for i,j in itertools.combinations(range(n),2)):
    spectrum['excess common neighbors']+=1;continue
   spectrum['survives']+=1
 print('shared cores 640 -> 3 for each of four partners, triples:',dict(spectrum))
 assert sum(spectrum.values())==108 and spectrum['survives']==0
 print('PASS: all-rank fixed 016 <=2 low collisions, >=18 additional 036')
if __name__=='__main__':conclude()
