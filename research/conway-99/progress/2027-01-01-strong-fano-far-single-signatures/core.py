from pathlib import Path
import os,sys,json,subprocess,tempfile,hashlib,collections
from collections import Counter,defaultdict
from itertools import product,combinations
from functools import lru_cache
import numpy as np
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
import upstream
TD='.'
G=[list(map(int,l.split()))[1:]for l in open('strong34')]
def mk(k):return sum(1<<i for i in k)
def uv(z):return mk([0,1,*range(4+10*z,9+10*z)]),mk([2,3,*range(9+10*z,14+10*z)])
def val(A,i):return (A[0]>>i&1)-(A[1]>>i&1)

E=[1,2,4,7,5,6,3];D=[3,7,1,5,2,6,4]
@lru_cache(None)
def feat(h):
 g=G[h];M=list(upstream.cols(1,g))
 R=[(1<<i,14-g[i].bit_count()) for i in range(24)]
 R += [((1<<i)|(1<<j),2-(g[i]>>j&1)-(g[i]&g[j]).bit_count())for i in range(24)for j in range(i)]
 r=np.array([n for _,n in R]+[75]); A=np.array([[(m&v)==v for m in M] for v,_ in R]+[[1]*len(M)],dtype=int)
 return np.array(M,dtype=np.int64),A,r
@lru_cache(None)
def patterns(h,z):
 M,A,r=feat(h);S=[0,1,*range(4+10*z,9+10*z)];T=[2,3,*range(9+10*z,14+10*z)]
 def sym(v):
  l=[a for i,a in zip(S,E)if v>>i&1];r=[b for i,b in zip(T,D)if v>>i&1]
  assert len(l)==len(r) and len(l)<=1
  return ((l[0]-1)*7+r[0]-1) if l else 49
 return np.array(list(map(sym,map(int,M))))
def signed_layout(t,h,z):
 e=patterns(h,z)
 def col(k):return np.array([(k>>j)&1 for j in range(50)],dtype=int)[e]
 X=[col(p)-col(n) for p,n in ((t[8],t[9]),(t[10],t[11]))]
 F=np.array([[val(v,i)for i in range(24)]for v in ((t[0],t[1]),(t[2],t[3]))])
 return F,X
def rows(h,fl,x):
 M,A,r=feat(h);S=list(map(int,M));K=A[:24];eq=[];rr=[];ineq=[];ur=[];bad=np.zeros(len(M),dtype=bool)
 for f,y in zip(fl,x):
  g=G[h];pos=mk([i for i,s in enumerate(f)if s==1]);neg=mk([i for i,s in enumerate(f)if s==-1])
  known=np.array([[(v&(pos if j==0 else neg)).bit_count()for v in S]for j in range(2)])
  bad |= ((y==0)&(np.max(known,axis=0)>2))|((y==1)&((known[0]>0)|(known[1]>4)))|((y==-1)&((known[1]>0)|(known[0]>4)))
  eq.extend((y==1,y==-1,K*y));rr.extend([8-pos.bit_count(),8-neg.bit_count()]+[-4*int(f[i])-sum(f[j]for j in range(24)if g[i]>>j&1)for i in range(24)])
  for i in range(24):
   if f[i]==0:
    for sign in (-1,1):
     ineq.append(K[i]*(y==sign));ur.append(2-sum(f[j]==sign for j in range(24)if g[i]>>j&1))
 return list(np.vstack(eq)),rr,ineq,ur,bad
ar=list(map(lambda l:list(map(int,l.split())),open(TD+'/t0.dat').read().splitlines()[:84]));slots=defaultdict(list)
for i,(a,b)in enumerate(ar[14:],14):slots[7*(a-1)+b-1].append(i)
slots[49]=[84];Ts=open(TD+'/single.dat').read().splitlines();data=[]
for i,j in enumerate(Ts):
 if not j.startswith('CASE'):continue
 ff=[list(map(int,t.split()))for t in Ts[i+1:i+3]];ff=[set(t[:8]) if a==0 else set(t[8:])for t in ff for a in (0,1)]
 m=[''.join('?'if (j>=14 and k>=14)else '0' for k in range(85))for j in range(85)]
 m=[Ts[i+3+j]+('?'if j>=14 else '0')for j in range(84)]+[m[84][:-1]+'0']
 ma=np.array([list(t)for t in m]);lo=(ma=='1');hi=ma!='0'
 data.append((ff,lo,hi))
