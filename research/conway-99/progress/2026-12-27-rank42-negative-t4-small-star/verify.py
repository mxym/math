from pathlib import Path
import sys
root={'__name__':'prev'}
exec((Path(sys.argv[3])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],root);globals().update({k:v for k,v in root.items()if not k.startswith('__')})
@cache
def moments(e,T):
 ru=D['ref'];ru['offset']=1;ru['J']=0;ru['erange']=[e]
 ms=[m for _,m,c,w in ru['both'](40,7,T,32)if ru['walkcut'](40,7,e,T,m,c)]
 return (min(ms),max(ms))if ms else None
def shore40(A,U,e,T,m,sz,sg,tau):
 E,b,L,d,ids,zc=U;r,F,s,k,h,q,dp,l,B,N,c,u,f=np.asarray(A[-1],np.int32)[ids].T
 st,az,nf,nc,F3,C3=np.array(zc,np.int32).T;X=(r<4).astype(np.int32);C=(r==5).astype(np.int32);p=(r==0).astype(np.int32);uu=((r==1)|(r==2)).astype(np.int32);ad=uu+C;H=X-p;Y=X+C;v=h+c;M=Y*v*v;Y2=X+C+F;v2=h+c+f;M2=Y2*v2*v2;g=C*f;P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32)
 rows=[M-(X+F)*(h+f)**2,C*h];rhs=[0,sg]
 br=moments(e+sg,T+tau)
 if not br:return 
 lo,hi=br;bul=Y*(1-p)*np.maximum(0,v-ad-7);b2=Y2*(1-p)*np.maximum(0,v2-ad-7)
 ls=[M,-M,bul,b2-3*g,b2*P-g,b2*Q-g,g];ds=[hi,-lo,3*(T+tau-7),3*(T+2*tau-7),T+2*tau-7,T+2*tau-6,155-e-2*sg]
 return vstack([E,csr_matrix(np.array(rows,np.int32))],format='csr'),np.r_[b,rhs],vstack([L,csr_matrix(np.array(ls,np.int32))],format='csr'),np.r_[d,ds],ids,zc


def v3system(A,U,e,T,m,sz,y,mins=False):
 E,b,L,d,ui,up=U;cols=[];idx=[];root=np.array(A[-1],np.int32)[ui]
 for jj,(raw,ux)in enumerate(zip(root,up)):
  r,F,s,k,h,q,dp,l,B,N,c,u,f=raw;star,az,nf,nc,F3,C3=ux;H=0<r<4;X=r<4;C=r in(4,5);OO=not X;p=r==0
  if OO and(k==1 or (k==2 and az) or (k==3 and not az)):continue
  if mins and (C or F)and h>4:continue
  V3=OO and k==3;V2=OO and k==2
  for nv in ((y,)if star else (4-m,)if p and mins else range(0, min(2-az,y,14-h)+1)):
   if p and (nv>4-m or nv<0):continue
   if nv>14-h or nv<nf or (mins and nv<nf+c-nc):continue
   if star and nv!=y:continue


   if mins and nv-nf-(c-nc)<0:continue

   if nf>nv or nv-nf>14-h-f:continue
   if star and H and h>14-y:continue
   cols.append(nv);idx.append(jj)
 if not idx:return
 idx=np.array(idx);nv=np.array(cols,np.int32);r,F,s,k,h,q,dp,l,B,N,c,u,f=root[idx].T;star,az,nf,nc,F3,C3=np.array(up,np.int32)[idx].T
 X=(r<4).astype(np.int32);H=((r>0)&(r<4)).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);p=(r==0).astype(np.int32);UU=((r==1)|(r==2)).astype(np.int32);ad=UU+C;P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32);V3=(1-X)*(k==3);V2=(1-X)*(k==2)
 rows=[V3,nv];rhs=[y,14*y];Lx=[];dd=[]
 for v,dc,nn in [(X,h,36),(P,B,6),(Q,N,17),(C,c,4),(p,ad,1),(UU,u,10),(F,f,4),(C3,nc,m),(F3,nf,m),(star,az,1),(V3,nv,y)]:
  rows.extend([V3*dc-v*nv,nv*dc+V3*dc-12*V3*v]);rhs.extend([0,2*y*nn])

 Lx.append(H*(star==0)*(nv>0)*nc);dd.append(m)
 if mins:
  rows.append(C*h);rhs.append(16-m)
  alt=nv-nf-(c-nc)
  sr={}
  for i in np.flatnonzero(1-X):
   v=(C[i],F[i],c[i],f[i],nc[i],nf[i]);sw=(F[i],C[i],f[i],c[i],nf[i],nc[i])
   if v==sw:continue
   key=(h[i],alt[i],min(v,sw));z=sr.setdefault(key,np.zeros(len(idx),np.int32));z[i]=1 if v<sw else -1
  rows.extend(sr.values());rhs.extend([0]*len(sr))
 return vstack([E[:,idx],csr_matrix(np.array(rows,np.int32))],format='csr'),np.r_[b,rhs],vstack([L[:,idx],csr_matrix(np.array(Lx,np.int32))],format='csr'),np.r_[d,dd],idx,nv

def readpack(key):
 import base64,zlib,json
 return json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/(key+'.b64')).read_text())))
if __name__=='__main__':
 sr,vr=readpack('shores'),readpack('words');seen0=set();seen1=set();met=[];st=Counter()
 def test(pack,seen,key,R):
  e,b,l,d,*_=R
  if key not in pack:return False
  seen.add(key);met.append(ck(vstack([e,-l],format='csr'),np.r_[b,-d.astype(np.int64)],len(b),pack[key]));return True
 assert D['edgeCap'](44,-1)==155
 for e,T,m,sz in [(119,5,3,1),(120,6,2,0),(120,6,2,1),(120,6,3,1),(120,6,4,1)]:
  xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));U=uniqueM(A,3,m,sz);ash=[];aw=[]
  for sg in range(16-m,13 if m==4 else (155-e)//2+1):
   for tau in range(4,(sg-3*m)//2+m+1):
    st['shore']+=1;R=shore40(A,U,e,T,m,sz,sg,tau)
    if R is None:st['no40']+=1;continue
    key=','.join(map(str,(e,T,m,sz,sg,tau)))
    if not test(sr,seen0,key,R):ash.append((sg,tau))
  for y in range(m,15):
   st['word']+=1;R=v3system(A,U,e,T,m,sz,y,False)
   if R is None:st['emptyword']+=1;continue
   key=','.join(map(str,(e,T,m,sz,y)))
   if not test(vr,seen1,key,R):aw.append(y)
  assert ash==([(14,5),(14,6)]if m==2 else [(13,5)]if m==3 else [(12,4)])
  assert aw==([4]if m==2 else [4,5,6])
  print('PASS',e,T,m,sz,'exact shore size/triangles',ash,'all H-three-neighbor sites',aw)
 assert seen0==set(sr)and seen1==set(vr)
 print('Coverage:',st,'strict prices:',len(sr),len(vr),'columns',sum(q[0]for q in met),'minimum RHS',min(q[1]for q in met))
