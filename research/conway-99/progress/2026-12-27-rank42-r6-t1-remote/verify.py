from pathlib import Path
import sys,json,zlib,base64
import numpy as np
from scipy.sparse import csr_matrix,vstack
from itertools import combinations,product
from collections import Counter
home=Path(sys.argv[4]);old=Path(sys.argv[3]);HERE=Path(__file__).resolve().parent
r6={'__name__':'up','__file__':str(old/'verify.py')}
exec((old/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],r6)
ss=(home/'charts.py').read_text();pos=ss.index(' return vstack([csr_matrix(M[:ne,ii])');txt=ss[pos:].split('\n')[0];ss=ss.replace(txt,txt+',(t(r),t(s),t(k),t(h),t(q),t(dp),t(l),t(B),t(N),t(c),t(u),t(y),t(da),pgrp,cgrp)');exec(ss)
def leafprice(W,pp,eqM=False):
 E,b,L,d,info=W;r,s,k,h,q,dp,l,B,N,c,u,y,da,ps,css=info;X=(r<4).astype(int);p=(r==0).astype(int);U=((r==1)|(r==2)).astype(int);C=(r==4).astype(int);O=1-X;W=O-C;R=(r==3).astype(int);Y=X+C;ad=U+C;sR=h-2+c
 F=np.array(pp,np.int32).T;mx,my,rx,ry,pc,mass=F
 MM=np.array([X*h*h,Y*y*y,X*(1-c)*(da==2),X*c*h]);FV=F[[0,1,4,5]];nb=len(r);ll=[];lb=[]
 def inp(row,bval):
  if eqM:
   ll.append(np.r_[row,-bval]);lb.append(0)
  else:
   for k2 in [(0,0,0,0),(-1,0,0,0),(1,0,0,0),(0,-1,0,0),(0,1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]:
    cf=np.array(k2);ll.append(row+cf@MM);lb.append(max(bval+cf@FV))
 if eqM:
  E=csr_matrix(np.c_[E.toarray(),np.zeros((len(b),len(pp)),np.int32)]);L=csr_matrix(np.c_[L.toarray(),np.zeros((len(d),len(pp)),np.int32)]);ee=np.c_[np.vstack([np.zeros(len(r),np.int32),MM]),np.vstack([np.ones(len(pp),np.int32),-FV])];E=vstack([E,csr_matrix(ee)],format='csr');b=np.r_[b,1,0,0,0,0]
 # Total Y open witnessed via p is exactly |W|. At c its physical-neighbor census da counts ALL common Y sites.
 # C endpoint with y remote is open iff y nonneighbor and da=1.
 cexact=R*(1-c)*(da==1)
 ax=X*(1-p)*sR;ay=Y*(1-p)*sR
 # D_Up types: 1 physical mate of c, other negatives in U, other neutrals in U
 xparts=[ax*di-zz*(h-1)*(h-2)for zz,di,sz in ps[1:]]
 yparts=[ay*di-zz*(y-1)*(y-2)for zz,di,sz in ps[1:]]
 for tag in range(8):
  bx=O*(u==2)+R*(u==1);by=W+cexact
  for j in range(3):
   if tag>>j&1:bx=bx+xparts[j];by=by+yparts[j]
  inp(bx,rx);inp(by,ry)
 L=vstack([L,csr_matrix(np.array(ll,np.int64))],format='csr');return E,b,L,np.r_[d,lb]
import base64,zlib,json,itertools
def ppack(v):return base64.b64encode(zlib.compress(json.dumps(v,separators=(',',':')).encode(),9)).decode()
def pcheck(V,sy):
 E,b,L,d=V[:4];nx,ny=V[-2:] if len(V)>4 else (0,0)
 E=vstack([csr_matrix(np.ones((1,E.shape[1]),np.int32)),E],format='csr');b=np.r_[100,b]
 A=vstack([E,-L],format='csr',dtype=np.int64);rhs=np.r_[b,-d].astype(np.int64);ne=len(b);m=len(rhs);y=np.zeros(m,np.int64)
 for k,z in sy:
  assert type(k)is int and type(z)is int and 0<=k<len(y) and z and not y[k];y[k]=z
 assert len(y)*max(1,max(abs(int(k))for k in y))*max(int(abs(A).max()),int(abs(rhs).max()))<2**63
 assert min(y[ne:],default=0)>=0 and max(y@A)<=0 and y@rhs>0
 return A.shape[1],int(y@rhs)
def loose(M,b,ne,cs):
 r,s,k,h,q,dp,l,B,N,c,u,y,da=cs.T;U=(r==1)|(r==2);zero=np.zeros(len(r),np.int32);sg=[(zero,zero,0),(U.astype(np.int32),u,13),(zero,zero,0),(zero,zero,0)];return csr_matrix(M[:ne]),b[:ne],csr_matrix(-M[ne:]),-b[ne:],(r,s,k,h,q,dp,l,B,N,c,u,y,da,sg,[])
def check(start=0,stop=47):
 pr0=r6['getpr']('joint37');cases=[(k,p)for k,p in r6['centered']()if ','.join(map(str,k))not in pr0];db=json.loads((home/'prices.json').read_text());assert len(cases)==47 and len(db)==118
 pr={k:v for i0 in range(4) for k,v in json.loads((HERE/f'prices-{i0}.json').read_text()).items()};assert len(pr)==81;met=[];seen=set();count=nparent=0
 def test(w,K):
  assert K in pr and K not in seen;seen.add(K)
  sy=json.loads(zlib.decompress(base64.b64decode(pr[K])));met.append(pcheck(w,sy))
 for i in range(start,stop):
  key,pp=cases[i];e,T,ey,ty,hc=key;chs=list(charts6(hc,ty-T));left=[j for j in range(len(chs))if f'{i}/{j}'not in db]
  if not left:continue
  count+=len(left);nparent+=1
  M,b,ne=r6['projtest'](key,pp);F=np.array(pp,np.int32).T;cs=r6['f1'](e,T,1,ey,ty,hc,(min(F[0]),max(F[0])),(min(F[1]),max(F[1])))[-1]
  if f'{i}/-1' in pr:test(leafprice(loose(M,b,ne,cs),pp,True),f'{i}/-1');continue
  for j in left:
   mode,sgu,pa,ca=chs[j];test(leafprice(pair6(M,b,ne,cs,hc,mode,sgu,pa,ca),pp,True),f'{i}/{j}')
 assert {k for k in pr if start<=int(k.split('/')[0])<stop}==seen
 if start==0 and stop==47:assert(nparent,count)==(39,92)
 print('PASS',start,stop,'parents',nparent,'charts',count,'exact prices',len(met),'columns',sum(x for x,y in met),'min strict RHS',min((y for x,y in met),default=0))
if __name__=='__main__':check(*(map(int,sys.argv[5:])))