ord0=defaultdict(list)
for i,(ff,lo,hi)in enumerate(data):
 ord0[tuple(sum(1<<k for k,zz in slots.items()if zz[0]in f)for f in ff)].append(i)
def tor(k,sl):
 return sum(1<<i for i,j in enumerate(sl)if k>>j&1)
trans=defaultdict(list)
for l in open('maps168'):
 a=list(map(int,l.split()));sl=[7*(a[i]-1)+a[8+j]-1 for i in range(1,8)for j in range(1,8)]+[49]
 for l1,val0 in ord0.items():
  lv=tuple(tor(u,sl) for u in l1)
  trans[lv].append((sl,val0))
  trans[lv[2:]+lv[:2]].append((sl,val0))
print('layouts',len(trans),Counter(len(gs)for gs in trans.values()),flush=True)
def label(h,z,i):
 S=[0,1,*range(4+10*z,9+10*z)];T=[2,3,*range(9+10*z,14+10*z)]
 assert i not in S+T
 plus=[j for j in range(7)if G[h][i]>>S[j]&1];minus=[j for j in range(7)if G[h][i]>>T[j]&1]
 if not plus and not minus:return 49
 assert len(plus)==len(minus)==1
 return 7*([1,2,4,7,5,6,3][plus[0]]-1)+[3,7,1,5,2,6,4][minus[0]]-1
def filterM(h,z,t,M):
 lo,hi=fastrel(tuple(t[8:]));pitch=patterns(h,z)
 bad=np.zeros(len(M),bool);ind=np.array([i for i in range(24)if not(sum(uv(z))>>i&1)])
 for i in ind:
  j=label(h,z,int(i));y=(M>>int(i))&1;bad|=(y>hi[pitch,j])|(y<lo[pitch,j])
 return bad
FOLD={}
sh0=np.array([slots[i][0]for i in range(50)],int)
sh1=np.array([slots[i][-1]for i in range(50)],int)
def fastrel(key):
 if key in FOLD:return FOLD[key]
 l0=[];l1=[]
 for sl,ids in trans[key]:
  k=tuple(ids)
  if k not in FOLD:
   ls=np.logical_and.reduce([data[i][1]for i in ids]);hs=np.logical_or.reduce([data[i][2]for i in ids])
   a=[];b=[]
   for p in (sh0,sh1):
    for q in (sh0,sh1):
     A=ls[p[:,None],q[None,:]].copy();B=hs[p[:,None],q[None,:]].copy()
     A[p[:,None]==q[None,:]]=True;B[p[:,None]==q[None,:]]=False
     a.append(A);b.append(B)
   lo=np.logical_and.reduce(a);hi=np.logical_or.reduce(b);np.fill_diagonal(lo,False);FOLD[k]=(lo,hi)
  lo,hi=FOLD[k];s=np.array(sl,int);l0.append(lo[s[:,None],s[None,:]]);l1.append(hi[s[:,None],s[None,:]])
 FOLD[key]=(np.logical_and.reduce(l0),np.logical_or.reduce(l1));return FOLD[key]
@lru_cache(None)
def info(h,z,t):
 F,y=signed_layout(t,h,z);M=feat(h)[0]
 return filterM(h,z,t,M),F,y
def single(h,z,t):
 sd,F,Y=info(h,z,t);a,b,c,d,MM=rows(h,F,Y);M,A,ar=feat(h);U=~(MM|sd);Q=np.vstack([A,np.vstack(a),np.vstack(c)]).astype(int);r=np.r_[ar,b,d].astype(int);return M[U],Q[:,U],r,len(ar)+len(b)
