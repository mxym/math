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
for z64 in ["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"]:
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
live=[j for j,t in enumerate(Mix)if screen(t,SILENT)]
assert live==[5,6,16,17,18,82,89,95,131,132,140,147,549,1083]
for j in [82,89,95,132,140,147,549,1083]:
 D,n=generate(Mix[j]);aa,bb,ii,ib=D[:4];check(str(j),aa,bb,ii,ib,35)
IDS=[17,18,131]

from scipy.sparse import block_diag,hstack,vstack,coo_matrix


for j in IDS:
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

assert seen==set(CERTS)and len(seen)==40
print('PASS <=2 silent: 1769 -> 14 -> 8 single strict + 3 complete compound (11+11+10) strict -> ids 5,6,16')
