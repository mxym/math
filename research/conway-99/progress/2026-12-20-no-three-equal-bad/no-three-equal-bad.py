import itertools as it,collections,numpy as np
S=list(it.permutations(range(4)))
def a(c):
 xs=[6*i+3*sg+d for i in range(3) for sg in range(2)for d in range(3)if d!=c]
 X=[xs[4*i:4*i+4]for i in range(3)]
 rows=[]
 for b,h in it.product(S,repeat=2):
  r=tuple(tuple((X[0][i],X[1][b[i]],X[2][h[i]]))for i in range(4))
  if any(len({v%3 for v in w})!=2 for w in r):continue
  rows.append(r)
 return rows

CUBE=[a(i)for i in range(3)]
perms=list(it.permutations(range(3)))
def maps():
 for pi,ss in it.product(perms,it.product(range(2),repeat=3)):
  yield tuple(6*pi[v//6]+3*((v//3%2)^ss[v//6])+v%3 for v in range(18))
M=list(maps())
def normalized(row,pi):
 q=[tuple(sorted(pi[v]for v in x))for x in row]
 return tuple(sorted(q))
char=[[tuple(sorted(u))for u in C]for C in CUBE]
GAct=[[[{u:i for i,u in enumerate(C)}[normalized(r,pi)]for r in C]for pi in M]for C in char]
def loctypes(c,inds,g):
 seen=set()
 for v in inds:
  if v in seen:continue
  orb={GAct[c][k][v]for k in g};seen|=orb
  yield v,[k for k in g if GAct[c][k][v]==v]
def triwords(o):
 for i,g in loctypes(0,range(240),range(48)):
  if o!=i:continue
  for j,h in loctypes(1,range(240),g):
   for k,t in loctypes(2,range(240),h):yield i,j,k
def coreclasses():
 return list(loctypes(0,range(240),range(48)))
def prep():
 Z=[]
 for c in range(3):
  cc=[]
  for org in char[c]:
   cov=sum(1<<(18*v+w)for r in org for v,w in it.combinations(r,2)if v%3==w%3)
   side=tuple(next(e for e in range(3)if sum(v%3==e for v in r)==1)for r in org)
   masks=tuple(sum(1<<v for v in r)for r in org)
   # For r, forbidden additional shared-P contributions from a mate or cross A site.
   fail=[];single=[]
   for r in org:
    nn=[2-int(p in r)-int(p%3==c)-sum((p!=v and (p//3==v//3 or (p//6==v//6 and p%3==v%3)))for v in r)for p in range(18)]
    if min(nn)<0:raise Exception('unexpected')
    fail.append(sum((z==0)<<p for p,z in enumerate(nn)));single.append(sum((z==1)<<p for p,z in enumerate(nn)))
   ms=[]
   for p in [(1,0,3,2),(2,3,0,1),(3,2,1,0)]:
    if not any(fail[j]&masks[p[j]]for j in range(4)):ms.append(p)
   cc.append((cov,side,masks,fail,single,ms,org))
  Z.append(cc)
 return Z
Z=prep()
def cross(i,j,a,b):
 _,sa,wa,fa,ua,ma,_=Z[i][a];_,sb,wb,fb,ub,mb,_=Z[j][b]
 opt=[]
 l=[p for p in range(4)if sa[p]==j];r=[p for p in range(4)if sb[p]==i]
 for tgt in it.permutations(r):
  pairs=tuple(zip(l,tgt))
  if any((fa[x]&wb[y])|(fb[y]&wa[x]) or (wa[x]&wb[y]).bit_count()>1 for x,y in pairs):continue
  for e in ma:
   for f in mb:
    if any((ua[x]&wa[e[x]]&wb[y])|(ub[y]&wb[f[y]]&wa[x]) for x,y in pairs):continue
    opt.append((e,f,pairs))
 return opt

def triples(o):
 from functools import lru_cache
 xcross=lru_cache(None)(cross)
 for ids in triwords(o):
  i,j,k=ids
  if Z[0][i][0]&Z[1][j][0]or Z[0][i][0]&Z[2][k][0]or Z[1][j][0]&Z[2][k][0]:continue
  q1=xcross(0,1,i,j);q2=xcross(0,2,i,k);q3=xcross(1,2,j,k)
  if not(q1 and q2 and q3):continue
  for m,n,v in q1:
   for u,p,w in q2:
    if m!=u:continue
    for z,t,xx in q3:
     if n==z and p==t:
      yield ids,(m,n,p),(v,w,xx)
def data(ids,mats,posts):
 AA=[set()for u in range(12)]
 for c,p in enumerate(mats):
  for v,b in enumerate(p):AA[4*c+v].add(4*c+b)
 for (c,d),edges in zip(it.combinations(range(3),2),posts):
  for x,y in edges:AA[4*c+x].add(4*d+y);AA[4*d+y].add(4*c+x)
 words=[set(map(int,r))for c,x in enumerate(ids)for r in Z[c][x][6]]
 # Remaining common neighbor capacity between distinct A-sites after the known 39-site shell.
 L={(i,j):2-int(j in AA[i])-len(AA[i]&AA[j])-int(i//4==j//4)-len(words[i]&words[j]) for i,j in it.combinations(range(12),2)}
 if min(L.values())<0:return None
 return AA,words,L
def bsolve(DD,one=True):
 AA,words,L=DD;groups=[];keys={k:i for i,k in enumerate(k for k,v in L.items()if v>0)};base=[v for k,v in L.items()if v>0]
 for c in range(3):
  Z=list(range(4*c,4*c+4));rr=[d for d in range(3)if c!=d]
  for a,b in it.combinations(Z,2):
   if L[a,b]!=1:continue
   vs=[]
   for u,w in it.product(range(4*rr[0],4*rr[0]+4),range(4*rr[1],4*rr[1]+4)):
    ids=tuple(sorted((a,b,u,w)));pairs=tuple(it.combinations(ids,2))
    if all(v in keys for v in pairs):
     vs.append((ids,tuple(keys[k]for k in pairs)))
   groups.append(vs)
 assert len(groups)==12
 # one choice for each of 12 fixed two-contact pairs; exact pair residuals exhaust all B-B contributions.
 if any(not v for v in groups):return None
 gr=[set()for _ in base]
 for i,l in enumerate(groups):
  for j,(w,xx)in enumerate(l):
   for k in xx:gr[k].add((i,j))
 vv=[{j for j,y in enumerate(l)}for l in groups];chosen=[];sols=[]
 def rec(live,req):
  if one and sols:return
  if not live:
   if not any(req):sols.append(tuple(chosen))
   return
  if min(req)<0:return
  zero={i for i,y in enumerate(req)if not y}
  active={i:{j for j in live[i] if zero.isdisjoint(groups[i][j][1])}for i in live}
  if any(not v for v in active.values()):return
  for k,need in enumerate(req):
   if not need:continue
   has={i for i,j in gr[k] if i in active and j in active[i]}
   if len(has)<need:return
   if len(has)==need:
    for i in has:
     active[i]={j for j in active[i]if(i,j)in gr[k]}
  i=min(active,key=lambda x:len(active[x]))
  for j in sorted(active.pop(i)):
   w,xx=groups[i][j];nr=req.copy()
   for k in xx:nr[k]-=1
   chosen.append((i,w));rec(active,nr);chosen.pop()
   if one and sols:return
 rec({i:v for i,v in enumerate(vv)},base)
 return sols

def W39(DD):
 AA,words,L=DD;W=np.zeros((39,39),np.int8)
 def link(i,j):W[i,j]=W[j,i]=1
 grid=[(i,i)for i in range(3)]+list(it.permutations(range(3),2))
 for a,b in it.combinations(range(9),2):
  if grid[a][0]==grid[b][0]or grid[a][1]==grid[b][1]:link(18+a,18+b)
 for i in range(18):
  link(i,18+i%3);link(i,6*(i//6)+i%3+3*(1-(i//3%2)))
  for j in range(3):
   if j!=i%3:link(i,3*(i//3)+j)
 for i,r in enumerate(words):
  link(27+i,18+i//4)
  for p in r:link(27+i,p)
  for j in AA[i]:link(27+i,27+j)
 return W,grid
def fullwords(DD):
 W,grid=W39(DD);n=len(W);K=12*np.eye(39,dtype=int)+2-W-W@W
 if K.min()<0:return None
 blocks=[]
 for missing in range(3):
  cand=[];A,B=[p for p in range(3)if p!=missing]
  for vals in it.product(range(6),repeat=3):
   cl=[v%3 for v in vals]
   if any(cl.count(i)>1 for i in (A,B))or cl.count(missing)>2:continue
   rs=[d for d,n0 in zip((A,B,missing),(1,1,2))if cl.count(d)<n0]
   assert len(rs)==1
   p=(vals[0],6+vals[1],12+vals[2])
   cand += [p+(27+4*rs[0]+v,)for v in range(4)]
  for x,y in it.combinations(range(4*missing,4*missing+4),2):
   if not DD[2][x,y]:continue
   cand.extend(tuple(sorted((27+x,27+y,27+4*A+u,27+4*B+v)))for u,v in it.product(range(4),repeat=2))
  ww=np.array(cand,dtype=int)
  # The two transpose offdiagonal markers have identical incidence on P,A, so one candidate list suffices.
  z=18+grid.index((A,B));N=W+np.eye(39,dtype=np.int8)
  yes=((N[ww].sum(axis=1)+N[z])<=2).all(1)
  for i,j in it.combinations(range(4),2):yes&=K[ww[:,i],ww[:,j]]>0
  ww=ww[yes];blocks.append(ww)
 return W,K,grid,blocks
def aprofiles(D,sol):
 W,K,grid,cc=D
 B=[w for j,w in sorted(sol)]
 # B groups enumerated in three clusters, four paired contacts each
 tg=np.asarray([[sum(a in B[j]for j in range(4*c,4*c+4))for c in range(3)]for a in range(12)])
 allA=[];where=[]
 for c in range(3):
  zz={}
  for row in cc[c]:
   x=tuple(map(int,row))
   if x[0]<18:zz[(x[3]-27,x[:3])]=1
  where.append(zz)
 UV=[];pairid={}
 for p in range(18):
  for r in range(p+1,18):
   if p//6!=r//6 and K[p,r]>0:pairid[(p,r)]=len(UV);UV.append(int(K[p,r]))
 catid={}
 for c in range(3):
  for p in range(18):
   catid[c,p]=len(UV);UV.append(4 if p%3==c else 2)
 for a in range(12):
  li=[[6*p+i for i in range(6)for b in range(int(K[27+a,6*p+i]))]for p in range(3)]
  assert list(map(len,li))==[4,4,4]
  my=[];quota=tuple((4 if a//4==c else 2)-tg[a,c] for c in range(3))
  for b,h in it.product(set(it.permutations(li[1])),set(it.permutations(li[2]))):
   tups=tuple(zip(li[0],b,h))
   if tups!=tuple(sorted(tups)) or len(set(tups))<4:continue
   cm=[];ccnt=[0]*3;req=[]
   for t in tups:
    cols=[z%3 for z in t];missing=next((c for c in range(3)if cols.count(c)==2),a//4)
    if (a,t)not in where[missing]:break
    ccnt[missing]+=1
    if ccnt[missing]>quota[missing]:break
    cm.append(missing)
    req += [pairid[p]for p in it.combinations(t,2)]
    req += [catid[missing,p]for p in t]
   else:
    if any(len(set(t)&set(u))>1 for t,u in it.combinations(tups,2)):continue
    d=collections.Counter(req)
    if any(q>UV[i]for i,q in d.items()):continue
    my.append((tuple(d.items()),tups,tuple(cm)))
  if not my:return None
  allA.append(my)
 return allA,UV
def upairs(allA,UV,one=True):
 target=list(UV);ans=[];pick=[]
 def rec(act):
  if not act:
   if not any(target):ans.append(tuple(pick))
   return
  choices={}
  for i,opt in act.items():
   ok=[p for p in opt if all(q<=target[k]for k,q in allA[i][p][0])]
   if not ok:return
   choices[i]=ok
  i=min(choices,key=lambda j:len(choices[j]));ls=choices.pop(i)
  for p in ls:
   rr=allA[i][p][0]
   for k,q in rr:target[k]-=q
   pick.append((i,p));rec(choices);pick.pop()
   for k,q in rr:target[k]+=q
   if one and ans:return
 rec({i:range(len(v))for i,v in enumerate(allA)});return ans

def main(lo=0,hi=240):
 total=np.zeros(6,dtype=int)
 for o,unused_stabilizer in coreclasses():
  if not lo<=o<hi:continue
  counts=[0]*6;cache={}
  for ids,mats,posts in triples(o):
   counts[0]+=1;dd=data(ids,mats,posts)
   if dd is None:continue
   counts[1]+=1;key=tuple(dd[2].values())
   if key not in cache:cache[key]=bsolve(dd,False) or []
   bb=cache[key]
   if not bb:continue
   counts[2]+=1;D=fullwords(dd)
   if D is None:continue
   for sol in bb:
    counts[3]+=1;h=aprofiles(D,sol)
    if not h:continue
    counts[4]+=1;A,t=h
    if upairs(A,t):counts[5]+=1
  print('group',o,counts,flush=True);total+=counts
 print('TOTAL',total.tolist(),flush=True)
if __name__=='__main__':
 import sys
 main(*map(int,sys.argv[1:]))
