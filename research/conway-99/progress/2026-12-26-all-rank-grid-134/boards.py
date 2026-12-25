from fields import *
from stars import star
from itertools import combinations_with_replacement as cr
def reprm(n,e,w):
 from itertools import permutations
 ed={t:i for i,t in enumerate(e)};perms=[]
 deg=[sum(i in t for t in e)for i in range(n)]
 seed=[i for i in range(len(e))if w[i].count(1)==1 and w[i].count(0)==len(w[0])-1];idx=[next(i for i in seed if w[i][a]==1)for a in range(len(w[0]))]
 for p in permutations(range(n)):
  if any(deg[i]!=deg[v]for i,v in enumerate(p)):continue
  ee=[tuple(sorted((p[a],p[b])))for a,b in e]
  if all(t in ed for t in ee):perms.append(tuple(w[ed[ee[i]]]for i in idx))
 def can(g):
  return min(tuple(tuple(form(g,i,j)for j in s)for i in s)for s in perms)
 return can

def filterstar(E,g,P):
 S=list(E);vv=sorted(set(sum((list(q)for q in E),[])));midx={t:V.index(t)for t in E};Pr=[set(m)for m in P];heads={};map0={}
 for i in vv:
  X=sorted(t for t in S if i in t);W=[E[t]for t in X];G=tuple(tuple(form(g,a,b)for b in W)for a in W)
  Q=star(len(X)).get(G,set())
  if not Q:return
  m=[[tuple(sorted(tuple(dot(v,w)for w in W)for v in m))for m in P[midx[t]]]for t in X]
  for t,l in zip(X,m):map0[i,t]=dict(zip(P[midx[t]],l))
  heads[i]=(X,set(Q))
 changed=True
 while changed:
  changed=False
  for i,(X,Q)in heads.items():
   pp=[{map0[i,t][m]for m in Pr[midx[t]]}for t in X]
   Q0={q for q in Q if all(x in v for x,v in zip(q,pp))}
   if not Q0:return
   if len(Q0)!=len(Q):heads[i]=(X,Q0);changed=True
   for j,t in enumerate(X):
    l={q[j]for q in Q0};z=midx[t];o={m for m in Pr[z]if map0[i,t][m]in l}
    if len(o)<len(Pr[z]):Pr[z]=o;changed=True
 return Pr,heads,map0

def board_dom(E,g,P):
 out=filterstar(E,g,P)
 if not out:return
 Pr,H,MP=out;k=len(g);ix=list(cr(range(k),2));F=[u for u in product(range(-3,4),repeat=k)if u>tuple([0]*k) and form(g,u,u)==2];Ti={t:i for i,t in enumerate(V)}
 q=[];goal=[7*g[i][j]for i,j in ix]+[2]*(14*len(F));maps=[];ii0=len(ix)
 for i,x in enumerate(Pr):
  m=[];t=V[i]
  for b in sorted(x):
   a=[sum(z[h]*z[j]for z in b)for h,j in ix];c=[0]*(14*len(F))
   for r in t:
    for j,u in enumerate(F):
     for l,s in enumerate((1,-1)):c[r*2*len(F)+2*j+l]=sum(dot(z,u)==s for z in b)
   m.append(tuple(a+c))
  q.append(m);maps.append(sorted(x))
 si=sorted(range(21),key=lambda t:len(q[t]));Q=[q[t]for t in si];M=[maps[t]for t in si];gd=list(goal)
 # mask states per direction, update along the search only on missing cells
 sv={i:[set()for _ in range(21)]for i in H};ht={i:len(p)for i,(x,p)in H.items()};here=[]
 for idx,tidx in enumerate(si):
  t=V[tidx];bb=[]
  for m in M[idx]:
   aa=[]
   for v in t:
    if v not in H or t not in E:continue
    X,heads=H[v];j=X.index(t);s=MP[v,t][m]
    aa.append((v,sum(1<<h for h,row in enumerate(sorted(heads))if row[j]==s)))
   bb.append(aa)
  here.append(bb)
 lo=[tuple(sum(min(v[t]for v in m)for m in Q[i:])for t in range(len(goal)))for i in range(22)];hi=[tuple(sum(max(v[t]for v in m)for m in Q[i:])for t in range(len(goal)))for i in range(22)]
 root=tuple((1<<ht[i])-1 if i in ht else 0 for i in range(7));GDD=tuple(goal);t0=[idx for idx,n in enumerate(Q)if len(n)>1]
 def dfs(i,rest,ms,sol):
  if any(a>v or v>b for a,b,v in zip(lo[i],hi[i],rest)):return
  if i==21:
   yield tuple(maps[t][sol[si.index(t)]]for t in range(21));return
  for j,v in enumerate(Q[i]):
   m=list(ms)
   for a,x in here[i][j]:m[a]&=x
   if all(m[a]for a,x in here[i][j]):yield from dfs(i+1,tuple(a-b for a,b in zip(rest,v)),tuple(m),sol+(j,))
 yield from dfs(0,GDD,root,())
