from pathlib import Path
import sys
from scipy.sparse import csr_matrix,vstack
sdir=Path(sys.argv[4]);exec((sdir/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0])
def signednear(A,R,e,T,m,sz,y,qtype,who,sg,tau,keep=False):
 US=shore40(A,R,e,T,m,sz,sg,tau)
 if not US:return
 G=v3system(A,US,e,T,m,sz,y,True)
 if not G:return
 E,b,L,d,vmap,nv=G;bs=US[4][vmap];cs=np.asarray(US[5],np.int32)[vmap];raw=np.asarray(A[-1],np.int32)[bs]
 # qtype=1(q's mate lies in U) or 2(q's mate lies in C). who=(sign of mate), C always neutral.
 if qtype==2 and who:return
 ii=[];fac=[]
 for j,(srow,uc)in enumerate(zip(raw,cs)):
  r,F,s,k,h,_,dp,l,B,N,c,u,f=map(int,srow);st,az,nf,nc,F3,C3=map(int,uc);p=r==0;UU=r in(1,2);C=r==5;ad=UU or C;H=0<r<4;X=r<4
  if s==-1 and UU and r!=qtype:continue
  q=UU and s==-1;pu=UU and s==1;pr=H and not UU and s==1
  if m==2:
   if nv[j]!=nf+c-nc or st and(r!=3 or c!=2 or u)or UU and az:continue
   if F3 and c<1:continue
   if sz==0 and(F3 and(c!=nc or B!=2) or st and B!=2 or s==1 and az and nf!=1):continue
  for aq in ((1,)if p else(0,)if q or s==-1 and not p else(0,1)):
   if aq>N-f or aq>u or q and N!=1:continue
   if UU or C:
    if aq and((qtype==2)!=C or s!=who):continue
    if aq and C and sz==1 and st:continue
   for np0 in ((3,)if p else (who,)if q else range(min(B,u-aq,2)+1)):
    if np0>B or np0+aq>u or B-np0>k-u:continue
    if np0 and s==1 or ad and np0>1 or B-np0>3:continue
    if m==2 and sz==0 and F3 and np0!=u:continue
    # each q common path in N(p) is its single mate, selected among U or C; each negative F site sees none of those negative endpoints.
    ii.append(j);fac.append((np0,aq))
 if not ii:return
 ix=np.asarray(ii);bu,aq=np.asarray(fac,np.int32).T;r,F,s,k,h,_,dp,l,B,N,c,u,f=raw[ix].T;st,az,nf,nc,F3,C3=cs[ix].T
 p=(r==0).astype(np.int32);UU=((r==1)|(r==2)).astype(np.int32);H=((r>0)&(r<4)).astype(np.int32);X=H+p;C=(r==5).astype(np.int32);P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32);q=UU*Q;V3=(1-X)*(k==3);ad=UU+C
 RR=[];bb=[];star=[(X,h,36),(UU,u,10),(C,c,4),(F,f,4),(p,ad,1),(P,B,6),(Q,N,17),(st,az,1),(F3,nf,m),(C3,nc,m),(V3,nv[ix],y)]
 for x,cx,nx in [(q,aq,1),(UU*P,bu,3),(P*(1-UU),B-bu,3)]:
  RR.extend([x,cx]);bb.extend([nx,14*nx])
  for zz,dz,nz in star+[(x,cx,nx)]:
   RR.extend([x*dz-zz*cx,cx*dz+x*dz-12*x*zz]);bb.extend([0,2*nx*nz])
  star.append((x,cx,nx))
 K=vstack([E[:,ix],csr_matrix(np.asarray(RR,np.int32))],format='csr'),np.r_[b,bb],L[:,ix],d
 return (*K,bs[ix],cs[ix],np.asarray(fac,np.int32))if keep else K

if __name__=='__main__':
 prices=json.loads((Path(__file__).parent/'prices.json').read_text());seen=set();left=[];met=[]
 for e,T,m,sz in [(119,5,3,1),(120,6,2,0),(120,6,2,1),(120,6,3,1),(120,6,4,1)]:
  xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));src=uniqueM(A,3,m,sz)
  for tau in ([5,6]if m==2 else [5]if m==3 else[4]):
   for y in ([4]if m==2 else[4,5,6]):
    for qt,who in [(1,0),(1,1),(2,0)]:
     ky=','.join(map(str,[e,m,sz,tau,y,qt,who]));M=signednear(A,src,e,T,m,sz,y,qt,who,16-m,tau)
     if ky not in prices:left.append((e,m,sz,tau,y,qt,who));continue
     assert M is not None;E,b,L,d=M;pr=json.loads(zlib.decompress(base64.b64decode(prices[ky])))
     met.append(ck(vstack([E,-L],format='csr'),np.r_[b,-d.astype(np.int64)],len(b),pr));seen.add(ky)
 assert seen==set(prices) and len(seen)==26 and len(left)==13 and all(x[4]==4 for x in left)
 print('PASS 39 matching/sign windows, 26 strict, 13 residual, all V=4; exact columns and minimum margin:',sum(z[0]for z in met),min(z[1]for z in met));print('Residual',left)
