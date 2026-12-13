"""Apply only the edge list, recomputing ordinary and exceptional fullness."""
from check import *
from right import sig
from collections import defaultdict
assert __debug__
data=[]
assert sha256(Path('right.json').read_bytes()).hexdigest()=='56a1390e7f332813177eb069593891aab1338eeac15dcfaf8cbd15105f5eef2a'
tab,marks=json.loads(Path('right.json').read_text())
extra={(k,tuple(map(tuple,row))):j for j,(k,row)in enumerate(tab)}
assert len(extra)==98 and set(k for k,s in extra)=={15}
assert {v for q,v in marks if not q[6]}==set(range(98))
def solve(L):
 b,h=profile(L)
 pts,E,o,R=getrows(L)
 k=b.index(1)
 hole={i:tuple((x[j]-x[k]*b[j])%3 for j in range(6)if j!=k)for i,x in enumerate(Hill)if L>>i&1}
 assert len(hole)==11
 idx={p:i for i,p in enumerate(pts)}
 gate=geom(L)
 rows=json.loads(Path(str(L)+'.json').read_text())
 stats=Counter();remain=Counter();hits=Counter()
 for i,word,tag,H,Z,fail,dpass in rows:
  r=list(map(int,word))
  assert H==[t for t in range(66)if r[t]==1] and Z==[t for t in range(66,77)if r[t]==2]
  assert all((r[a],r[b])!=(1,1)for a,b in E)
  marks={}
  for t in H+Z:
   table,poss=gate[t]
   status=tuple((v+8-sum(r[j]for j in c))%3 for q,c,v in table)
   assert len(status)==40
   marks[t]=status
  misses=[t for t in H if marks[t]not in gate[t][1]]
  may=[t for t in Z if marks[t]in gate[t][1]]
  assert misses==fail and may==dpass
  assert tag==('reject'if misses else('liveB'if H else'no46'))
  stats[tag]+=1
  if not misses:
   assert all(not any(marks[t])for t in H+may)
   stats['Dopt']+=len(may)
   stats['ordinary possible fullness']+=len(H)
   # Every possible extra signature is nonzero, and none has h=9.
   assert all(any(r0 and n for _,_,r0,n in s)for k0,s in extra)
   continue
  for label,a in sorted(hole.items()):
   if any(dot(pts[t],a)for t in misses):continue
   candidates=[]
   for t in misses:
    entry=sig(Counter((v,int(bool(dot(q,a))),u)for (q,c,v),u in zip(gate[t][0],marks[t])))
    ix=extra.get((15,entry))
    if ix is None:break
    candidates.append(ix)
   if len(candidates)!=len(misses):continue
   assert len(misses)==5 and H==misses
   chosen=set(pts[t]for t in H)
   witness=[]
   for p,q in combinations(sorted(chosen),2):
    u,v=norm(add(p,q)),norm(add(p,q,-1))
    if any(dot(x,a)for x in(p,q,u,v)):continue
    if (h[u],h[v])==(18,15):u,v=v,u
    if (h[u],h[v])==(15,18)and r[idx[u]]==0:
     assert (h[p],h[q],h[u],h[v])==(15,15,15,18)
     assert (15+30)+(15+30)+(15+24)+(18+24)==117+3*18
     witness.append([p,q,u,v])
   assert len(witness)==4
   hits.update([i])
   data.append([L,i,label,a,H,candidates,witness])
   remain[len(H),len(witness)]+=1
   print('NEW',L,i,label,a,H,candidates,'LINES',len(witness))
 print('SUMMARY',L,len(rows),sorted(stats.items()),sorted(remain.items()))
 assert len(hits)==6 and all(n==1 for n in hits.values())
 assert stats['liveB']==132 and stats['no46']==11
if __name__=='__main__':
 for L in orbits():solve(L)
 assert len(data)==12
 raw=(json.dumps(data,separators=(',',':'))+'\n').encode()
 if Path('new.json').exists():assert Path('new.json').read_bytes()==raw
 else:Path('new.json').write_bytes(raw)
 print('END',len(data),sha256(raw).hexdigest())
