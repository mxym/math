from collections import Counter,defaultdict
import ast,gzip,json,math,itertools
def gen(profiles,vals,primary,rows):
 global V
 V=vals
 geo={k:{i:set(s)for i,s in g.items()}for k,g in profiles.items()}
 tg=genprops(geo)
 def chk(z,n,cap,ix=None,S=0):
  ids,x,y=n;P=[*x,*[({j:-c for j,c in row.items()},-t)for row,t in x],*y]
  a=Counter();c0=0;seen=set()
  for k,c in z:
   assert isinstance(k,int) and isinstance(c,int) and 0<=k<len(P) and c>0 and k not in seen;seen.add(k);r,t=P[k]
   c0+=c*t
   for j,cc in r.items():a[j]+=c*cc
  if ix is not None:a[ix]-=S
  debt=-sum(min(0,a[j])*v for j,v in enumerate(cap))
  assert c0+debt<S
 def dom(g):return (len(g),sum(len(s) for zz in g.values()for s in zz.values()))
 assert len(primary)==1 and len(primary[0])==93
 for k in primary:
  geo=stabilize(geo,tg);assert dom(geo)==(466,27584)
  for st,z in k.items():
   at,x=ast.literal_eval(st);n=matrix(at,x,geo[at,x]);cap=[x[s[0]]if len(s)==2 else 231 for s in n[0]];chk(z,n,cap);del geo[at,x]
 exp=[(373,18067),(372,13859),(371,13805)]
 for step,want in zip(rows,exp,strict=True):
  geo=stabilize(geo,tg);assert dom(geo)==want
  for st,cases in step.items():
   at,x=ast.literal_eval(st);g=geo[at,x];n=matrix(at,x,g);ids=n[0];cap=[x[s[0]]if len(s)==2 else 231 for s in ids]
   if cases[0][0]=='profile':
    assert len(cases)==1;chk(cases[0][1],n,cap);del geo[at,x];continue
   seen=set()
   for ix,S,z in cases:
    assert S>0 and ix not in seen and len(ids[ix])==2;seen.add(ix);chk(z,n,cap,ix,S)
    i,u=ids[ix];g[i].remove(u)
  geo={a:g for a,g in geo.items()if all(g[j]for j,v in enumerate(a[1])if v)}
 assert dom(geo)==(371,13800)
 pre={a:{j:set(s)for j,s in g.items()}for a,g in geo.items()}
 geo=stabilize(geo,tg);assert dom(geo)==(371,13799)
 print('PASS physical A2 and triangle flags: 93 whole-profile inequalities, integer site certificates',sum(len(t)for s in rows for t in s.values()),'remaining',dom(geo))
 return pre

def matrix(at,x,gg,keep=None):
 ar=V[at];cols=[j for j in range(len(ar))if x[j]]; ids=[];by=defaultdict(list);ts={}
 for j in cols:
  for u in sorted(gg[j]):
   if keep is not None and (j,u)not in keep:continue
   by[j].append((len(ids),u));ids.append((j,u))
 n=len(ids)
 for tri in itertools.combinations_with_replacement(cols,3):
  y=Counter(tri)
  if all(x[j]>=v for j,v in y.items()):ts[tri]=len(ids);ids.append(tri)
 eql=[];iq=[];E={};W={}
 def cc(*chunks):
  d=Counter()
  for v,ls in chunks:
   for k,c in ls.items():d[k]+=c*v
  return {k:c for k,c in d.items()if c}
 for i in cols:
  eql.append(({h:1 for h,u in by[i]},x[i]))
  for j in cols:
   E[i,j]={h:u[j]for h,u in by[i]if u[j]}
   for k in cols:
    W[i,j,k]={h:u[j]*(u[k]-(j==k)) for h,u in by[i]if u[j]*(u[k]-(j==k))}
 for j,k in itertools.combinations_with_replacement(cols,2):
  if j!=k:eql.append((cc((1,E[j,k]),(-1,E[k,j])),0))
  # all common-centre walks, summed over (unordered) colors of end sites.
  eql.append((cc((1,E[j,k]),*((1,W[i,j,k])for i in cols)),2*x[j]*(x[k]-(j==k))))
  tr={}
  for i in cols:
   tri=tuple(sorted((i,j,k)))
   if tri in ts:tr[ts[tri]]=math.prod(math.factorial(c)for c in Counter(tri).values())
  eql.append((cc((1,tr),(-1,E[j,k])),0))
 for tri,idx in ts.items():
  a,b,c=tri;m=math.prod(math.factorial(v)for v in Counter(tri).values());t={idx:m}
  ps=[(a,b,c),(b,c,a),(c,a,b)]
  ntrip=x[a]*(x[b]-(a==b))*(x[c]-(c==a)-(c==b))
  # exactly one edge only, centered wedges, and independent triples nonnegative.
  for i,j,k in ps:iq.append((cc((1,t),(-1,W[i,j,k])),0))
  for i,j,k in ps:
   da=x[k]-(k==i)-(k==j)
   iq.append((cc((1,W[i,j,k]),(1,W[j,i,k]),(-da,E[i,j]),(-1,t)),0))
  iq.append((cc((1,t),*((x[k]-(k==i)-(k==j),E[i,j])for i,j,k in ps),*((-1,W[i,j,k])for i,j,k in ps)),ntrip))
 return ids,eql,iq

def genprops(old):
 from collections import Counter,defaultdict
 targets={}
 for (at,x),G in old.items():
  a,t=at;vs=V[at]
  for j in G:
   i=vs[j]
   for u in G[j]:
    targ=[]
    for n in (-3,-2,-1,0,1,2,3):
     a0=a+n;h=(a0+4)//9;aa=a0-9*h;kk=(abs(aa),t+23*n*n+2*n*(7*i+2*a)-22*a0*h+99*h*h)
     if kk not in V:continue
     for sg in ([1,-1]if aa==0 else[1 if aa>0 else -1]):
      if n==0 and sg==1:continue
      vs1=V[kk];nn={sg*(z-n+h):q for z,q in zip(vs,u)if q};dd={sg*(z+h):p-q-(k==j)for k,(z,p,q)in enumerate(zip(vs,x,u))if p-q-(k==j)};i1=sg*(i+3*n+h)
      if i1 not in vs1 or (set(nn)|set(dd))-set(vs1):targ.append(None);continue
      lo=tuple(nn.get(z,0)for z in vs1);x1=tuple(nn.get(z,0)+dd.get(z,0)+(z==i1)for z in vs1);targ.append((kk,x1,vs1.index(i1),lo))
    targets[at,x,j,u]=targ
 return targets
def stabilize(geo,tg):
 while True:
  sig={(at,x,j,u)for (at,x),gg in geo.items()for j,us in gg.items()for u in us}
  rm={w for w in sig if any(v not in sig for v in tg[w])}
  if not rm:break
  for at,x,j,u in rm:geo[at,x][j].discard(u)
  geo={a:g for a,g in geo.items()if all(g[j] for j,v in enumerate(a[1])if v)}
 return geo