@lru_cache(None)
def indr(ktuple):
 # ordered (i,j): for any named member of slot j, bounds on number of its neighbors in slot i for which the bit is not itself
 L=[];H=[]
 for sl,ids in trans[ktuple]:
  key='ind',tuple(ids)
  if key not in FOLD:
   los=[];his=[]
   for idx in ids:
    ff,oo,pp=data[idx]
    # individual row sums from a fixed b in j to all of i (C_i of size1/2).
    row=[]
    for g in (oo,pp):
     V=g[:,sh0] + 0;V += (sh0!=sh1)[None,:]*g[:,sh1]
     # 49 is a blind placeholder (15 actual vertices), so adjust root-to-blind count below
     V[:,49]=0
     row.append(V)
    ll=np.minimum(row[0][sh0],row[0][sh1]).T;hh=np.maximum(row[1][sh0],row[1][sh1]).T
    ll[49,:]=3;hh[49,:]=3;ll[49,49]=hh[49,49]=0 # all w-bright have exactly 3 blind neighbors
    # arbitrary blind has no fixed neighbor in an ordinary, comes from 70
    ll[:49,49]=0;hh[:49,49]=[len(slots[i])for i in range(49)]
    los.append(ll);his.append(hh)
   FOLD[key]=np.min(los,axis=0),np.max(his,axis=0)
  lo,hi=FOLD[key];a=np.array(sl,int);L.append(lo[a[:,None],a[None,:]]);H.append(hi[a[:,None],a[None,:]])
 return np.min(L,axis=0),np.max(H,axis=0)
@lru_cache(None)
def addinc(h,z,t):
 M=feat(h)[0];sl=patterns(h,z);ii=[i for i in range(24)if not(sum(uv(z))>>i&1)]
 bag=[label(h,z,i)for i in ii];lo,hi=indr(tuple(t[8:]));R=[];U=[]
 for j,j0 in zip(ii,bag):
  hits=(M>>j)&1
  for i in range(50):
   a=sum(1 for b,b0 in zip(ii,bag)if b0==i and(G[h][j]>>b&1))
   v=((sl==i)*hits).astype(int);l,u=int(lo[i,j0])-a,int(hi[i,j0])-a
   if l>0:R.append(-v);U.append(-l)
   if u<2 and sum(v)>0:R.append(v);U.append(u)
 return np.array(R,int),np.array(U,int)
def roots(z):return ([0,1,*range(4+10*z,9+10*z)],[2,3,*range(9+10*z,14+10*z)])
def mask(p,u):
 o=0
 while u:
  v=u&-u;u-=v;o|=1<<p[v.bit_length()-1]
 return o
@lru_cache(None)
def maps(h):
 g=G[h];ans=[]
 for li in upstream.amap().values():
  for p0,p1 in product(li,repeat=2):
   for exch in (0,1):
    p=[*p0[:4],*[t+10*exch for t in p0[4:14]],*[t+10*(1-exch)for t in p1[4:14]]]
    if any(mask(p,u)!=g[j]for u,j in zip(g,p)):continue
    flip=p[0]>=2; slot=[]
    for z in (0,1):
     a,b=roots(z);c,d=roots(z^exch)
     dep={i:(0,l)for i,l in zip(c,PA)}|{i:(1,l)for i,l in zip(d,NA)}
     cv={}
     for i,aa in zip(a,PA):
      for j,bb in zip(b,NA):
       X=dep[p[i]][1];Y=dep[p[j]][1]
       if flip:X,Y=Y,X
       cv[7*(aa-1)+bb-1]=7*(X-1)+Y-1
     slot.append([cv[i]for i in range(49)])
    ans.append((p,slot,exch,flip))
 return ans
def tr(t,mp,z):
 p,L,ex,fl=mp;l=L[z]
 r=[mask(p,k)for k in t[:4]];s=[mask(l,k)for k in t[8:]]
 if fl:r=[r[1],r[0],r[3],r[2]];s=[s[1],s[0],s[3],s[2]]
 m,n=t[5],t[7]
 if fl:m,n=n,m
 if (r[0],r[1])>(r[2],r[3])or r[:2]==r[2:]and s[:2]>s[2:]:r=r[2:]+r[:2];s=s[2:]+s[:2]
 return (*r,t[4],p[m],t[6],p[n],*s)
def catalogue(h,name='wide.raw',cf=True):
 B=[[],[]]
 for line in open(name):
  if not line.endswith('\n'):continue
  j,z,*t=map(int,line.split())
  if j==h and (not cf or not(t[4]+t[6])):B[z].append(tuple(t))
 return B

