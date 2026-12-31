from itertools import product,combinations,permutations
from functools import lru_cache
from collections import defaultdict,Counter
from pathlib import Path
import sys, subprocess,json
from math import comb
P=Path(__file__).resolve().parent
prices=json.loads((P/"prices.json").read_text())
from collections import Counter
V=range(8);bs=range(3);pair=tuple(combinations(bs,2))
ip=tuple(tuple(2*(v>>i&1)-1 for i in bs)for v in V)
fm=[tuple(r)+tuple(r[i]*r[j]for i,j in pair)for r in ip]
def fd(ds,i,j):return ds[pair.index(tuple(sorted((i,j))))]
def act(ds,x,p):return tuple(ip[x][i]*ip[x][j]*fd(ds,p[i],p[j])for i,j in pair)
def mapcode(v,x,p):return sum((v>>p[i]&1)<<i for i in bs)^x
group=[(x,p,tuple(mapcode(v,x,p)for v in V))for x in V for p in permutations(bs)]
def form(ds):
 return min(act(ds,x,p)for x,p,g in group)
def cap(norm):return 1 if norm==36 else 2 if norm<=40 else 3 if norm<=46 else 4
@lru_cache(None)
def makeds(ds,n,j):
 h=defaultdict(list);vcap=[cap(39+sum(ip[v][i]*ip[v][k]*fd(ds,i,k)for i,k in pair))for v in V]
 for x in product(*[range(c+1)for c in vcap]):
  if sum(x)!=n:continue
  r=tuple(sum(w*fm[i][k]for i,w in enumerate(x))for k in range(6))
  if max(map(abs,r[:3]))<=3+j:h[r].append(x)
 return h,[99]*8
def trans(g,pc):
 v=[0]*8
 for k in V:v[g[k]]=pc[k]
 return tuple(v)
@lru_cache(None)
def balanced(pop,size):
 return tuple(sum(1<<i for i in ids)for ids in combinations(range(len(pop)),size)if all(sum(ip[pop[i]][j]for i in ids)==0 for j in bs))
@lru_cache(None)
def labeled(pop,roots,links):
 if not roots:return {tuple((v,0)for v in pop)}
 out=set()
 for t in product(*[balanced(pop,8-2*links[r].bit_count())for r in roots]):
  if any((v&w).bit_count()+(links[roots[i]]&links[roots[j]]).bit_count()>2 for (i,v),(j,w)in combinations(enumerate(t),2)):continue
  out.add(tuple(sorted((v,sum(1<<r for u,r in zip(t,roots)if u>>j&1))for j,v in enumerate(pop))))
 return out

def iso(a,g,p):
 return tuple(sorted((g[v],sum(1<<pk for k,pk in enumerate(p)if m>>k&1))for v,m in a))

