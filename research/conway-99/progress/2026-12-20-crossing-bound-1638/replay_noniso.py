"""Integer-only replay: pure axes with any number of fixed labels."""
from itertools import product,combinations,permutations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
E=list(combinations(range(7),2));ES={p:i for i,p in enumerate(E)}
def edge(i,j):return ES[tuple(sorted((i,j)))]
@lru_cache(None)
def chart(code):
 M=[(1<<i)|(1<<j)for i,j in E];arc=set();g=[set()for _ in range(7)];tail=[-1]*21;head=[-1]*21
 par=list(range(14));trees=[[]for _ in range(14)];ch=[]
 def root(x):
  while par[x]!=x:x=par[x]
  return x
 for j in range(1,7):
  for i in range(j):
   a=(code>>(j*(j-1)+2*i))&3;e=edge(i,j)
   if not a:g[i].add(j);g[j].add(i);continue
   x,y=(i,j)if a==1 else(j,i);arc.add((x,y));y+=7;tail[e]=x;head[e]=y
   u,v=root(x),root(y)
   if u==v:ch.append(e)
   else:par[u]=v;trees[x].append((y,e));trees[y].append((x,e))
 k=len(ch);rest=[j for j in range(21)if j not in ch];F=[[0]*k for _ in E]
 for i,e in enumerate(ch):
  x,y=tail[e],head[e];pa={x:(x,-1)};B=[x]
  for p in B:
   for q,b in trees[p]:
    if q not in pa:pa[q]=(p,b);B.append(q)
  F[e][i]=1;sg=-1
  while y!=x:y,b=pa[y];F[b][i]=sg;sg=-sg
 states=[]
 for z in product((-1,0,1),repeat=k):
  w=[sum(u*v for u,v in zip(z,f))for f in F]
  if max(map(abs,w))>1:continue
  for h in range(21):
   if w[h]!=-(tail[h]>=0):continue
   if any(j!=h and M[j]&M[h] and w[j]!=0 and(w[j]<0 or(tail[j]!=tail[h]and head[j]!=head[h]))for j in range(21)):continue
   d=tuple(2*(h==j)+int(not(M[j]&M[h]))+w[j]for j in range(21))
   mate=tuple(2*(h==j)+(w[j]if head[j]==head[h]else 0)for j in range(21))
   states.append((h,z,d,mate))
 return k,ch,rest,F,states,g,arc
def verify(J):
 code=J['code'];k,ch,rest,F,states,g,arc=chart(code)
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
 for (T,mat),S in zip(J['marks'],J['s']):
  moving=tuple(j for j in range(7)if (T,j)in arc);fixed=tuple(sorted(g[T]))
  assert len(moving)+len(fixed)==6
  axis=moving+fixed;tar=tuple(edge(T,v)for v in axis);nc=len(moving)
  assert len(mat)==nc and all(len(r)==nc and sum(r)==2 and r[i]==0 for i,r in enumerate(mat))
  assert all(sum(r[i]for r in mat)==2 for i in range(nc))
  M=tuple(tuple(mat[i][j]if max(i,j)<nc else 2*int(i==j)for j in range(6))for i in range(6))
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
if __name__=='__main__':
 rows=[json.loads(s)for s in Path('cert_noniso.jsonl').read_text().splitlines()]
 for J in rows:
  n,u=verify(J);print(J['code'],J['marks'],J['hmin'],n,u)
 assert [(r['code'],r['hmin'])for r in rows]==[(595434318376,8),(182715033242,10),(595434316456,10)]
 # One covered-root chart fixes the marked high axis just by its clean degree;
 # enumerate every 3x3 loopless matrix with row and column sums two.
 row=[r for r in product(range(3),repeat=3)if sum(r)==2]
 mm=[M for M in product(*[[r for r in row if r[i]==0]for i in range(3)])if all(sum(r[i]for r in M)==2 for i in range(3))]
 assert len(mm)==3
 for J in rows:
  (T,M),=J['marks'];k,ch,re,F,states,g,arc=chart(J['code']);assert len(g[T])==3 and all((T,j)in arc for j in set(range(7))-{T}-g[T])
  M=tuple(map(tuple,M));free={m for m in mm if all(2 in r for r in m)}
  assert free=={M,tuple(zip(*M))} and all(not any(2 in r for r in m)for m in set(mm)-free)
 print('Each low chart has either a certified free 3-moving axis or M=6 on its opposite side.')
 # Compare the m3-free high axis jointly with the degree-two pure axis at 5.
 # Iterate labelled matrices themselves; do not use the generating solver's orbits.
 jr=[json.loads(s)for s in Path('cert_noniso_pair.jsonl').read_text().splitlines()]
 c=595434318376;T=3;L=5;_,_,_,_,_,g,ar=chart(c);moving=sorted(j for j in range(7)if(L,j)in ar)
 assert len(moving)==4 and len(g[L])==2
 for j in jr:
  assert j['code']==c and j['hmin']>=10 and [t for t,m in j['marks']]==[T,L]
  n,s=verify(j); print('two-axis',j['marks'][1][1],n,s)
 row=[r for r in product(range(3),repeat=4)if sum(r)==2]
 mm={M for M in product(*[[r for r in row if r[i]==0]for i in range(4)])if all(sum(r[i]for r in M)==2 for i in range(4))}
 assert len(mm)==42
 def orbit(p,M):return tuple(tuple(M[p[i]][p[j]]for j in range(4))for i in range(4))
 A=set()
 for p in permutations(range(7)):
  if p[T]!=T or p[L]!=L or not all((p[i],p[j])in ar for i,j in ar):continue
  v=[moving.index(p[i])for i in moving]
  for j in jr:
   m=tuple(map(tuple,j['marks'][1][1]))
   assert j['marks'][0]==rows[0]['marks'][0]
   for z in(m,tuple(zip(*m))):A.add(orbit(v,z))
 assert A=={m for m in mm if sum(2 in r for r in m)>=2}and len(A)==21
 print('First chart: degree-three axis free implies f<=1 at the other tested axis for every h<=9.')