PA=[1,2,4,7,5,6,3];NA=[3,7,1,5,2,6,4]
class Formula:
 def __init__(ss):ss.ids=IDPool();ss.cl=[];ss.cache={}
 def var(ss):return ss.ids.id()
 def le(ss,vs,lim,cond=0):
  if lim>=len(vs):return
  if lim<0:ss.cl.append([-cond]if cond else []);return
  if lim==0:
   for v in vs:ss.cl.append(([-cond]if cond else[])+[-v])
   return
  # threshold encoding if naturally few thresholds, otherwise use the complementary at-least expansion.
  if len(vs)-lim<=4:
   ss.ge(vs,len(vs)-lim,cond,neg=True);return
  form=CardEnc.atmost(vs,bound=lim,vpool=ss.ids,encoding=EncType.seqcounter)
  ss.cl.extend(([-cond]+row if cond else row)for row in form)
 def ge(ss,vs,k,cond=0,neg=False):
  if neg:vs=[-v for v in vs]
  if k<=0:return
  if len(vs)<k:ss.cl.append([-cond]if cond else []);return
  if k==1:ss.cl.append(([-cond]if cond else [])+list(vs));return
  if k>6:
   ss.le([-v for v in vs],len(vs)-k,cond);return
  # true output implies at least k; no spurious early count is permitted.
  state=[]
  for v in vs:
   z0=[ss.var()for j in range(min(len(state)+1,k))]
   for j,z in enumerate(z0):
    a=[state[j]]if j<len(state)else []
    ss.cl.append([-z]+a+[v])
    if j:ss.cl.append([-z]+a+[state[j-1]])
   state=z0
  ss.cl.append(([-cond]if cond else [])+[state[-1]])
 def condsum(ss,vs,l,h,cond=0):
  ss.le(vs,h,cond);ss.ge(vs,l,cond)
def addcut(F,used,m,z0,ch,i,p):
 el,b,K=ch;v=np.array(p,int)
 cs=np.maximum(v@K,0)*el[i];rhs=int(v@b[:,i]+cs[i]-5*cs[z0]);by=[]
 for j in np.flatnonzero(cs):
  if j==z0:continue
  by.extend(used[j]*min(int(cs[j]),max(0,rhs)))
 # m=0 has known population five, so the condition is always satisfied.
 if rhs>0:F.ge(by,rhs,0 if i==z0 else used[i][0])
def paidprof(h,z,i):
 pth=Path(f'p-port-{h}-{z}-{i}.raw')
 if not pth.exists():
  a=subprocess.run(['./profile-paid',TD+'/t0.dat',TD+'/single.dat','strong34','maps168',str(h),str(z),str(i),'layout.raw'],check=True,capture_output=True)
  pth.write_bytes(a.stdout)
 return [list(map(int,l.split())) for l in pth.open()]
