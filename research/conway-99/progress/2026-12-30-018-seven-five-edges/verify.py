"""All proof decisions are integer, without an optimizer, tolerances or a branch budget."""
import base64,hashlib,json,runpy,zlib
from itertools import permutations,combinations
from pathlib import Path
from collections import defaultdict
P=Path(__file__).resolve().parent
assert hashlib.sha256((P/'cores.json').read_bytes()).hexdigest()=='1725f9d37c8befe2ac0491aee1aeb5f8f485ded0084ec0f00b1df6764140dd0d'
S,X,L=json.loads(zlib.decompress(base64.b64decode(''.join(p.read_text().strip() for p in sorted(P.glob('prices.*.b64'))))))
M=runpy.run_path(str(P/'model.py'));globals().update({k:v for k,v in M.items()if not k.startswith('_')})
checks=nc=0;gap=None
def prove(cols,rhs,tab):
 global nc,checks,gap
 assert isinstance(tab,list)
 if not cols: assert (rhs==[-1] or rhs[0]>0) and tab==[];return
 y=dict(tab);assert len(y)==len(tab)and all(type(i)==type(t)==int and 0<=i<len(rhs)for i,t in tab)
 v=sum(rhs[i]*t for i,t in tab);assert v<0 and all(sum(y.get(i,0)*w for i,w in c)>=0 for c in cols)
 gap=-v if gap is None else min(gap,-v);checks+=1;nc+=len(cols)
Hs=hosts();open12=set();assert len(Hs)==5
for i,a in enumerate(Hs):
 for j,(b,ax)in enumerate(expand(a)):
  t=S[str(i)+'/'+str(j)]
  if t is None:open12.add((i,j));continue
  prove(*model12(b,ax),t)
assert open12=={(4,j)for j in (1,2,3,4)}
print('12-site',30-len(open12),'closed',len(open12),'remaining',flush=True)
def survives(ci,dhz):
 b=columns0(tuple(C[ci]))[0];d,h,z=dhz
 # Explicit re-rooting: the two positive privates of f have one H neighbor each.
 fi=[i for i in bits(z)if not(h>>i&1)]
 r=[next(i for i in bits(h)if b[j]>>i&1)for j in fi]
 for pp in permutations(bits(d)):
  for hh in permutations(bits(h)):
   order=pp+hh+(18,);a=[b[i]+((z>>i&1)<<18)for i in range(18)]+[z]
   host=tuple(sum((a[i]>>j&1)<<l for l,j in enumerate(order))for i in order)
   if host not in Hs:continue
   ai=Hs.index(host);nb=[j for j in range(4,7)if host[7]>>j&1];miss=next(j for j in range(4,7)if j not in nb);src=nb+[miss,miss]
   for j,ij in enumerate(combinations(range(4),2)):
    if sorted(order[src[u]]for u in ij)==sorted(r)and (ai,j)in open12:return True
 return False
op=[];num=0
for ci in range(26):
 rr=[a for a in run(ci)if survives(ci,a)];assert rr==last(ci);nr=len(rr);num+=nr
 keys=['/'.join(map(str,a))for a in rr];assert list(X[ci])==keys
 op.append([s for s in keys if X[ci][s]is None])
 for a,s in zip(rr,keys):
  if X[ci][s]is not None:prove(*model(tuple(C[ci]),a),X[ci][s])
assert num==848 and list(map(len,op))==[0]*12+[2]+[0]*5+[8]+[0]*7
print('19-site',num,'remaining',sum(map(len,op)),flush=True)
O,tr=twoboards(op);assert(len(O),len(tr))==(20,136);cn={id(x):canon(x)for x in O};G=defaultdict(list)
for i,(x,y,*_)in enumerate(tr):G[tuple(sorted((cn[id(x)],cn[id(y)])))].append(i)
reps=[g[0]for g in G.values()];assert reps==[0,8,9,17,25]and len(L)==len(reps);u=[]
for j in reps:
 x,y,U,f,g,k=tr[j];bb,_,_=simple(U,f,g,k);aa=collect(U,bb)if bb else []
 cert=L[str(j)];assert [list(a)for a in aa]==[w for w,val in cert];u.append(len(aa))
 for a,(_,val)in zip(aa,cert):prove(*outer(x,y,a,f,g,k),val)
print('PASS roots',len(O),'joint',len(tr),'relabel classes',list(map(len,G.values())),'complete crossing boards',u,'all integer witnesses',checks,'columns',nc,'minimum strict gap',gap,flush=True)
