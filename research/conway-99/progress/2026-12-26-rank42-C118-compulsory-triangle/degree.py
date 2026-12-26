import json,base64,zlib
from pathlib import Path
import json,sys,itertools
from math import comb
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
import numpy as np
six=Path(sys.argv[1])/'verify.py';old=Path(sys.argv[2])/'verify.py'
hhsrc=old.read_text().rsplit("if __name__=='__main__':",1)[0];ss=six.read_text().rsplit("if __name__=='__main__':",1)[0];base={};exec(hhsrc,base);wbase={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [118]:'),wbase)
mo=[(e,2,m,c)for e,m,c,_ in wbase['both'](35,7,2,64)if wbase['walkcut'](35,7,e,2,m,c)];st,Mix=base['apply'](mo,base['wipt']())

EE=118;TT=2;SILENT=2;PP=0;NN=1
assert (len(mo),st['short_hist'],st['walk_hist'],st['edge_mix'],len(Mix))==(122,153,115,2272,1769)
import itertools,json,zlib,base64,sys,inspect
from itertools import combinations,combinations_with_replacement
from collections import Counter
from math import comb
from functools import cache
from pathlib import Path
import numpy as np

from scipy.sparse import csr_matrix

src=old.read_text().rsplit("if __name__=='__main__':",1)[0];z={};exec(src.replace('lb_cut(35,e,U,dS)','lb_cut(34,e,U,dS)'),z);ss=six.read_text().rsplit("if __name__=='__main__':",1)[0];wr={};eds=sorted({EE-di for row in Mix for di in row[-1][0]});exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in '+repr(eds)+':'),wr);rr=set((e,t,m,c)for t in range(TT+1) for e,m,c,_ in wr['both'](34,6,t,64)if wr['walkcut'](34,6,e,t,m,c));print('R34',len(rr),flush=True)
@cache
def sure(e,t,M,c,h):
 if (e,t,M,c)not in rr:return False
 lo,hi=z['cutbound'](e,t,M,c,h);return lo<=hi and bool(z['parity'](e,t,M,c,h))
@cache
def part(n,a,b,S):return tuple(t for t in combinations_with_replacement(range(a,b+1),n)if sum(t)<=S)
@cache
def graphical(q):
 q=sorted(q,reverse=True);return sum(q)%2==0 and all(sum(q[:k])<=k*(k-1)+sum(min(k,v)for v in q[k:])for k in range(1,len(q)+1))
@cache
def missingG(seq,pairs):
 # Require graphical sequence with the pair(s) of marked neighbors not an edge.
 n=len(seq);gg=tuple(set(tuple(sorted(p))for p in pairs));
 if not graphical(seq):return False
 if not gg:return True
 @cache
 def rec(q):
  u=max(range(n),key=lambda i:q[i]);d=q[u];
  if not d:return True
  nbr=[i for i in range(n)if i!=u and q[i]and tuple(sorted((u,i)))not in gg]
  for pp in combinations(nbr,d):
   v=list(q);v[u]=0
   for i in pp:v[i]-=1
   if graphical(tuple(v))and rec(tuple(v)):return True
  return False
 return rec(seq)
def generate(row):
 e,t,M,c,h,pla=row;d,ns,G,w,L,H,bd=pla;I=range(len(d));r=(M-2*e-6*t)//2-4*c;tv=sum(abs(x-y)*G[i][j]for i,x in enumerate(d)for j,y in enumerate(d[:i]));hb=r-tv//2;assert tv%2==0
 keys=[(i,j,l,m)for i,x in enumerate(d)for j,y in enumerate(d)for m in range(2)for l in range(min(x,y)-m)];ix={a:i for i,a in enumerate(keys)};tr=list(combinations_with_replacement(I,3));mi={a:i for i,a in enumerate(tr)};cols=[]
 for i,di in enumerate(d):
  cl=set()
  for a in itertools.product(*[range(min(di,ns[j]-(i==j),G[i][j]*(1+(i==j)))+1)for j in I]):
   if sum(a)!=di:continue
   F=sum(v*di0 for v,di0 in zip(a,d));dq=tuple((h[j]if j<len(h)else 0)-(j==di)-sum(x for x,dd in zip(a,d)if dd==j)+sum(x for x,dd in zip(a,d)if dd==j+1)for j in range(max(d)+1));m1=M-di*di-2*F+di
   bas=[max(0,di-dj)for dj in d];s0=sum(x*y for x,y in zip(bas,a));
   for hs in range(hb+1):
    if (s0+hs)%2:continue
    sv=(s0+hs)//2;er=F-di*di+2*sv
    if er<0:continue
    for tau in range(max(0,di-7),min(t,di//2)+1):
     cv=comb(di,2)-sv-tau
     if cv<0 or cv+er>34-di or not sure(e-di,t-tau,m1,c-cv,dq):continue
     groups=[part(cnt,b0,min(di-1,sv,b0+hs),2*sv)for cnt,b0 in zip(a,bas)]
     for kv in itertools.product(*groups):
      vv=tuple(k for b in kv for k in b);jj=tuple(j for j,b in enumerate(kv)for _ in b)
      if sum(vv)!=2*sv or not graphical(vv):continue
      pp=tuple(combinations(range(di),2));
      for mat in combinations(pp,tau):
       mk=set(x for p in mat for x in p)
       if len(mk)!=2*tau or not missingG(vv,mat):continue
       zz=[0]*len(keys);cc=[0]*len(tr);ok=True
       for k,(j,nu)in enumerate(zip(jj,vv)):
        ma=int(k in mk);ly=di-1-ma-nu
        if (i,j,ly,ma)not in ix:ok=False;break
        zz[ix[i,j,ly,ma]]+=1
       if not ok:continue
       for x,y in mat:cc[mi[tuple(sorted((i,jj[x],jj[y])))]]+=1
       cl.add((i,F,sv,tuple(zz),tuple(cc)))
  cols.extend(sorted(cl))
 if len(set(c[0]for c in cols))<len(d):return None,len(cols)
 K=np.array([v[0]for v in cols]);F=np.array([v[1]for v in cols]);sv=np.array([v[2]for v in cols]);Z=np.array([v[3]for v in cols]).T;Q=np.array([v[4]for v in cols]).T;A=[];bb=[]
 for i in I:
  A.append(K==i);bb.append(ns[i]);
  for j in I:
   A.append(sum(Z[ix[p]]for p in keys if p[:2]==(i,j)));bb.append(G[i][j]*(1+(i==j)))
   if i<j:
    for p in keys:
     if p[:2]!=(i,j):continue
     A.append(Z[ix[p]]-Z[ix[(j,i,p[2],p[3])]]);bb.append(0)
 for it,p in enumerate(tr):
  for i in set(p):A.append(3*(K==i)*Q[it]-p.count(i)*Q[it]);bb.append(0)
 A.extend([sv,Q.sum(0)]);bb.extend([r,3*t]);dd=np.array([d[i] for i in K]);er=F-dd**2+2*sv;silen=((dd%2!=0)&(er==0)&(Q.sum(0)==0)).astype(np.int64);U=np.array([F**2,-F**2,silen]);v=np.array([H,-L,SILENT]);return (np.array(A),np.array(bb),U,v,cols,keys),len(cols)
from collections import Counter
import base64,zlib,json,itertools
def screen(row,silent):
 e,t,M,c,h,p=row;D,N,G,w,V,W,bd=p;d=dict(zip(D,N));H=(M-2*e-6*t)//2-4*c-sum(abs(a-D[j])*G[i][j]for i,a in enumerate(D)for j in range(i))//2
 B=[sum(max(D[j]-dd,0)*G[i][j]for j in range(len(D)))for i,dd in enumerate(D)]
 # unrestricted active parity capacity: need enough defects or preexisting upward neighbours plus triangle exceptions.
 # each actual triangle incidence may rescue an odd coordinate; sites of degree>=8 need di-7 incidences per site (must-cover).
 od=[i for i in range(len(D))if D[i]%2];un=sum(max(n*(dd-7),0)for dd,n in zip(D,N)if dd%2==0)
 req=sum(max(N[i]-B[i],0)for i in od)-silent-(3*t-un); 
 if req>2*H:return False
 return True


from itertools import product,combinations,combinations_with_replacement
import numpy as np
def allstars(e,T,M,hh,ho,mcuts=True):
 D=[i for i,n in enumerate(hh)if n];O=[i for i,n in enumerate(ho)if n];ds=D+O;ns=[hh[i]for i in D]+[ho[i]for i in O];k=len(D);L=len(ds);I=range(L);V=[]
 from functools import cache
 @cache
 def sub(d_list,cap,total):
  if not cap:return [((),0)]if not total else []
  return [((j,)+r,v+j*d_list[0])for j in range(max(0,total-sum(cap[1:])),min(total,cap[0])+1)for r,v in sub(d_list[1:],cap[1:],total-j)]
 def avail(kk,idx):return tuple(ns[j]-(j==idx)for j in kk)
 for i,d in enumerate(ds):
  A=sub(tuple(D),avail(range(k),i),d);B=sub(tuple(O),avail(range(k,L),i),14-d);gb={}
  for c,w in B:gb.setdefault(w,[]).append(c)
  for q,F in A:
   w=(82 if i<k else 70)-d-F
   for z in gb.get(w,()):
    if i>=k:
     ext={x:n for x,n in zip(O,z)};r=119-e
     if d==5+r and any(n for x,n in ext.items()if x not in (2,3,4)):continue
     if 5+r in O and d!=5+r:
      seen=ext.get(5+r,0)
      if seen and d not in (2,3,4)or not seen and d not in (3,4,5):continue
     if e==117 and d==6 and ext.get(6,0):continue
    V.append((i,q+z))
 if len(set(v[0]for v in V))!=L:return 'empty',
 K=np.array([i for i,q in V],np.int8);Q=np.array([q for i,q in V],np.int16).T;CM=np.array([K==i for i in I],np.int16)
 tr=[t for t in combinations_with_replacement(I,3)if not(T==0 and max(t)<k)and all(ns[i]>=t.count(i)for i in t)]
 EQ=[];RB=[];IQ=[];IB=[]
 def add(x,y):EQ.append(x);RB.append(y)
 def ap(x,t):return np.r_[x,np.array(t,np.int16)]
 def star(x):return ap(x,[0]*len(tr))
 def tri(y):return ap(np.zeros(len(K),np.int16),y)
 for i in I:add(star(CM[i]),ns[i])
 add(tri([1]*len(tr)),231)
 for i,j in combinations(I,2):add(star(CM[i]*Q[j]-CM[j]*Q[i]),0)
 for i in I:
  for j in range(i+1):
   if i==j:add(star(Q[i]*(Q[i]-1)+CM[i]*Q[i]),2*ns[i]*(ns[i]-1))
   else:add(star(Q[i]*Q[j]+CM[i]*Q[j]),2*ns[i]*ns[j])
   get=lambda a:a.count(i)*(a.count(i)-1) if i==j else a.count(i)*a.count(j)
   add(ap(CM[i]*Q[j],[-get(a) for a in tr]),0)
 if T:add(tri([int(max(z)<k)for z in tr]),T)
 for i in I:
  other=(list(range(k))if i<k else list(I))
  hats={tuple(v)for m in [1,2]for v in combinations(I,m)}|{tuple(range(k)),tuple(range(k,L))}
  if mcuts:hats|={tuple(v)for v in combinations(I,3)}
  for S in sorted(hats):
   # q_S odd contributes at least one directed pair crossing cut in matching on each actual neighborhood
   nr=Q[list(S)].sum(0)
   sh=[sum(1 for j,a in enumerate(t0)if a==i and all(t0[h]in S for h in range(3)if h!=j)) for t0 in tr]
   IQ.append(ap(CM[i]*(nr//2),[-count for count in sh]));IB.append(0)
 E=np.array(EQ,np.int16);U=np.array(IQ,np.int16);b=np.array(RB,np.int64);u=np.array(IB,np.int64)
 return E,b,U,u,(K,tuple(D),Q,k,len(tr))

def extH(e,t,M):
 S0=490-2*e;V0=12*35-2*e+2*35*35-M;out=[]
 for a in range(65):
  for b in range(65-a):
   for cc6 in range(2):
    # if a at q2, b at q3 and z at q6, moments determine 4/5
    p=S0-256+2*a+b-2*cc6;c=64-a-b-cc6-p
    if min(c,p)>=0 and 4*a+9*b+16*c+25*p+36*cc6==V0:out.append([0,0,a,b,c,p,cc6])
 return sorted(out)
CERTS={}
for z64 in (Path(__file__).parent/'degree-prices.b64').read_text().split():
 d=json.loads(zlib.decompress(base64.b64decode(z64)));assert not set(CERTS)&set(d);CERTS.update(d)
seen=set()
def check(key,A,b,U,c,tot):
 A=csr_matrix(A,dtype=np.int64);U=csr_matrix(U,dtype=np.int64);C=vstack([A,U],format='csr',dtype=np.int64);b=np.r_[b,c].astype(np.int64)
 gap,pr,z=CERTS[key];assert min(gap,-pr)>-1 and key not in seen
 w=np.zeros(len(b),dtype=np.int64)
 for i,x in z:w[i]=x
 assert min(w[A.shape[0]:])>=0
 # prove int64 matrix arithmetic safe using a coarse absolute envelope
 assert int(np.max(np.abs(w)))*len(b)*max(int(max(np.abs(C.data))),int(max(np.abs(b))))+gap*tot<2**63
 mn=int(min(np.asarray(C.T@w).ravel()));value=int(w@b)+gap*tot
 assert mn+gap>=0 and value==pr<0;(seen.add(key));print(key,C.shape,pr)
 return pr
from scipy.sparse import vstack,hstack,block_diag,coo_matrix
for j in [6]:

 row=Mix[j];e,t,M,c,h,p=row;ds,ns,G,w,V,W,bd=p
 inner,n=generate(row);assert inner is not None
 aa,bb,ii,ib,cols,keys=inner
 # cube signatures align actual inside stars on degree, neighbour counts sorted by inside degrees
 def ctag(q):
  i,F,s,Z,cc=q; g={d:0 for d in ds}
  for y,(a,b,l,tt)in zip(Z,keys):g[ds[b]]+=y
  return ds[i],tuple(g[d]for d in sorted(ds))
 tags=[ctag(x)for x in cols];ts=sorted(set(tags));ix={t:i for i,t in enumerate(ts)};zid=[ix[t]for t in tags];L0=coo_matrix((np.ones(n),(zid,np.arange(n))),shape=(len(ts),n)).tocsr()
 h0=h;OO=extH(e,t,M);assert len(OO)==(10 if j==131 else 11)
 for l,OO0 in enumerate(OO):
  if l<6:continue
  D0=allstars(e,t,M,h0,OO0,False)
  assert len(D0)>1
  ey,by,uy,cy,(K,Ds,Q,k,nt)=D0
  tags1=[(Ds[i],tuple(int(x)for x in Q[:k,b]))if i<k else None for b,i in enumerate(K)];take=np.r_[[t is None or t in ix for t in tags1],[True]*nt].astype(bool)
  # compress zero impossible rows; complete inside cross and proper same-level links.
  tgood=[v for v in tags1 if v is None or v in ix];positions=[i for i,v in enumerate(tgood)if v is not None];L1=coo_matrix((-np.ones(len(positions)),([ix[tgood[i]]for i in positions],positions)),shape=(len(ts),sum(take))).tocsr()
  A=vstack([block_diag([csr_matrix(aa),csr_matrix(ey[:,take])]),hstack([L0,L1])],format='csr');b=np.r_[bb,by,np.zeros(len(ts))];U=block_diag([csr_matrix(ii),csr_matrix(-uy[:,take])],format='csr');c=np.r_[ib,-cy]
  check(str(j)+'/'+str(l),A,b,U,c,365)


from itertools import product,combinations,combinations_with_replacement
import numpy as np
def normstars(e,T,M,hh,ho,dist,mcuts=False):
 alloc=Counter(zip(dist[0],dist[1]));tc=Counter(dist[0]);cells={(a,6):n-tc[a]for a,n in enumerate(hh)if n-tc[a]};cells.update(alloc);colors=sorted(cells);D=[a for a,f in colors];O=[i for i,n in enumerate(ho)if n];ds=D+O;ns=[cells[z]for z in colors]+[ho[i]for i in O];k=len(D);L=len(ds);I=range(L);V=[]
 h=sum(alloc.values());special=tuple(j for j,(d,f)in enumerate(colors)if f!=6);Sn=sum(hh)
 norms=[frozenset([((a*3)%7,(b*3)%7)for a in range(7)for b in range(7)if (a*a+b*b)%7==t])for t in range(7)]
 circles=[frozenset([ (a,b)for a in range(7)for b in range(7)if (a*a+b*b)%7==t])for t in range(7)]
 from functools import lru_cache
 @lru_cache(None)
 def sums(seq):
  if not seq:return frozenset([(0,0)])
  return frozenset([((a+c)%7,(b+d)%7)for a,b in sums(seq[:-1])for c,d in circles[seq[-1]]])
 def qn(q):return tuple(sorted(f for z,(d,f)in zip(q,colors)for _ in range(z)))
 from functools import cache
 @cache
 def sub(d_list,cap,total):
  if not cap:return [((),0)]if not total else []
  return [((j,)+r,v+j*d_list[0])for j in range(max(0,total-sum(cap[1:])),min(total,cap[0])+1)for r,v in sub(d_list[1:],cap[1:],total-j)]
 def avail(kk,idx):return tuple(ns[j]-(j==idx)for j in kk)
 for i,d in enumerate(ds):
  A=sub(tuple(D),avail(range(k),i),d);B=sub(tuple(O),avail(range(k,L),i),14-d);gb={}
  for c,w in B:gb.setdefault(w,[]).append(c)
  for q,F in A:
   if not sums(qn(q)).intersection(norms[colors[i][1] if i<k else 0]):continue
   w=(82 if i<k else 70)-d-F
   for z in gb.get(w,()):
    nu=sum(q[j]for j in special);nq3=z[O.index(3)]if 3 in O else 0
    if i>=k and d==3 and not nu:continue
    if nq3+nu>2*h+12*(i in special):continue
    if i>=k:
     ext={x:n for x,n in zip(O,z)};r=119-e
     if d==5+r and any(n for x,n in ext.items()if x not in (2,3,4)):continue
     if 5+r in O and d!=5+r:
      seen=ext.get(5+r,0)
      if seen and d not in (2,3,4)or not seen and d not in (3,4,5):continue
     if e==117 and d==6 and ext.get(6,0):continue
    V.append((i,q+z))
 if len(set(v[0]for v in V))!=L:return 'empty',
 K=np.array([i for i,q in V],np.int8);Q=np.array([q for i,q in V],np.int16).T;CM=np.array([K==i for i in I],np.int16)
 tr=[t for t in combinations_with_replacement(I,3)if not(T==0 and max(t)<k)and all(ns[i]>=t.count(i)for i in t)]
 EQ=[];RB=[];IQ=[];IB=[]
 def add(x,y):EQ.append(x);RB.append(y)
 def ap(x,t):return np.r_[x,np.array(t,np.int16)]
 def star(x):return ap(x,[0]*len(tr))
 def tri(y):return ap(np.zeros(len(K),np.int16),y)
 for i in I:add(star(CM[i]),ns[i])
 add(tri([1]*len(tr)),231)
 for i,j in combinations(I,2):add(star(CM[i]*Q[j]-CM[j]*Q[i]),0)
 for i in I:
  for j in range(i+1):
   if i==j:add(star(Q[i]*(Q[i]-1)+CM[i]*Q[i]),2*ns[i]*(ns[i]-1))
   else:add(star(Q[i]*Q[j]+CM[i]*Q[j]),2*ns[i]*ns[j])
   get=lambda a:a.count(i)*(a.count(i)-1) if i==j else a.count(i)*a.count(j)
   add(ap(CM[i]*Q[j],[-get(a) for a in tr]),0)
 if T:add(tri([int(max(z)<k)for z in tr]),T)
 for i in I:
  other=(list(range(k))if i<k else list(I))
  hats={tuple(v)for m in [1,2]for v in combinations(I,m)}|{tuple(range(k)),tuple(range(k,L))}
  if mcuts:hats|={tuple(v)for v in combinations(I,3)}
  for S in sorted(hats):
   # q_S odd contributes at least one directed pair crossing cut in matching on each actual neighborhood
   nr=Q[list(S)].sum(0)
   sh=[sum(1 for j,a in enumerate(t0)if a==i and all(t0[h]in S for h in range(3)if h!=j)) for t0 in tr]
   IQ.append(ap(CM[i]*(nr//2),[-count for count in sh]));IB.append(0)
 E=np.array(EQ,np.int16);U=np.array(IQ,np.int16);b=np.array(RB,np.int64);u=np.array(IB,np.int64)
 return E,b,U,u,(K,tuple(D),Q,k,len(tr),colors,tr,ns,O)
from functools import lru_cache
@lru_cache(None)
def edcap(seq,marked):
 # normalized central norm1 at (1,0); neighbor grey coded norm 7+1 iff also silent
 # sum of actual edge values= -32, all even. Data only need a necessary minimum.
 if not seq:return {(0,0):0} if not marked else {}
 c=seq[-1];norm=c%7;eng=[0,8,16,10,18,12,6][norm];P={}
 for flag in range(min(1,marked)+1):
  prev=edcap(seq[:-1],marked-flag);low=-(8+eng)//2-4*flag;step=4 if c>=7 else 2
  for a in range(7):
   for b in range(7):
    if (a*a+b*b)%7!=norm:continue
    cost=next(k for k in range(low,low+7*step)if k%7==a and not k%step)
    for (gx,gy),pr in prev.items():
     v=((gx+a)%7,(gy+b)%7);P[v]=min(P.get(v,100000),pr+cost)
 return P
def etau(seq):
 # at most 2 actual triangles total; use exactly #marked incident edges
 for t in range(3):
  if edcap(tuple(sorted(seq)),2*t).get((3,0),1000)<=-32:return t
 return 3

from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import time
def normcase(h0,ho,dist):
 r=normstars(118,2,0,h0,ho,dist)
 if len(r)==1:return -1,0
 e,b,i,v,md=r
 K,D,Q,k,nt,colors,tr,ns,O=md
 # added colour-aware row inequalities: for all centers, sum_{inner neighbor} #(that neighbor's special contacts)+ #q3 + #(special neighbors)<=2h+12 1_if_special; use class-aggregate and edge-swapping
 h=len(dist[0]);I=range(len(ns));groups=[a for a,(d,f) in enumerate(colors)if f!=6];qU=Q[groups].sum(0);Zu=np.zeros(len(K)) if 3 not in O else Q[k+O.index(3)];iq=[];iqb=[]
 for a in I:
  c=(K==a)*(2*h+12*(a in groups)-qU-Zu)-(K<k)*Q[a]*qU
  iq.append(np.r_[c,np.zeros(nt)]);iqb.append(0)
 # Both norm-one sites in family C must be silent, because <=1 is excluded by the previous whole mother theorem.
 def tcost(idx,col):
  if idx>=k or colors[idx][1]!=1:return 0
  seq=tuple(sorted((8 if f==1 else f)for h,(d,f) in zip(Q[:k,col],colors)for _ in range(h)))
  return etau(seq)
 tb=np.array([tcost(j,p)for p,j in enumerate(K)])
 for j,(d,f)in enumerate(colors):
  if f!=1:continue
  weight=[z.count(j) if max(z)<k else 0 for z in tr]
  iq.append(np.r_[-(K==j).astype(int)*tb,np.array(weight)]);iqb.append(0)
 # exterior footprint containing precisely one live row cannot have binary sum zero.
 ksil=[j for j,z in enumerate(colors)if z[1]==1]
 live=Q[:k].sum(0)-Q[ksil].sum(0)
 iq.append(np.r_[-(live==1).astype(int),np.zeros(nt)]);iqb.append(0)
 i=csr_matrix(np.vstack((i,iq)));v=np.r_[v,iqb];e=csr_matrix(e)
 return e,b,i,v,md

def linked(row,inn,O,dist):
 aa,bb,ii,ib,cols,keys=inn;ns0=len(cols);e,t,M,c,h,p=row;ds,ns,G,w,V,W,bd=p
 outer=normcase(h,O,dist)
 if len(outer)==2:return -1
 ey,by,uy,cy,(K,Ds,Q,k,nt,colors,tr,nsfull,Ex)=outer
 def ctag(q):
  i,F,s,Z,cc=q;g={d:0 for d in ds}
  for y,(a,b,l,tt)in zip(Z,keys):g[ds[b]]+=y
  return ds[i],tuple(g[d]for d in sorted(ds))
 tags=[ctag(x)for x in cols];ts=sorted(set(tags));ix={t:i for i,t in enumerate(ts)};zid=[ix[t]for t in tags];L0=coo_matrix((np.ones(ns0),(zid,np.arange(ns0))),shape=(len(ts),ns0)).tocsr()
 forc=np.array([int(ds[i]%2 and F-ds[i]**2+2*s==0 and sum(cc)==0)for i,F,s,Z,cc in cols]);R0=L0.multiply(forc[None,:]).tocsr()
 XX=np.array([Q[[i for i,d in enumerate(Ds)if d==a]].sum(0)for a in sorted(ds)])
 tags1=[(Ds[i],tuple(int(x)for x in XX[:,v])) if i<k else None for v,i in enumerate(K)];keep0=[t is None or t in ix for t in tags1];take=np.r_[keep0,[True]*nt].astype(bool)
 loc0=[z for z,(v,l)in enumerate(zip(tags1,keep0))if l];tgood=[tags1[z]for z in loc0];positions=[i for i,v in enumerate(tgood)if v is not None];shi=(len(ts),sum(take))
 L1=coo_matrix((-np.ones(len(positions)),([ix[tgood[i]]for i in positions],positions)),shape=shi).tocsr()
 isSil=[j for j in positions if colors[K[loc0[j]]][1]in (1,)]
 R1=coo_matrix((-np.ones(len(isSil)),([ix[tgood[i]]for i in isSil],isSil)),shape=shi).tocsr()
 A=vstack([block_diag([csr_matrix(aa),csr_matrix(ey[:,take])]),hstack([L0,L1])],format='csr');b=np.r_[bb,by,np.zeros(len(ts))]; U=vstack([block_diag([csr_matrix(ii),csr_matrix(-uy[:,take])]),hstack([R0,R1])],format='csr');c=np.r_[ib,-cy,np.zeros(len(ts))]
 return A,b,U,c

row=Mix[6];e,t,M,c,h,p=row;ds=p[0];inn,n=generate(row);oo=extH(e,t,M)
for li in range(6):
 for dc in itertools.product(ds,repeat=4):
  if dc[1]>dc[2]or dc[1]==7:continue
  rr=linked(row,inn,oo[li],(dc,(0,1,1,3)))
  assert not isinstance(rr,int);key=str(li)+'/'+''.join(map(str,dc));A,b,U,c=rr;check(key,A,b,U,c,365)
assert seen==set(CERTS)and len(seen)==53
print('PASS C mother 6: 5 exterior histograms and 48 remaining assignments with a low norm-one root all strictly impossible')
