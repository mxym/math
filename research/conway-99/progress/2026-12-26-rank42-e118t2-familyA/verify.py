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

EE=118;TT=2;SILENT=1;PP=0;NN=1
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
CERTS=json.loads(zlib.decompress(base64.b64decode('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')));seen=set()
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
live=[j for j,t in enumerate(Mix)if screen(t,SILENT)]
assert live==[6,17,18,89,131,132,140,147]
for j in [6,89,132,140,147]:
 D,n=generate(Mix[j]);aa,bb,ii,ib=D[:4];check(str(j),aa,bb,ii,ib,35)
IDS=[17,18,131]

from scipy.sparse import block_diag,hstack,vstack,coo_matrix


for j in IDS:
 if j%NN!=PP:continue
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
  D0=allstars(e,t,M,h0,OO0,False)
  assert len(D0)>1
  ey,by,uy,cy,(K,Ds,Q,k,nt)=D0
  tags1=[(Ds[i],tuple(int(x)for x in Q[:k,b]))if i<k else None for b,i in enumerate(K)];take=np.r_[[t is None or t in ix for t in tags1],[True]*nt].astype(bool)
  # compress zero impossible rows; complete inside cross and proper same-level links.
  tgood=[v for v in tags1 if v is None or v in ix];positions=[i for i,v in enumerate(tgood)if v is not None];L1=coo_matrix((-np.ones(len(positions)),([ix[tgood[i]]for i in positions],positions)),shape=(len(ts),sum(take))).tocsr()
  A=vstack([block_diag([csr_matrix(aa),csr_matrix(ey[:,take])]),hstack([L0,L1])],format='csr');b=np.r_[bb,by,np.zeros(len(ts))];U=block_diag([csr_matrix(ii),csr_matrix(-uy[:,take])],format='csr');c=np.r_[ib,-cy]
  check(str(j)+'/'+str(l),A,b,U,c,365)
assert seen==set(CERTS)and len(seen)==37
print('PASS entire physical A radial family at 118 edges two triangles; 1769 -> 8 -> 37 strict')
