"""Two exhaustive tests of the labels on a single projected nonsquare hit.
Python 3.10+, standard library; no symmetry of the graph assumed.
"""
from itertools import product, combinations_with_replacement
from collections import Counter
from fractions import Fraction

B = ((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D = ((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2)) # 7 B^{-1}
shifts = (None,(-2,0,0,0),(-2,1,0,0),(-1,1,-1,1))
pairs = list(combinations_with_replacement(range(4),2))
zero = (0,0,(0,0))

def dot(x,y): return sum(u*v for u,v in zip(x,y))
def times(b,x): return tuple(dot(row,x) for row in b)
def anti(x): return min(tuple(x),tuple((-z)%7 for z in x))

def pts(sh):
    den = 1 if sh is None else 3
    if sh is None: cos = [((0,0,0,0),1)]
    else: cos = [(tuple(j*x%3 for x in times(B,sh)),3) for j in (-1,0,1)]
    for offs,step in cos:
        # conservative bounds from (h,e_i)^2 <= 4 B_ii
        m = 4*den
        for g in product(*[range(-m+(m+o)%step,m+1,step) for o in offs]):
            h = dot(g,times(D,g))
            q = 28*den**2-h
            if q < 0: continue
            for a in ((0,3) if sh is None else (((-dot(sh,g)+4)%9-4),)):
                if a < 0: continue
                n,r = divmod(9*q+11*a*a*den**2,9*den**2)
                if r or n<11*a or (n-11*a)%2 or (a==0 and 0<n<14) or (a==1 and n<=19) or (a,n)==(2,24): continue
                # Implied FULL shell vanishings, not a general unit/full identification.
                if (a,n) in ((0,20),(0,24),(0,26),(1,21),(2,26),(2,28),(2,30),(3,37)) and (a,n) not in keep: continue
                c=tuple((g[i]+5*g[i+1])*pow(den,-1,7)%7 for i in (0,2))
                yield a,n,g,c,(2 if a else 1)

def row(o,sh,ij,points):
    i,j=ij; res=Counter(); den=1 if sh is None else 3
    def harm(g):return 2*g[i]*g[j]-B[i][j]*g[0]**2
    for a,n,g,c,m in points:
        v=anti(tuple(dot(r,c)%7 for r in o))
        if (a,n)==(1,25):
            if (a,n) in keep:res[a,n,v]+=m*harm(g)
            a,n,m=0,16,8*m
        res[a,n,v]+=m*harm(g)
    for k in (0,2):
        if sh is None or dot(B[k],sh)%3==0:
            res[zero]+=2*48*harm([den*x for x in B[k]])
    return res



import sys,json,hashlib
from pathlib import Path
mode=int(sys.argv[1]);assert mode in (3,5)
spec={(0,24),(2,28)} if mode==3 else {(0,26),(1,21),(2,28)}
keep={(0,20),(2,26),(2,30),(3,37)}|spec
pt={s:list(pts(s))for s in shifts};group=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in(-1,1)]
hs=[row(g,s,j,pt[s])for g in group for s in shifts for j in pairs];ks=sorted(set.union(*(set(z)for z in hs)));by={}
for k in ks:by.setdefault(k[:2],[]).append(k)
if mode==5:
 for g in by[1,21]:
  for rr in hs:rr[g]+=8*rr[0,26,g[2]]
for g in by[1,27]:
 for rr in hs:rr[0,18,g[2]]+=9*rr[g]
from itertools import product,combinations
from functools import lru_cache
def dot(a,b):return sum(x*y*c for x,y,c in zip(a,b,(1,1,1,3)))%7
def scale(x,c):return tuple((a*c)%7 for a in x)
def plus(x,y,c):return tuple((a+c*b)%7 for a,b in zip(x,y))
def anti(x):return min(x,scale(x,6))
def project(x):return scale(x,pow(next(y for y in x if y),-1,7))
univ=list(product(range(7),repeat=4));P=sorted({anti(x)for x in univ if dot(x,x)==2});H=sorted({project(x)for x in univ[1:]if dot(x,x)==0});print('sites',len(P),len(H))
def bmask(ss):return sum(1<<i for i in ss)
ok=[bmask([j for j,y in enumerate(P)if dot(x,y) not in (3,4)])for x in P]
kind=6;quiet=1;escape=next(anti(x)for x in univ if dot(x,x)==kind) if kind else None;globalClauses=[];bundles=[];healthy=[];miss=0
for i,x in enumerate(P):
 for j,y in enumerate(P):
  if dot(x,y) in (3,4) and any(project(plus(x,y,c))==project(escape)and dot(plus(x,y,c),plus(x,y,c))==mode for c in(1,6)):
   ok[i]|=1<<j
for h in H:
 hits={}
 for i,x in enumerate(P):
  if dot(x,h)==0:
   g=min(anti(plus(x,h,c)) for c in range(7));hits.setdefault(g,[]).append(i)
 assert len(hits)==4 and all(len(z)==7 for z in hits.values())
 groups=list(hits);a=groups[0];b=next(z for z in groups if dot(a,z)==0)
 c,d=[z for z in groups if z not in (a,b)];assert dot(c,d)==0
 masks=[bmask(hits[z])for z in [a,b,c,d]]
 bundles.append(masks)
 # Need (A and B) or (C and D), 4 covering clauses
 if escape is None or dot(escape,h)!=0:
  globalClauses.extend([k|l for k in masks[:2]for l in masks[2:]]);healthy.append(masks)


N=len(P);nodes=0;hist={};solutions=set();AM=(1<<N)-1
def dfs(cand,S):
 global nodes,miss
 nodes+=1
 best=None;w=100
 for clause in globalClauses:
  if clause&S:continue
  j=clause&cand;z=j.bit_count()
  if z<w:
   best=j;w=z
   if not z:break
 if best is None:
  al=AM;t=S
  while t:
   b=t&-t;t^=b;al&=ok[b.bit_length()-1]
  # All sites compatible with S. If some are mutually incompatible, finish() splits the pool.
  if not all(not(al&~ok[i])for i in range(N)if al>>i&1):miss+=1
  solutions.add(al);return
 while best:
  b=best&-best;best^=b;cand^=b;i=b.bit_length()-1;dfs(cand&ok[i],S|b)
dfs(AM,0)
from collections import Counter
print('PART',len(healthy),nodes,len(solutions),Counter(q.bit_count()for q in solutions),miss,flush=True)

expanded=set()
def finish(mask):
 for i in range(N):
  if (mask>>i)&1 and (nb:=mask&~ok[i]):
   j=(nb&-nb).bit_length()-1;finish(mask^(1<<i));finish(mask^(1<<j));return
 if all(mask&b for b in globalClauses):expanded.add(mask)
for q in solutions:finish(q)
print('EXP',len(expanded),Counter(q.bit_count()for q in expanded),flush=True)

def refl(a,x):
 k=-2*dot(a,x)*pow(dot(a,a),-1,7)%7
 return anti(plus(x,a,k))
ind={x:i for i,x in enumerate(P)}
perms=[]
for a in [x for x in univ if dot(x,x)!=0 and project(x)==x and (dot(x,escape)==0 or project(x)==project(escape))]:
 perm=tuple(ind[refl(a,x)]for x in P)
 perms.append(tuple(1<<i for i in perm))
visited=set(); reps=[]
def orb(x):
 out={x};front=[x]
 for y in front:
  ids=[i for i in range(N)if y>>i&1]
  for p in perms:
   z=sum(p[i]for i in ids)
   if z not in out:out.add(z);front.append(z)
 return out
for m in sorted(expanded):
 if m in visited:continue
 oo=orb(m);visited.update(oo);reps.append(min(oo))
print('ORBITS',len(reps),len(perms),Counter(m.bit_count()for m in reps),flush=True)



assert len(P)==175 and len(H)==50 and len(healthy)==42
assert (nodes,len(solutions),len(expanded),len(reps))==((31777,1516,1570,10) if mode==3 else (30837,1648,1600,13))
assert len(perms)==50 and expanded<=visited
import gzip
zpath=Path(sys.argv[2]);archive=json.loads(gzip.decompress(zpath.read_bytes()))[str(mode)];short=archive["short"];long=archive["long"]
assert sorted([int(i) for i in [*short,*long]])==list(range(len(reps)))
def data(proof):
 den,rs=proof;assert int(den)>0
 return [(*s[:-1],Fraction(int(s[-1]),int(den)))for s in rs]
dirtyCap=163 if mode==3 else 120

import gzip
def cap():
 e=by[(0,24) if mode==3 else (0,26)][0][2]
 assert {project(tuple(sum(i*j for i,j in zip(r,e))%7 for r in rot))for rot in group}=={project(k[2]) for at in spec for k in by[at]}
 A={k for k in ks if k!=zero and (k[:2] not in spec or project(k[2])==project(e))}
 def fold(r):return {k if k!=zero else 'const':v for k,v in r.items()if v and(k==zero or k in A)}
 E=[fold(h)for h in hs];I=[fold({zero:4,(0,14,(0,0)):-1}),fold({(1,23,(0,0)):1,zero:-99})]
 path=Path(sys.argv[3])
 blob=path.read_bytes();assert hashlib.sha256(blob).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686'
 d=json.loads(gzip.decompress(blob));nv=d['native'];ds=dict(d['ie'])
 def cv(v):return {('st',j):Fraction(s)for j,s in enumerate(v)if Fraction(s)}
 I.extend(cv(z)for z in ds.values());z=cv(nv['_o']);z['const']=-1;E.append(z)
 for key in (('U026','U121','U125') if mode==3 else ('U024','U125')):E.append(cv(nv[key]))
 for key in (('U016','U018','U020','U226','U024','U228','U230','U337','W014','W123','W222','W339') if mode==3 else ('U016','U018','U020','U226','U026','U121','U228','U230','U337','W014','W123','W222','W339')):
  z=Counter(cv(nv[key]));av=by[divmod(int(key[1:]),100)]
  for k in av:
   if k in A:z[k]-=Fraction(1,len(av))
  E.append(z)
 lhs=Counter()
 for key,i,c in data(archive['cap']):
  w=Fraction(c);assert key in ('I','E') and (key!='I'or w>0);rows=I if key=='I'else E;assert 0<=i<len(rows)
  for k,u in rows[i].items():lhs[k]+=w*u
 target=Fraction(47846495776,146552141) if mode==3 else Fraction(8900,37)
 assert lhs.pop('const')==target and target//2==dirtyCap
 for k in A|set(lhs):
  t=-2 if k[:2]==(0,16)else 0
  assert lhs[k]<=t and (k[0]!='st'or lhs[k]==t)
 print('single-direction cap:',target,len(archive['cap'][1]),'terms')
cap()

for sc,proof in short.items():
 mask=reps[int(sc)];pp=[i for i in range(N)if mask>>i&1];C=[]
 def cnt(w):return [int(bool(w&1<<i))for i in pp]
 for h,g in zip(H,bundles):
  blk=[q&mask for q in g];ss=[i for i,w in enumerate(blk)if w]
  v=cnt(sum(blk));C.append([-z for z in v]+[120 if dot(h,escape) else dirtyCap])
  if dot(h,escape)==0:continue
  assert len(ss)==2 and ss[0]//2==ss[1]//2
  x,y=[cnt(blk[i])for i in ss]
  for a,b,k in ((1,0,14),(0,1,14),(2,-1,1),(-1,2,1),(1,1,33)):C.append([a*u+b*v for u,v in zip(x,y)]+[-k])
 acc=[Fraction(0)]*(len(pp)+1)
 for i,c in data(proof):
  c=Fraction(c);assert c>0 and 0<=i<len(C)
  acc=[v+c*b for v,b in zip(acc,C[i])]
 assert max(acc[:-1])<=0 and acc[-1]==-1
 print('short',sc,len(proof[1]),'terms')
# Integer group operations over F7; isometries act on row vectors at the right.
def inv(A):
 n=4;rows=[list(r)+[int(j==i)for j in range(n)]for i,r in enumerate(A)]
 for j in range(n):
  k=next((i for i in range(j,n)if rows[i][j]%7),None)
  if k is None:return None
  rows[j],rows[k]=rows[k],rows[j];rows[j]=[z*pow(rows[j][j],-1,7)%7 for z in rows[j]]
  for i in range(n):
   if i!=j:rows[i]=[(u-rows[i][j]*v)%7 for u,v in zip(rows[i],rows[j])]
 return tuple(tuple(r[n:])for r in rows)
def mx(x,A):return tuple(sum(u*v for u,v in zip(x,col))%7 for col in zip(*A))
def run(case,proof):
 mask=reps[case];pids=[i for i in range(N)if mask>>i&1]
 cand=[P[i]for i in pids]+[scale(P[i],6)for i in pids];sset=set(cand)
 xb=next((tuple(P[i]for i in ix)for ix in combinations(pids,4)if inv([P[i]for i in ix])is not None),None)
 small=xb is None
 if small:xb=next(tuple([P[i] for i in ix]+[v])for ix in combinations(pids,3)for v in P if inv([P[i]for i in ix]+[v])is not None)
 xi=inv(xb);G=[]
 def place(ys):
  if len(ys)==4:
   tr=tuple(mx(r,ys)for r in xi)
   if mx(escape,tr) in(escape,scale(escape,6))and all(mx(x,tr)in sset for x in cand):
    G.append(tr)
   return
  for x in (cand if len(ys)<3 or not small else P+[scale(v,6)for v in P]):
   if all(dot(x,b)==dot(xb[len(ys)],xb[i])for i,b in enumerate(ys)):place(ys+[x])
 place([])
 assert G and len(set(G))==len(G)
 qpts={q:sorted({anti(x)for x in univ[1:]if dot(x,x)==q})for q in range(7)}
 orb={}
 for q,vs in qpts.items():
  nn=0
  for v in vs:
   if v in orb:continue
   group={anti(mx(v,tr))for tr in G}
   assert v in group and all(w not in orb and dot(w,w)==q for w in group)
   orb.update({w:nn for w in group});nn+=1
 HH=[];hit=set()
 for h in H:
  if h not in hit:
   HH.append(h);hit.update(project(mx(h,tr))for tr in G)
 assert len(hit)==50
 def q_of(t):a,n=t;return (n-11*a*a*pow(9,-1,7))%7
 def columns(h):
  mk={};vv=[x for x in qpts[3]if dot(x,h)==0];v=vv[0];w=next(y for y in vv if dot(v,y)==0)
  for at,asite in by.items():
   q=q_of(at)
   if at==(0,0):mk[zero]={'const':1};continue
   groups={z[2]:Counter()for z in asite}
   for x in qpts[q]:
    if dot(x,h)!=0:continue
    c=min((dot(x,v)*5%7,dot(x,w)*5%7),(-dot(x,v)*5%7,-dot(x,w)*5%7))
    assert c in groups and (3*(c[0]**2+c[1]**2))%7==q
    if at==(0,16)and x not in sset:continue
    if at in spec and project(x)!=project(escape):continue
    groups[c][(at,orb[x])]+=1
   if not q:groups[(0,0)][at,-1]+=1
   for z in asite:mk[z]=dict(groups[z[2]])
  return mk
 def fold(a,mk):
  d=Counter()
  for k,f in a.items():
   for x,n in mk[k].items():d[x]+=f*n
  return d
 MK=[columns(h)for h in HH];I=[]
 for mk in MK:I.extend([fold({zero:4,(0,14,(0,0)):-1},mk),fold({(1,23,(0,0)):1,zero:-99},mk)])
 for h,mk in zip(HH,MK):
  ks=by[0,16];active=[k for k in ks if mk[k]]
  assert len(active)in (1,2)
  if len(active)==1:active.append(next(k for k in ks if sum(a*b for a,b in zip(k[2],active[0][2]))%7==0))
  x,y=active
  def addc(a,b,c):I.append(fold({x:a,y:b,zero:c},mk))
  addc(-1,-1,120 if dot(h,escape)!=0 else dirtyCap)
  if dot(h,escape)!=0:
   addc(1,0,-14);addc(0,1,-14);addc(2,-1,-1);addc(-1,2,-1);addc(1,1,-33)
 acc=Counter()
 for typ,index,coef in data(proof):
  w=Fraction(coef)
  if typ=='I':
   assert 0<=index<len(I) and w>0;rr=I[index]
  else:
   assert typ=='E' and 0<=index<640*len(HH);i,j=divmod(index,640);rr=fold(hs[j],MK[i])
  for k,f in rr.items():
   if f:acc[k]+=w*f
 const=acc.pop('const');assert const==-1 and max(acc.values())<=0
 print('full',case,'terms',len(proof[1]),'strict negative columns',sum(x<0 for x in acc.values()),'H-orbits',len(HH),'isometries',len(G))
for k,p in long.items():run(int(k),p)
print('PASS: mode',mode,len(short),'short plus',len(long),'simultaneous angular certificates.')
