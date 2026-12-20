"""Integer replay of the all-three-free pure-axis exclusion. Reuse only the public
root flow states from replay_pure_A.py, not a numerical optimizer or a graph search."""
from replay_pure_A import chart, edge, E
from itertools import combinations, permutations, combinations_with_replacement, product
from collections import Counter,defaultdict
from pathlib import Path
import json
CODES=[182715067048,182715065000,182715066010,182715066016]
def matrices():
 row=[r for r in product(range(3),repeat=4)if sum(r)==2]
 return [M for M in product(*[[r for r in row if r[i]==0]for i in range(4)])if all(sum(r[i]for r in M)==2 for i in range(4))]
MS=matrices()
assert len(MS)==42
def verify(J):
 code=J['code'];k,ch,rest,F,ax,tar,dom,arc=chart(code)
 fixed=tuple(ax[:4]);tri=tuple(sorted(set(range(7))-set(fixed)))
 states=[s for vv in dom.values() for s in vv]
 assert len({(h,z)for h,z,_,_ in states})==len(states)
 tests=[(i,j)for j in range(21)for i in range(j)if not set(E[j])&set(E[i])]
 mu=dict(J['mu']);l=dict(J['l']);assert len(tests)==105 and all(y<=0 for y in l.values())
 sc=J['scale'];F0=lambda gr,n:gr.get(n,0)
 def rootcost(state):
  h,z,d,ma=state
  w=mu.get(h,0)
  for a in range(k):
   i0=21+a*len(rest); j0=21+k*len(rest)+a*k
   if h in ch:w-=z[a]*sum(mu.get(i0+i,0)*F[v][ch.index(h)]for i,v in enumerate(rest))
   else:w+=z[a]*mu.get(i0+rest.index(h),0)
   w+=(z[a]+7*(h==ch[a]))*sum(mu.get(j0+j,0)*z[j]for j in range(k))
  return w-sum(v*((ma[i]+int(h==i))*d[j]+ma[j]*d[i])for idx,v in l.items()for i,j in(tests[idx],))
 rc=[rootcost(s)for s in states]
 L=4*sum(mu.get(i,0)for i in range(21))-16*sum(l.values());red=sum(min(0,sc+x)for x in l.values());pairs=list(combinations(range(6),2))
 for T,idx,S in zip(tri,J['idx'],J['s']):
  axis=fixed+tuple(q for q in tri if q!=T);tar=tuple(edge(T,v)for v in axis)
  M=[r+(0,0)for r in MS[idx]]+[(0,0,0,0,2,0),(0,0,0,0,0,2)]
  blocks=[{i}for i in range(6)]
  for i,r in enumerate(M):
   for j,q in enumerate(r):
    if not q:continue
    a=next(x for x in blocks if i in x);b=next(x for x in blocks if j in x)
    if a!=b:a.update(b);blocks.remove(b)
  pay={tuple(tuple(y)if isinstance(y,list)else y for y in key):v for key,v in S}
  def residue(s,t,i,j):
   direct,path=(M[i][j],2*(i==j))if s else(2*(i==j),M[j][i]if t==1 else M[i][j])
   return 8-3*direct-path
  for key,value in pay.items():
   a=key[1:]
   if key[0]=='one':L+=4*value
   elif key[0]=='two':L+=value*residue(*a)
   elif key[0]=='near':i,j=a;L+=(M[i][j]+M[j][i])*value
   else:assert key[0]in('far','forbid')
  far=set()
  for j,(h,z,d,_)in enumerate(states):
   p=tuple(d[v]for v in tar)
   if h in tar:
    i=tar.index(h);f=list(p);f[i]-=1
    if sorted(f)==[0,0,0,0,0,1]:key=('near',i,f.index(1))
    else:key=('forbid',)
   else: key=('far',h,p);far.add((h,p))
   rc[j]+=pay.get(key,0)
  for vv in product(pairs,repeat=3):
   x,y,z=vv;c=Counter(x+y+z)
   if any(sum(c[i]for i in a)!=len(a)for a in blocks):continue
   h=edge(axis[x[0]],axis[x[1]]);c=Counter(y+z);p=tuple(c[i]for i in range(6))
   if(h,p)not in far:continue
   w=-pay.get(('far',h,p),0)+sum(pay.get(('one',q,*Q),0)for q,Q in enumerate(vv))
   w+=sum(pay.get(('two',a,b,i,j),0)for a,b in combinations(range(3),2)for i,j in product(vv[a],vv[b]))
   red+=min(0,-w)
 red+=sum(min(0,-v)for v in rc); L+=60*red
 assert L==J['n'] and L>(J['hmin']-1)*sc,(J['code'],J['idx'],L,J['n'],sc)
 return L,sc
def universe(Js):
 allfree={i for i,m in enumerate(MS)if all(2 in r for r in m)}
 assert len(allfree)==9
 for code in CODES:
  k,ch,re,F,ax,tar,dom,ar=chart(code);defect=ax[:4];tri=set(range(7))-set(defect)
  assert all((s,t)in ar for s in tri for t in defect)
  chars=[]
  for v in permutations(range(4)):
   pe={i:i for i in tri};pe.update({i:defect[v[j]]for j,i in enumerate(defect)})
   if all((pe[i],pe[j])in ar for i,j in ar):chars.append(v)
  seen=set();triple=set()
  for J in Js:
   if J['code']!=code:continue
   ids=J['idx']
   assert all(i in allfree for i in ids)
   if len(ids)==1:
    M=MS[ids[0]]
    for g in chars:
     for X in(M,tuple(zip(*M))):
      seen.add(MS.index(tuple(tuple(X[g[i]][g[j]]for j in range(4))for i in range(4))))
   else:
    assert len(ids)==3
    # W1/W2 are unnamed. Reversing their order on any marked axis just
    # transposes M and switches the last two entries of that shell's word.
    for ts in product(*[[i,MS.index(tuple(zip(*MS[i])))]for i in ids]):
     triple.update(permutations(ts))
  if code!=CODES[0]:assert seen==allfree
  else:
   assert len(seen)==3 and all(list(r).index(2)!=i for m in [MS[i]for i in seen]for i,r in enumerate(m))
   assert triple==set(product(allfree-seen,repeat=3))
   print('A: three double transpositions excluded singly;',len(triple),'ordered triples of the six four-cycles covered.')
def rows(n):
 out=[]
 for g in range(232):
  d=n+9*g-2079;K=9*(2*n-2772-8*g)
  if min(d,K)<0:continue
  iso=max(t for t in range(100)if 3*t-2*(t//2)<=g)
  for v in range(K//12+1):
   u=d+v
   for j in range(min(iso,2*u//9)+1):
    for k in range(iso-j+1):
     y=min(99,(3*d+4*v-9*j-2*k)//3);x=max(j+k,99-y)
     if x>99:continue
     for t in range(min(x,2*g//3)+1):
      i=min(t,iso,2*g-3*t)
      if i<j+k:continue
      if 14*x-7*t-i-4*j-3*k+12*v+2*u<=K:
       out.append((g,v));break
     else:continue
     break
    else:continue
    break
 return out
if __name__=='__main__':
 occ=[json.loads(s)for s in Path('cert_multi_free.jsonl').read_text().splitlines()]
 for x in occ:
  h,s=verify(x);assert x['hmin']>=6;print(x['code'],x['idx'],x['hmin'],h,s,flush=True)
 universe(occ)
 assert not rows(1632)
 print('n=1632: zero outer profiles. No conclusion about existence of the 99-graph.')