def singlecase(h,z,i,t,cuts, proofdir, allow_create=False):
 pr=paidprof(h,z,i);assert all(len(l)==75 for l in pr)
 m0,_,_=feat(h);lu={int(v):a for a,v in enumerate(m0)};m,Q,r,e=single(h,z,t);idx=np.array([lu[int(v)]for v in m]);A,ar=addinc(h,z,t);Q=np.vstack((Q,A[:,idx]));r=np.r_[r,ar]
 F=Formula();used=[];z0=list(m).index(0);cap=[]
 for a,v in enumerate(map(int,m)):
  bits=[i for i in range(24)if v>>i&1];c=5 if a==z0 else 1 if len(bits)>2 else min([2]+[2-((G[h][p]>>q)&1)-(G[h][p]&G[h][q]).bit_count() for p,q in combinations(bits,2)])
  assert c>=0;cap.append(c);vs=[]if a==z0 else[F.var() for j in range(c)];used.append(vs)
  for j in range(1,len(vs)):F.cl.append([-vs[j],vs[j-1]])
 seen=set()
 def cr(row,l,b):
  vs=[];sh=int(row[z0])*5
  for j in np.flatnonzero(row):
   if j==z0:continue
   c=int(row[j]);v=used[j]
   if c<0:sh+=c*len(v);v=[-x for x in v]
   vs.extend(v*abs(c))
  b=int(b)-sh;l=int(l)-sh if l is not None else None
  k=(tuple(vs),l,b)
  if k in seen:return
  seen.add(k);F.le(vs,b)
  if l is not None:F.ge(vs,l)
 for a,(v,b)in enumerate(zip(Q,r)):cr(v,b if a<e else None,b)
 groups={}
 for a,v in enumerate(map(int,m)):
  for tri in combinations([j for j in range(24)if v>>j&1],3):groups.setdefault(tri,[]).append(a)
 for a in groups.values():F.le([x for j in a for x in used[j]],1)
 sl=patterns(h,z)[idx];opp=patterns(h,1-z)[idx];cnt=[2-((r0//7+1)&(r0%7+1)).bit_count()%2 for r0 in range(49)]+[15]
 for j in range(24):
  if not(sum(uv(z))>>j&1):cnt[label(h,z,j)]-=1
 assert min(cnt)>=0 and sum(cnt)==75
 pick=[F.var()for _ in pr];F.condsum(pick,1,1);off=0
 for a,c in enumerate(cnt):
  row=sl==a;cr(row,c,c);js=np.flatnonzero(row)
  for n0,pp in enumerate(pr):
   dm=pp[off:off+c];assert a!=49 or len(set(dm))<=1
   if not dm:continue
   un=0
   for d in dm:un|=d
   for v,b in [(un,0)]+([(v,1)for v in dm]if c==2 else []):
    jj=[j for j in js if not(v>>int(opp[j])&1)];F.le([x for j in jj for x in used[j]],b-5*(z0 in jj),pick[n0])
  off+=c
 # On an occupied exterior type i, its remaining neighbors satisfy exact named SRG and signed eigenvector rows.
 fl,Y=info(h,z,t)[1:];Y=np.array(Y)[:,idx];rb=np.array([[int(v)>>j&1 for v in m]for j in range(24)]);gn=np.array([[(v>>j)&1 for j in range(24)]for v in G[h]])
 rq=2-rb-gn@rb;nc=len(m);el=(rb.T@rb<=1)
 for j in range(24):el&=~((rq[j]==0)[:,None]&(rb[j]>0)[None,:])
 for j in range(2):
  ar=np.stack((fl[j]==1,fl[j]==-1)).astype(int)@rb
  for sg in (-1,1):el&=~(((Y[j]==sg)|((Y[j]==0)&(ar[int(sg<0)]>=2)))[:,None]&(Y[j]==sg)[None,:])
 lo,hi=fastrel(tuple(t[8:]));el&=hi[sl[:,None],sl[None,:]];el&=~((opp[:,None]==49)&(opp[None,:]==49));el&=el.T.copy()
 labs=np.vstack((sl==49,opp==49)).astype(int);bl=[]
 for v in (z,z^1):
  bl.append([j for j in range(24)if not(sum(uv(v))>>j&1)and label(h,v,j)==49])
 beta=np.vstack((14-rb.sum(axis=0),rq,-4*Y-fl@rb,3*(1-labs)-np.vstack([rb[j].sum(axis=0)for j in bl])))
 ft=np.vstack((np.ones(nc,int),rb,Y,labs));ch=(el,beta,ft);cc=[]
 lut={int(v):i for i,v in enumerate(m)}
 for w,p in cuts:
  assert w in lut and len(p)==29 and all(type(v)==int for v in p)
  addcut(F,used,m,z0,ch,lut[w],p)
 bb=('p cnf %d %d\n'%(F.ids.top,len(F.cl))+''.join(' '.join(map(str,c))+' 0\n'for c in F.cl)).encode()
 sig=hashlib.sha256(bb).hexdigest()
 base=f'{h}-{z}-{i}.rup.gz.'
 import base64,gzip
 pp=sorted(Path(proofdir).glob(base+'*.b85'))
 if not pp:
  assert allow_create
  from pysat.solvers import Solver
  with Solver(name='g4',with_proof=True,bootstrap_with=F.cl)as sol:
   assert not sol.solve()
   proof=sol.get_proof()or[]
   if '0'not in proof:proof.append('0')
   import gzip
   txt=base64.b85encode(gzip.compress(('\n'.join(c for c in proof if c and not c.startswith(('d','c')))+'\n').encode(),mtime=0)).decode()
   for j in range(0,len(txt),40000): (Path(proofdir)/(base+('%02d.b85'%(j//40000)))).write_text(txt[j:j+40000]+'\n')
   pp=sorted(Path(proofdir).glob(base+'*.b85'))
 import gzip
 with tempfile.TemporaryDirectory()as td:
  pt=Path(td)/'cnf';pt.write_bytes(bb);v=subprocess.run(['./rupcheck',str(pt)],input=gzip.decompress(base64.b85decode(''.join(q.read_text().strip()for q in pp))),capture_output=True,check=True)
 return len(pr),sig,v.stdout.decode().strip()
