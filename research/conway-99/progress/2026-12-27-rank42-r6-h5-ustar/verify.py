from pathlib import Path
from itertools import combinations,product
from scipy.sparse import vstack,coo_matrix,csr_matrix
from collections import Counter
import itertools,sys,json,base64,zlib,numpy as np
here=Path(sys.argv[4]);old=Path(sys.argv[3])
r6={'__name__':'up','__file__':str(old/'verify.py')}
exec((old/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],r6)
ch=(here/'charts.py').read_text();tail='return vstack([csr_matrix(M[:ne,ii]),*rows],format=\'csr\'),np.r_[bc[:ne],rhs],csr_matrix(-M[ne:,ii]),-np.array(bc[ne:])';assert tail in ch
exec(ch.replace(tail,'return ('+tail[7:]+'),(cs[ii],ip,ic,ky,lz,pgrp,cgrp,base)'))
prior6=r6['getpr']('joint37');cells6=[(k,p)for k,p in r6['centered']()if ','.join(map(str,k))not in prior6];db=json.loads((here/'prices.json').read_text())
def third(W,mode,sgu,T,bp,eu):
 (E,b,L,d),(cs,ip,ic,ky,lz,pg,cg,prior)=W
 r,s,k,h,q,dp,l,B,N,c,u,y,da=cs.T;p=r==0;C=r==4;U=r==2;X=r<4
 npos=bp-1;nneg=bp+4*sgu+1;j0=eu-1-npos-nneg
 if (sgu==-1 and bp!=3)or(sgu==0 and bp not in(1,2))or min(npos,nneg,j0,12-npos-nneg-j0)<0:return
 sz=np.array([1,1,npos,nneg,j0,12-npos-nneg-j0],np.int32);base=(~U)|((h==eu)&(B==bp))
 if not (base&U).any():return
 c0,a0,qn,nn=[v[1]for v in pg];pp,u0,apos,qu,nu,ou=[v[1]for v in cg]
 QX=qn+qu+(a0 if sgu==-1 else 0);NX=nn+nu+(a0 if sgu==0 else 0);PX=pp+apos
 types=np.select([p,C,X&(s==1),X&(s==-1),X&(s==0),~X&(s==0)],range(6),default=-2)
 desc=[];ix=[];kt=[]
 def ins(st,i,ff):
  a,c,ap,an,n0,oo=ff;g=base&(np.where(U,2,np.where(a0>0,1,0))==st)&((types==i)if st==1 else True)
  g&=(pp==a)&(c0==c)&(QX+c0+an<=N)&(PX+ap<=B)&(N-c0+B+NX+n0<=h)&(c0+ou+oo<=14-h)
  ii=np.flatnonzero(g);ix.extend(ii);kt.extend([len(desc)]*len(ii));desc.append((st,i,ff))
 ins(2,-1,tuple(sz))
 for i in range(6):
  for j in range(6):
   if not sz[i]or not sz[j]or(i==j and sz[i]<2):continue
   if (i<2 or j<2)and {i,j}!={0,1}:continue
   if i==j==2 or(i==j==3 and mode!='rr'):continue
   ins(1,i,tuple(int(k==j)for k in range(6)))
 for i,j in itertools.combinations_with_replacement(range(6),2):
  if sz[i]and sz[j]and(i!=j or sz[i]>=2)and(i,j)!=(0,1):ins(0,-1,tuple(int(k==j)+int(k==i)for k in range(6)))
 if not ix:return
 ix=np.asarray(ix,np.int32);kt=np.asarray(kt,np.int32);G=np.array([x[2]for x in desc],np.int32)[kt].T;ty=np.array([x[0]for x in desc],np.int32)[kt];ow=np.array([x[1]for x in desc],np.int32)[kt]
 rows=[];rb=[];ls=[];dd=[]
 def eq(z,v):rows.append(csr_matrix(np.asarray(z,np.int32)[None,:]));rb.append(v)
 for i in range(6):
  n=sz[i];v=(ow==i).astype(np.int32);dv=G[i];eq(v,n);eq(dv,14*n)
  for w,dw,nw in prior:
   w,dw=w[ix],dw[ix];eq(v*dw-w*dv,0);eq(dv*dw+v*dw-12*v*w,2*n*nw)
  for j in range(i+1):
   w=(ow==j).astype(np.int32);dw=G[j];eq(v*dw-w*dv,0);eq(dv*dw+v*dw-12*v*w,2*n*sz[j])
   if i==j:eq(2*((ty==0)&(dv==2)).astype(np.int32)+v*dv,n*(n-1))
   else:eq(((ty==0)&(dv==1)&(dw==1)).astype(np.int32)+v*dw,n*sz[j])
 ls.append(csr_matrix((((ow>=2)&(ow<=4)).astype(np.int32)*(G[2]+G[3]+G[4]))[None,:]));dd.append(2*(T-6))
 return vstack([E[:,ix],*rows],format='csr'),np.r_[b,rb],vstack([L[:,ix],*ls],format='csr'),np.r_[d,dd]
def strict(Z,encoded):
 E,b,L,d=Z;V=vstack([E,-L],format='csr',dtype=np.int64);rhs=np.r_[b,-np.asarray(d,np.int64)];ne=len(b)
 u=np.zeros(len(rhs),np.int64)
 for z,a in json.loads(zlib.decompress(base64.b64decode(encoded))):
  assert type(z)is int and 0<=z<len(rhs)and type(a)is int and a and not u[z];u[z]=a
 assert len(u)*max(map(abs,map(int,u)))*max(int(abs(V).max()),int(abs(rhs).max()))<2**62
 assert min(u[ne:],default=0)>=0 and int(max(u@V))<=0 and int(u@rhs)>0
 return V.shape[1],int(u@rhs)
def run(cert):
 seen=set();metrics=[];parents=set();sh=set();left=[]
 for i,(key,pp)in enumerate(cells6):
  e,T,ey,ty,hc=key
  if hc!=5:continue
  M,b,ne=r6['projtest'](key,pp);F=np.array(pp,np.int32).T;cs=r6['f1'](e,T,1,ey,ty,hc,(min(F[0]),max(F[0])),(min(F[1]),max(F[1])))[-1]
  for j,(mode,sgu,pa,ca)in enumerate(charts6(hc,ty-T)):
   if f'{i}/{j}'in db:continue
   parents.add(i);sh.add((i,j));W=pair6(M,b,ne,cs,hc,mode,sgu,pa,ca)
   for bp in ([3]if sgu<0 else[1,2]):
    for eu in range(4 if mode=='cu'else 7,15):
     Z=third(W,mode,sgu,T,bp,eu)
     if Z is None:continue
     tag=f'{i}/{j}/{bp}/{eu}'
     if tag not in cert:
      left.append((tag,key,mode));continue
     seen.add(tag);metrics.append(strict(Z,cert[tag]))
 assert len(parents)==12 and set(cert)==seen and len(metrics)==233 and [k for k,_,_ in left]==['32/3/2/7']
 print('PASS parent h=5 spectra / signed charts / strict high-degree cells / columns / minimum margin:',len(parents),len(sh),len(metrics),sum(z[0]for z in metrics),min(z[1]for z in metrics));print('Single high-degree exception:',left)
if __name__=='__main__':
 cert={}
 for fp in sorted(Path(__file__).parent.glob('prices-*.json')):
  d=json.loads(fp.read_text());assert not set(cert)&set(d);cert.update(d)
 run(cert)
