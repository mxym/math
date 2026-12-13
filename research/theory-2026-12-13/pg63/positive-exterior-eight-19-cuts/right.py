"""All possible right-section signatures, on the literal 22 presentations."""
from frames import *
from collections import defaultdict
def sig(h):
 return tuple(sorted((s,t,r,m)for (s,t,r),m in h.items()))
def hgram(X):
 return [[sum(x[i]*x[j]for x in X)%3 for j in range(6)]for i in range(6)]
def right():
 R=inputs()
 out=[];options=defaultdict(set);tally=Counter();seen=Counter()
 for (g,m),(X,W,V,Z)in R.items():
  if not Z-X:continue
  sets={p:{x for x in X if not dot(p,x)}for p in P}
  if len(W)==8:
   assert hgram(X)==hgram(Z&X)
  for z in sorted(Z-X):
   sec=[(x,y)for x in sorted(X)for y in sorted(X)if x!=y and any(norm(add(x,y,t))==z for t in (1,-1))]
   seen[(len(W),len(sec))]+=1
   for a,b in sec:
    canon=a in Z
    assert canon==(b in Z)
    qset=[q for q in P if not dot(q,b)]
    R0={q:len(sets[q]-{a})%3 for q in qset}
    Qh=tuple(Counter(R0.values())[t]for t in range(3))
    assert (Qh==(121,0,0))==canon
    # n restricts the first hyperplane to the second.
    for n in qset:
     K=sets[n]-{a}
     if dot(n,a)or len(K)not in(9,15):continue
     # One projective direction of a pencil modulo n corresponds to
     # three actual cuts q in the right section, all with equal residue.
     if any(R0[q]!=R0[norm(add(q,n))]for q in qset if q!=n):
      tally[len(W),len(K),canon,'reject']+=1;continue
     ctr=Counter((len(K&sets[q]),int(bool(dot(q,a))),R0[q])for q in qset if q!=n)
     assert all(v%3==0 for v in ctr.values())
     s=sig({k:v//3 for k,v in ctr.items()})
     assert sum(e[-1]for e in s)==40
     tally[len(W),len(K),canon,Qh]+=1
     if not canon:options[len(K)].add(s)
     out.append((g,m,P.index(z),P.index(a),P.index(b),P.index(n),canon,s))
 print('SECANTS ordered',sorted(seen.items()))
 print('MARKS',sorted(tally.items(),key=repr))
 print('EXTRA types',[len(options[i])for i in (9,15)])
 print('CONTROL canonical and noncanonical',*(next((w[:7]for w in out if w[6]==t))for t in (True,False)))
 tab=sorted({(k,s)for k in options for s in options[k]})
 ids={k:i for i,k in enumerate(tab)}
 marked=[[list(w[:7]),-1 if w[6]else ids[len([x for x in R[w[:2]][0]if not dot(x,P[w[5]])])-1,w[7]]]for w in out]
 raw=(json.dumps([tab,marked],separators=(',',':'))+'\n').encode()
 print('RIGHT',len(tab),len(marked),sha256(raw).hexdigest())
 if Path('right.json').exists():assert Path('right.json').read_bytes()==raw
 else:Path('right.json').write_bytes(raw)
if __name__=='__main__':right()
