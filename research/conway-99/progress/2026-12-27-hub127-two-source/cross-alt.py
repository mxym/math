import sys,types,os,time
os.environ['OPENBLAS_NUM_THREADS']='1'
def add(name,code):
 m=types.ModuleType(name);sys.modules[name]=m;exec(code,m.__dict__);return m
import common as c,frames as f,rays as r
import numpy as np
R=list(c.labels)
def action(h):
 g=[2*h+(t%2) if t//2==6 else 12+(t%2)if t//2==h else t for t in range(14)]
 return [0]+[1+g[t]for t in range(14)]+[c.labels[tuple(sorted((g[i],g[j])))]for i,j in R]
def dH(h):
 return np.array([-2]+[2 if t//2==h else 0 for t in range(14)]+[-int(i//2==h or j//2==h)for i,j in R],dtype=np.int64)
def chart(state):
 C,G,dom,col=state;Q=np.array([[27*(i==j)+1-9*(G[i]>>j&1)for j in range(len(C))]for i in range(len(C))],dtype=np.int64);L,M=r.ei(Q);ls=L**2;cache=[]
 for e,ol in dom.items():
  inc=np.array(ol,dtype=np.uint64);qc=1-9*np.array([inc>>np.uint64(j)&np.uint64(1)for j in range(len(C))],dtype=np.int64).T
  be=28*ls-((qc@M)*qc).sum(axis=1);cache.append((e,qc,be))
 return C,L,M,cache
def rr(state,h,host):
 C,L,M,cache=host;ls=L**2;p,n,y,z,pr,v=[np.array(q,dtype=np.int64)for q in state[3]];w0=2*v-dH(6);ws=r.ws[:,action(h)].astype(np.int64)
 a=(ws@(pr+4*p)==0);ii= np.flatnonzero(a)
 va=(ws[ii]+dH(h))//2;vb=(dH(h)-ws[ii])//2
 for x in (v,dH(6)-v,y,z):
  for vx in (va,vb):
   dif=x[None,:]-vx;n2=(dif*dif).sum(axis=1);u=abs(dif).max(axis=1)
   ii0=(n2>=14)&~(((n2==18)|(n2==26))&(u<=1))
   a[ii[~ii0]]=0
 ii=np.flatnonzero(a);sc=ws[ii,:][:,C];a=sc@M;b=72*ls-63*(a*sc).sum(axis=1);ok=b>=0
 for e,qc,be in cache:
  ind=np.flatnonzero(ok)
  if len(ind)==0:break
  g=ls*ws[ii[ind],e,None]-a[ind]@qc.T
  assert abs(g).max(initial=0)<300000000
  ok[ind]&=((b[ind,None]*be[None,:]>=63*g**2)&(be[None,:]>=0)).any(axis=1)
 return list(map(int,ii[ok]))

import join as j

G0=list(range(14));stdS,gg,by=j.tab();tab0=j.table2(by);g99=[ [0]+[1+i for i in g]+[c.labels[tuple(sorted((g[x],g[y])))] for x,y in R] for g in gg];qq=[];siwi={}
for si,s in enumerate(stdS):
 for q0 in c.scale(s,G0,True):siwi[si,q0[3]]=len(qq);qq.append(q0)
from functools import lru_cache
@lru_cache(maxsize=702)
def seed(i):return c.seed(qq[i])
Gg=np.zeros((99,99),dtype=np.int16)
for i in range(14):Gg[0,i+1]=Gg[i+1,0]=1;Gg[i+1,1+(i^1)]=1
for ix,e in c.labels.items():
 for i in ix:Gg[e,i+1]=Gg[i+1,e]=1

def bits(a):return c.bm(i for i,v in enumerate(a) if v)


indices={z.tobytes():ix for ix,z in enumerate(r.ws.astype(np.int8))};indices.update({(-z).tobytes():ix for ix,z in enumerate(r.ws.astype(np.int8))});
import json,base64,zlib
reg={}
for line in sys.stdin:
 line=line.strip()
 if line=='ENDCACHE':break
 if line.startswith('PACK '):
  for i,a in json.loads(zlib.decompress(base64.b85decode(line[5:]))):reg[i]=list(map(set,a))
assert set(reg)==set(range(702))-set([3,4,5,6,7,8,9,10,11,18,19,20,21,22,23,24,25,26,27,28,29,39,40,42,43,44,54,55,56,57,58,59,69,70,72,73,74,105,106,107,114,115,116,188,189,190,191,231,232,233,234,235,236,237,238,239,240,241,242,273,274,275,282,283,284,289,309,310,311,312,313,314,318,319,320,333,334,335,345,346,347,348,349,350,354,355,356,358,359,360,361,362,381,382,383,385,386,387,388,389,390,391,392,396,397,398,408,409,410,414,415,416,423,424,425,432,433,434,438,439,440,441,442,443,447,448,449,453,454,455,462,463,464,480,481,482,483,484,485,488,498,499,500,510,511,512,522,523,524,597,598,599,612,613,614])

def sample(i,h,limit=0):
 ss=seed(i);aa=sorted(reg[i][h]);p0,n0,x0,w0,k0,ed=qq[i];ps,ns,ys,zs,rs,vs=[np.array(q)for q in ss[3]];wc=2*vs-dH(6);swap=action(h);rbase=c.fieldbits(p0,n0,x0,w0);yp=c.bm(ii for ii,vi in enumerate(vs)if vi>0);yn=c.bm(ii for ii,vi in enumerate(vs)if vi<0); skip=set([3,4,5,6,7,8,9,10,11,18,19,20,21,22,23,24,25,26,27,28,29,39,40,42,43,44,54,55,56,57,58,59,69,70,72,73,74,105,106,107,114,115,116,188,189,190,191,231,232,233,234,235,236,237,238,239,240,241,242,273,274,275,282,283,284,289,309,310,311,312,313,314,318,319,320,333,334,335,345,346,347,348,349,350,354,355,356,358,359,360,361,362,381,382,383,385,386,387,388,389,390,391,392,396,397,398,408,409,410,414,415,416,423,424,425,432,433,434,438,439,440,441,442,443,447,448,449,453,454,455,462,463,464,480,481,482,483,484,485,488,498,499,500,510,511,512,522,523,524,597,598,599,612,613,614]);stats=[0]*9;olds=[];tim=time.time()
 for ix in aa:
  d,ta,tw=r.frames[ix]
  if mode=='four' and d!=56:continue
  for ep in (0,1):
   F=[i for i in range(12) if not d>>(i//2)&1]
   for g in range(6):
    if d>>g&1:
     a = 2*g+int(not(ta>>(2*g)&1));a^=ep;F.extend((a,a^1))
   F+=[12,13];mu=[0]+[1+x for x in F]+[c.labels[tuple(sorted((F[x],F[y])))]for x,y in R];mu=[swap[u]for u in mu];inv=[mu.index(u)for u in range(99)];ww=sum((int(not(tw>>F[u]&1))^ep)<<u for u in range(6));tb=tab0[ww];pp,nn,uu=tb['P'],tb['N'],tb['U'];p,n,x,K,vp,vn=(j.trmask(m,inv)for m in(p0,n0,x0,k0,yp,yn));U=p|x;wt2=r.ws[ix,swap];ws2=-wt2 if ep else wt2
   va=(dH(h)+ws2)//2
   yv2=int(ys@va);w1v2=int(wc@va); data=j.cbits(wc[mu]);vv=3*(j.pop(pp,p)+j.pop(nn,n)-j.pop(pp,n)-j.pop(nn,p));sel=vv==yv2+18+7*(j.pop(uu,p)-j.pop(uu,n));sel &= vv==(j.pop(pp,vp)-j.pop(pp,vn)-j.pop(nn,vp)+j.pop(nn,vn))+18+7*(j.pop(pp,U)-j.pop(nn,U));sel &= sum(v*(3*(j.pop(pp,a)-j.pop(nn,a))-7*j.pop(uu,a)) for v,a in data.items())==w1v2
   # All source sources in the standard frame have exactly this V; catch any canonical sign error.
   wx=c.bm([1+i for i in(7,9,11,12,13)]+[c.labels[i,j]for i,j in c.combinations((6,8,10),2)])
   wm=c.bm([0,7,9,11]+[c.labels[i,j]for i,j in c.combinations((7,9,11),2)]+[c.labels[i,j]for i in(7,9,11)for j in(12,13)]+[c.labels[i,12+int(not(ww>>i&1))]for i in range(6)])
   assert np.array_equal(va[mu],np.array([(wx>>u&1)-(wm>>u&1) for u in range(99)]))
   rev={}; r0=tuple(j.trmask(m,inv)for m in rbase);er={tuple(sorted((inv[a],inv[b])))for a,b in ed};a1=j.reroot(ss,inv);sel0=np.flatnonzero(sel);stats[0]+=len(sel0)
   for ii in sel0:
    qP,qN,qX,si,mi=tb['sm'][int(ii)];g=gg[mi];o=siwi[si,c.bm(u for u in range(6)if (ww>>g[u]&1)^(g[12]&1))];
    if o in skip: continue
    if mi not in rev:
     turn=[mu[k]for k in g99[mi]];hh=(turn.index(13)-1)//2;assert hh!=(6)
     refw=wc[turn][action(hh)].astype(np.int8).tobytes();rev[mi]=(hh,indices[refw])
    hr,jr=rev[mi]
    if jr not in reg[o][hr]:continue
    stats[1]+=1;r2=c.fieldbits(qP,qN,qX,ww);d0=c.restrict(p,r2)
    if d0!=c.restrict(qP,r0)or c.dotr(r0,r2)!=12*(p&qP).bit_count()-d0+98:continue
    stats[2]+=1;q2=qq[o];mm=g99[mi];K2=j.trmask(q2[4],mm);ee={tuple(sorted((mm[a],mm[b])))for a,b in q2[5]};com=K&K2
    if any(com>>a&com>>b&1 and(a,b)not in ee for a,b in er)or any(com>>a&com>>b&1 and(a,b)not in er for a,b in ee):continue
    stats[3]+=1
    if not c.checkoverlay(p,qP,r0,r2,K,er,K2,ee):continue
    stats[4]+=1
    stat,nodes,done=j.join(a1,j.reroot(seed(o),mm),limit);stats[4+min(stat,4)]+=1
    if stat>=4:olds.append([ix,ep,o,mi,stat,nodes]);

 return stats,olds

# An output cutoff is not an exclusion. The certificate requires every row's open list to be empty.
from pathlib import Path
mode=sys.argv[1]; lo,hi=map(int,sys.argv[2:4]); limit=35
assert mode in ('active','four') and 0<=lo<hi<=702
root=Path(__file__).resolve().parent
expected={}
for path in sorted(root.glob(mode+'-?.tsv')):
 for line in path.read_text().splitlines():
  values=list(map(int,line.split()))
  assert len(values)==11 and tuple(values[:2]) not in expected
  expected[tuple(values[:2])]=values[2:]
groups=range(3) if mode=='active' else range(3,6)
assert set(expected)=={(i,h) for i in reg for h in groups}
stage=[0]*9
for i in range(lo,hi):
 if i not in reg:continue
 for h in groups:
  stats,ol=sample(i,h,limit)
  assert not ol and stats[-1]==0 and stats[4]==sum(stats[5:]),(i,h,stats,ol)
  assert stats==expected[i,h],(i,h,stats,expected[i,h])
  stage=[a+b for a,b in zip(stats,stage)]
 print("checked",i,flush=True)
print("PASS",mode,lo,hi,stage)