def replay(ds,np,nm,target):
 j=np+nm;L=15-2*j-np+nm;R=30-4*j-L
 H,cv=makeds(ds,L,j);B,_=makeds(ds,R,j)
 X=set()
 for r in H:
  ss=B.get(r[:3]+tuple(2*t-k for k,t in zip(r[3:],ds)),())
  for a in H[r]:
   for b in ss:
    if all(x+y<=c for x,y,c in zip(a,b,cv)):X.add((a,b))
 cnt=len(X);au=[g for x,p,g in group if act(ds,x,p)==ds]
 reps=[]
 while X:
  a,b=min(X);q={(trans(g,a),trans(g,b))for g in au}
  if np==nm:q|={(y,x)for x,y in q}
  X-=q;reps.append((a,b))
 inputs=[]
 def cc(pc):return tuple(v for v,t in enumerate(pc)for k in range(t))
 def mc(a,g):return tuple(sorted(g[v]for v in a))
 for aa,bb in reps:
  a,b=cc(aa),cc(bb);aut=[g for g in au if mc(a,g)==a and mc(b,g)==b]
  for e in range(1+np*nm):
   lk=() if j==0 else (0,)if j==1 else (2,1)if e else (0,0)
   xl=labeled(a,tuple(range(np,j)),lk);xr=labeled(b,tuple(range(np)),lk)
   K=set(product(xl,xr));gp=tuple(range(j))
   while K:
    x,y=min(K);K-={(iso(x,g,gp),iso(y,g,gp))for g in aut}
    inputs.append([len(inputs),L,R,j,0,*lk,*(u for vv in x+y for u in vv)])
 tag=str(sum(ds))+'-'+str(np)+str(nm)
 pkg=prices[tag];extra={}
 exp={'-1-00':(28,3,3,2),'-1-11':(944,58,1028,16),'-3-11':(20,3,176,11)}[tag]
 assert (cnt,len(reps),len(inputs),len(pkg))==exp
 inp=lambda rows:''.join(' '.join(map(str,row))+'\n'for row in rows)
 out=iter(subprocess.check_output([sys.argv[1]],input=inp(inputs),text=True).splitlines())
 used=set();nc=nt=0;gap=None
 for k,row in enumerate(inputs):
  typ,ki,n0=next(out).split();n0=int(n0);assert int(ki)==k
  if typ=='K':assert n0==0 and str(k)not in pkg;continue
  assert typ=='H'and n0==row[1]+row[2]+3*(3+row[3])+row[3]
  g=[];ss=[]
  for z in range(n0):
   site,h,nn,*op=map(int,next(out).split());assert site==z and nn==len(op)>0;g.append(h);ss.append(op)
  if str(k)not in pkg:
   assert tag=='-3-11'and k in (42,43);extra[k]=row;continue
  gap0,led=pkg[str(k)];used.add(str(k));nc0=verify_price(g,ss,gap0,led)
  nc+=nc0;nt+=len(led);gap=gap0 if gap is None else min(gap,gap0)
 assert next(out,None)is None and used==set(pkg)
 if tag=='-3-11':
  assert sorted(extra)==[42,43]
  deep=subprocess.check_output([sys.argv[1],'4000'],input=inp([extra[42],extra[43]]),text=True).splitlines();assert deep==['K 42 0','K 43 0']
 else:assert not extra
 print('PASS',tag,exp,'deep',sorted(extra),'distinct star columns',nc,'integer terms',nt,'min',gap,flush=True)
 return len(inputs),nc,nt,gap

def verify_price(g,ss,gap,led):
 lbl=sorted(set(g));n=list(map(g.count,lbl));j=len(n)
 M=[sum(1<<i for i,h in enumerate(g)if h==v)for v in lbl]
 cols={(lbl.index(g[i]),tuple((x&m).bit_count()for m in M))for i in range(len(g))for x in ss[i]}
 rr=[('n',a)for a in range(j)]+[('r',a,b)for a,b in combinations(range(j),2)]
 nr=len(rr);B=n+[0]*(nr-j)
 for a in range(j):
  for b in range(a,j):
   rr.append(('p',a,b));B.append(4*comb(n[a],2)if a==b else 2*n[a]*n[b])
 assert len({a for a,x in led})==len(led)and all(type(a)==int and type(x)==int and 0<=a<len(rr)and x!=0 and (a<nr or x>0)for a,x in led)
 assert -sum(x*B[a]for a,x in led)==gap>0
 def value(z,c,u):
  k,a,*bb=z
  if k=='n':return int(c==a)
  b=bb[0]
  if k=='r':return int(c==a)*u[b]-int(c==b)*u[a]
  if a==b:return u[a]*(u[a]-1)+(u[a]if c==a else 0)
  return u[a]*u[b]+(u[b]if c==a else 0)
 assert all(sum(w*value(rr[a],c,u)for a,w in led)>=0 for c,u in cols)
 return len(cols)
if __name__=='__main__':
 assert len(sys.argv)==2
 forms=sorted({form(ds)for ds in product((-1,1),repeat=3)});assert forms==[(-1,-1,-1),(-1,-1,1)]
 ag=[]
 for ds in forms:
  f=ds[0]*ds[1]*ds[2]<0
  for np,nm in ([(1,1)]if f else [(0,0),(1,1)]):ag.append(replay(ds,np,nm,None))
 assert sum(x[0]for x in ag)==1207
 print('PASS: all 1207 zero/two-double cases excluded;',sum(x[1] for x in ag),'columns,',sum(x[2]for x in ag),'terms, minimum',min(x[3]for x in ag))
