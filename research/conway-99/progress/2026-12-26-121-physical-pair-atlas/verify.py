# Exact integer certificate: same-role square 121 pair-template pruning on the +230 face. No numerical solver; not a full branch exclusion.
# Author: Zhang, Yongxian.
from itertools import combinations as C,product,permutations
from collections import Counter
import numpy as np
V=list(range(14));lead=98
tip=range(14);pairs=list(C(V,2));PF=[p for p in pairs if p[0]^1!=p[1]]
far={v:14+i for i,v in enumerate(PF)};vd={x:y for y,x in far.items()}
def F(i,j):return far[tuple(sorted((i,j)))]
X=F(0,2)
def mat(S):
 if not S:yield ();return
 a=S[0]
 for j in range(1,len(S)):
  for w in mat(S[1:j]+S[j+1:]):yield ((a,S[j]),)+w
D=np.zeros((15,99),int);D[14,:14]=-1;D[14,lead]=3
for i in V:
 D[i,i]=3;D[i,lead]=-1;D[i,i^1]=-1
 for w,n in far.items():
  if i in w:D[i,n]=-1
def gen():
 cs=[]
 for P in range(4,14):
  rem=[j for j in range(2,7)if j!=P//2]
  for sigs in product((0,1),repeat=4):
   tips=(0,2)+tuple(2*j+s for j,s in zip(rem,sigs));mt=tuple(i^1 for i in tips)
   for yp in mat(tips[2:]):
    ps=[lead,P,X]+[F(i,j)for i,j in yp]
    for wm in mat(mt):
     ns=[P^1,*tips,*[F(P,i)for i in mt],*[F(i,j)for i,j in wm]]
     v=np.zeros(99,dtype=np.int8);v[ps]=1;v[ns]=-1
     assert v.sum()==-11 and sum(abs(v))==21
     cs.append((P,tips,(tuple((0,2)),)+tuple(yp),wm,v))
 return cs
def anchor(cs):
 stages=[]
 for i,(p,t,yp,wm,v)in enumerate(cs[:720]):
  if p==4 and t==(0,2,6,8,10,12) and yp[1:]==((6,8),(10,12)):stages.append(i)
 # complete stabilizer of anchor positives and root flags:
 g=[]
 for sw in (0,1):
  for z in permutations((3,4,5,6)):
   if {tuple(sorted(w))for w in (z[:2],z[2:])}!={(3,4),(5,6)}:continue
   ga=(int(sw),int(not sw),2,*z);g.append([2*ga[i//2]+(i%2)for i in V])
 return [i for i in stages if tuple(sorted(tuple(sorted(w))for w in cs[i][3]))==min(tuple(sorted(tuple(sorted(ga[u] for u in w))for w in cs[i][3]))for ga in g)]
def high(s,v,norm):
 # U array; q=0..4
 ab=np.max(abs(v),axis=1);p=(v>0).sum(1);n=(v<0).sum(1)
 if s==0:
  ok=(norm==0)|(norm>=14);ok&=~((norm<=24)&(ab>1))
  ok&=~(np.isin(norm,(18,26))&(ab<=1));return ok
 if s==1:return (norm>=21)&~((norm==25)&(ab==1))&~((norm==21)&(ab!=1))
 if s==2:return (norm>=22)&(norm!=24)&(norm!=28)
 return norm>=11*s
def pairs0(a,cs,allv,allr):
 f,g=a[4],D[14]+D[a[0]]-a[4]
 cand=np.array([i for i,c in enumerate(cs)if c[0]!=a[0]]);has=int
 for b in [f,g]:
  for T in (allv,allr):
   u0=b.astype(np.int16)+T[cand];u1=b.astype(np.int16)-T[cand];d=(u1*u1).sum(1);s=(u0*u0).sum(1)
   ok=high(0,u1,d)&~np.isin(d,(0,14,16))&high(2,u0,s)
   # verify all +/- one tip shifts and rank-length clipping, when immediately available.
   for i,dt in enumerate(D):
    for sg,base,ms in ((1,u1,1),(-1,u1,1),(-1,u0,1),(1,u0,3)):
     w=base+sg*dt;ns=(w*w).sum(1)
     ok&=high(ms,w,ns)
   cand=cand[ok]
 return cand
def genperms(cs):
 lookup={c[-1].tobytes():j for j,c in enumerate(cs)}
 sw=[[2,3,0,1]+list(range(4,14))]
 for i in range(4,14,2):
  g=V.copy();g[i],g[i^1]=g[i^1],g[i];sw.append(g)
 for i in range(4,12,2):
  g=V.copy();g[i:i+4]=[i+2,i+3,i,i+1];sw.append(g)
 v=np.array([c[-1]for c in cs]);out=[]
 for s in sw:
  roots=s+[F(s[i],s[j])for i,j in PF]+[lead]
  ix=[lookup[z.tobytes()]for z in v[:,roots]]
  out.append(np.array(ix,dtype=np.int16))
 return out
from scipy.sparse import coo_matrix,csr_matrix

class Rows1:
 def __init__(self):self.a=[];self.b=[];self.v=[];self.r=[]
 def add(self,ix,vl,r):
  j=len(self.r)
  for i,k in zip(ix,vl):
   if k:self.a.append(j);self.b.append(i);self.v.append(k)
  self.r.append(r)
 def mat(self,n):return coo_matrix((self.v,(self.a,self.b)),shape=(len(self.r),n)).tocsr()
def pstar(cfields,H=None,J=None,build=True):
 K=len(cfields); fs=[u for c in cfields for u in (c[-1],D[14]+D[c[0]]-c[-1])]; ts=np.array([c[0] for c in cfields for u in range(2)])
 FF=np.array(fs,dtype=np.int8); ixx=np.array(list(C(range(14,98),2)),int);a,b=ixx.T
 tips=np.array([tuple(int(z in q) for z in range(14))for q in PF],np.int8)
 alltr=np.ones((84,84),bool);np.fill_diagonal(alltr,False)
 neutral=[]
 for i,j in C(range(len(fs)),2):
  v=fs[i]-fs[j];n=int(v.astype(int)@v)
  if n in (14,16,20,22,24) and max(abs(v))==1:neutral.append((v,n))
 for v,k in neutral:
  if k not in (14,16,20):continue
  ids=np.array([y for y in range(14,98)if v[y]!=0])
  for y in ids:alltr[y-14]&=(v[14:98]!=v[y])
 for f,P in zip(fs,ts):
  ys=(f[:14]>=0); farf=f[14:98]
  for k,z in enumerate(farf):
   if z:alltr[k]&=(farf!=z)
   else:
    if tips[k,P]:alltr[k]&=(farf!=1)
 # fixed x-wing true board if provided
 if H is not None:
  hs=set(H)
  for i in range(14,98):
   if i!=X and i not in hs:alltr[X-14,i-14]=alltr[i-14,X-14]=False
  for i,j in C(H,2):
   if J is not None and (i,j)not in J and (j,i)not in J:alltr[i-14,j-14]=alltr[j-14,i-14]=False
 keep=alltr[a-14,b-14]&alltr[b-14,a-14];a=a[keep];b=b[keep];L=len(a)
 edge={(int(i),int(j)):h for h,(i,j)in enumerate(zip(a,b))};nb=[]
 for z in range(14,98):
  v0=np.flatnonzero(a==z);v1=np.flatnonzero(b==z);nb.append((np.r_[v0,v1],np.r_[b[v0],a[v1]]))
 R=Rows1();B=Rows1()
 if H is not None:
  for i,j in [(X,v)for v in H]+(list(J) if J else []):
   k=edge.get(tuple(sorted([i,j])),-1)
   if k<0:return 2,None
   R.add([k],[1],1)
 for v,(ei,w) in enumerate(nb):
  tb=tips[v]
  for u in range(14):R.add(ei,tips[w-14,u],2-tb[u]-tb[u^1])
 for fp,(f,P) in enumerate(zip(fs,ts)):
  pp=(f>0).astype(np.int8);sg=f[:14];neg=(sg<0).astype(np.int8);epos=np.flatnonzero(pp[14:98])+14;assert len(epos)==3
  nn=np.flatnonzero((f[14:98]<0)&(tips[:,P]==0))+14;assert len(nn)==3
  SZ2=[]
  for v,(ei,w) in enumerate(nb):
   y=v+14;tb=tips[v];a0=int(tb@pp[:14]);z=f[y]
   R.add(ei,f[w],-4*z-2-int(tb@sg))
   if z:
    R.add(ei,pp[w],(2 if z<0 else 0)-a0)
   elif a0==1:R.add(ei,pp[w],0)
   elif int(tb@neg)!=2:B.add(ei,pp[w],1-a0)
   else:B.add(ei,pp[w],2-a0);SZ2.append(y)
   if y in epos:R.add(ei,np.isin(w,nn),2)
   if y in nn:R.add(ei,np.isin(w,epos),2)
  # zero-height-2 witness for each pair of far positive isolates. Neither root p nor any tip in N(p) can be it.
  for x,y in C(epos,2):
   aux=[]
   for z in SZ2:
    e1=edge.get(tuple(sorted((int(x),z))));e2=edge.get(tuple(sorted((int(y),z))))
    if e1 is None or e2 is None:continue
    v=L;L+=1;aux.append(v)
    B.add([v,e1],[1,-1],0);B.add([v,e2],[1,-1],0);B.add([e1,e2,v],[1,1,-1],1)
   R.add(aux,[1]*len(aux),1)
 for f,k in neutral:
  for sg in [-1,1]:
   p=f==sg;idx=np.flatnonzero(p[a]&p[b]);known=sum(p[i]and p[i^1]for i in range(0,14,2))+int(p[98])*sum(p[:14])+sum((tips@p[:14].astype(np.int8))*p[14:98]);B.add(idx,[1]*len(idx),(0 if k in (14,16,20)else 2 if k==22 else 3)-known)
   if k==24:
    for vi,(ei,w)in enumerate(nb):
     if p[14+vi]:B.add(ei,p[w],1-int(tips[vi]@p[:14].astype(np.int8)))
 M=R.mat(L);N=B.mat(L)

 return M,np.array(R.r,dtype=np.int64),N,np.array(B.r,dtype=np.int64),L,edge
def pruneP(B,detail=False):
 from scipy.sparse import vstack
 M,b,N,d,L,e=B;F1=len(e);Cb=vstack((M,N),format='coo');Cr=Cb.tocsr();lr=np.r_[b,np.full(len(d),-20000)];ur=np.r_[b,d]
 oo=Cb.row;cc=Cb.col;vv=Cb.data.astype(np.int64)
 zb=np.full(L,-1,np.int8)
 pe=np.array(list(e.keys()));e1,e2=pe.T
 W=np.zeros((99,99),np.int8);W[98,:14]=W[:14,98]=1
 for i in range(14):W[i,i^1]=1
 for (i,j),t in far.items():W[t,i]=W[t,j]=W[i,t]=W[j,t]=1
 W[e1,e2]=W[e2,e1]=-1
 mask=~np.eye(99,dtype=bool)
 for it in range(50):
  z0=(zb>0).astype(int);zv=(zb<0).astype(int);const=Cr@z0
  bl=const.astype(np.int64,copy=True); np.add.at(bl,oo,np.minimum(vv,0)*zv[cc])
  bu=const.astype(np.int64,copy=True); np.add.at(bu,oo,np.maximum(vv,0)*zv[cc])
  if (bl>ur).any() or (bu<lr).any():return 'row',it,(zb>=0).sum()
  fx=np.zeros(L,bool);fy=np.zeros(L,bool)
  # when value1 contradicts lower due negative coeff or upper due positive; analogous value0
  used=(zv[cc]>0); uns=(vv<0)&(bu[oo]+vv<lr[oo])|(vv>0)&(bl[oo]+vv>ur[oo])
  fx[cc[used&uns]]=1
  uns=(vv>0)&(bu[oo]-vv<lr[oo])|(vv<0)&(bl[oo]-vv>ur[oo]);fy[cc[used&uns]]=1
  if np.any(fx&fy):return 'edge',it,(zb>=0).sum()
  old=(zb>=0).sum()
  zb[fx]=0;zb[fy]=1;W[e1,e2]=W[e2,e1]=zb[:F1]
  pos=(W==1).astype(np.int16);pot=(W!=0).astype(np.int16);co=pos@pos;pu=pot@pot;mx=2-pos;mn=2-pot
  if np.any(mask&((co>mx)|(pu<mn))) or (np.diag(co)>14).any() or (np.diag(pu)<14).any():return 'codegree',it,(zb>=0).sum()
  zf=(co>=2)&mask&(W<0);yf=(pu<=1)&mask&(W<0)
  if (zf&yf).any():return 'adj',it,(zb>=0).sum()
  # sufficient to consider all saturation cases including only-possible target. Diags encode true degree budget.
  sat=(co==mx)&mask;sat[np.diag_indices(99)]=np.diag(co)==14
  need=(pu==mn)&mask;need[np.diag_indices(99)]=np.diag(pu)==14
  prohibit=(sat.astype(np.int16)@pos)>0;force=(need.astype(np.int16)@pot)>0
  zf|=(W<0)&(prohibit|prohibit.T);yf|=(W<0)&(force|force.T)
  if (zf&yf).any():return 'common',it,(zb>=0).sum()
  zb[:F1][zf[e1,e2]]=0;zb[:F1][yf[e1,e2]]=1
  if (zb>=0).sum()==old:return 'open',it,old
 return 'open',50,(zb>=0).sum()
def stabilizer(cs,i):
 c=cs[i];p,y,ym,mm,_=c; vv=np.array([e[-1]for e in cs],np.int8);ids={e.tobytes():k for k,e in enumerate(vv)}
 out=[]
 for sw in (0,1):
  for z in permutations((3,4,5,6)):
   if {tuple(sorted(w))for w in (z[:2],z[2:])}!={(3,4),(5,6)}:continue
   ga=(int(sw),int(not sw),2,*z);s=[2*ga[k//2]+k%2 for k in V];rr=s+[F(s[a],s[b])for a,b in PF]+[lead]
   if np.array_equal(vv[i],vv[i,rr]):out.append(np.array([ids[u.tobytes()]for u in vv[:,rr]],int))
 return out
def prep(cs,i,arr,refs):
 cand=pairs0(cs[i],cs,arr,refs);ss=stabilizer(cs,i)
 orbits=sorted(set(min(g[j]for g in ss)for j in cand))
 assert set(j for j in cand)==set(g[a]for a in orbits for g in ss)
 return ss,cand,orbits
def allprop(cs=None):
 import time,base64,zlib
 cs=cs or gen();v=np.array([u[-1]for u in cs]);r=np.array([D[14]+D[u[0]]-u[-1]for u in cs])
 zz={};total=0;cc=Counter()
 for i in anchor(cs):
  ss,cd,reps=prep(cs,i,v,r);result=np.zeros(len(cs),np.int8)
  print('START',i,len(cd),len(ss),len(reps),flush=True)
  z=Counter()
  for k,j in enumerate(reps):
   res=pruneP(pstar([cs[i],cs[j]],build=True));cid={'open':1,'row':2,'edge':3,'codegree':4,'adj':5,'common':6}[res[0]]
   orb={g[j]for g in ss};result[list(orb)]=cid;z[(res[0])]+=len(orb)
   if k%250==249:print('STEP',i,k+1,z,flush=True)
  zz[i]=result;total+=len(cd);cc.update(z)
  print('DONE',i,z,'ATLAS',base64.b64encode(zlib.compress(bytes(result))).decode(),flush=True)
 print('SUMMARY',total,cc,flush=True);return zz
def check_lifts(cs,ans):
 from collections import deque
 perm=genperms(cs);N=len(cs);tab=np.zeros((N,N),np.uint8);orbit=np.full(N,-1,dtype=np.int16);first=sorted(ans)
 assert N==7200 and first==[0,1,3,4]
 queue=deque(first)
 for a,raw in ans.items():orbit[a]=a;tab[a]=raw
 while queue:
  a=queue.popleft()
  for g in perm:
   j=int(g[a])
   if orbit[j]>=0:
    assert orbit[j]==orbit[a]
    continue
   orbit[j]=orbit[a];queue.append(j);tab[j]=tab[a][g]
 assert (orbit>=0).all()
 os=[int(np.sum(orbit==a))for a in first]
 assert os==[480,960,1920,3840]
 orig=tab>0;keep=tab==1
 assert not np.any(orig!=orig.T) and not np.any(keep!=keep.T)
 assert not np.any(np.diagonal(orig))
 n0,n1=int(orig.sum()),int(keep.sum())
 assert (n0,n1)==(34045920,19319040)
 assert (n0-n1)//2==7363440 and n1//2==9659520
 print('Full symmetric 7200-by-7200 table; orbits',os,'; ordered before/after',n0,n1)
if __name__=='__main__':
 import base64,zlib
 CS=gen(); refs={"0":"eJztV9uSLCEIQ4r//+ZVwEaia69Tuw/nlJRzyWirhBhriG7c+L+ilNr0rX1vb/praxkq8meoDy/9WYQngxmipABYYlc+e0/BuxL8uxARZulbFuicx/9rez4risSstb2wcTL4aBvn2k/Pwrof91bI2jxqvi1Rpb8IWRFKazUG9ddp9TAMeQGEHAXJK5DdBsKzXoxnL3X/w7oAl1TS2DvrOX6SDMsCPp4EUBIEaYjRXveu7APkED+1ZkkpE7UBrEXynYq+iHdQqOdlNd5BsmbL6PY6sW0AwE94/i4ExQDdm16OA+vakOGcIjTxPDILYlcwz0yU7oK8KsNg6IVniXnMSLzq8ewIFzzvAs7+CvYqEmdZO/Qx2OviExeHCivKDVATnu5OhnPMbj3lIaW+XqDp0BiiF4iLRwpqdBke8nz9OWV0/fn687L3+nOO688BcfHf82fdiXPb6JxgW65o0womxW79+cg291PRdFiS6rYLNUpM1ZV/9YZ0TejiFB88pg9wPBDibPjGKP//o8m9/USq5HiCeubEql2/ggM/aS0h2V9AETM/hJLgSFITe4bQy9mfGe06QepXgakV4ByNUd0Su5ACupB1is7ez3mWsaAAeXBNnkQlk0RBVJMDDCDb5ttFkAKmgoUm9+ankOISDQh3SPdgfXAB6eOI6dEFnxRioSN/lrjd9Dhs4VBEs6tsUMD8iT+P9wCpJifV9ftDTGNuvzOEkhzyfP35+nO5/lyuP59ETH/9+dCfvwC1kR6L","1":"eJztmNF62zAIhRHm/Z95AmEJjhIctd0u9pW5zo5RZMD4t2KiX/u1/8oatdbIdrr1fyqGA6R9kh3SnR1pYz/GBjmO3aNp+u9BSTIR931zE/v/O3kWBrVowsJqMnbgPTIMspvPa3PvMX9cjTPbE5SZISZ4FDPT/LIeljXNB1LWrH37zmBeUZkEy97j5o+FzNLmzt7UsTzPunsptx71BC+d7+of7aJR9a567lfsx5nT2zCaN/+yXIwG2RWyl72f/Lo0KN3yPegXY06dvS8qGdOnV/28KsJZZq9MbbtSSo/KKmAfVEtebUaaz+oW0U0nW1JIPBixP23SYMTJKzN0sZuqkhqGl0CP2KnkDoK04u69+vaVOr8xhmaQRlYAr4IWyUtjvSjRy7nNkBvCWUocXEcFNx18t/bug8FLMx2/5LH5OXnPDMjwSk4q3eHMXSG1wfunXQ29ILUM8dDo6Hi5oXRNokyd3v+y187jNbN5Ksk+jXcyg2XvYZ0XI3wNEiRrPTj2dkp/p3eUO5974FdTIPbKaRYK545og+O6VLK19N7huc0SY8FbS8r9jHwucX1USafqOlbL8D3aJCf5LT7LrIahkZNEPtcSgMzA5wR34LM9qQOQM65P6xxwq/lG6ZW484emQnqDF9DHwGeUcXAr7ZGx4E0t8kTvSOAec4HrI5szcjzhG0mcY3bpDEfvX+Nz77WZtpKtlJJpDTLdNdrsmc8lrk/rnDLaJBCpGLx3DrRoPC/IEUdamka2ZwnflYF6HpC+Ni+ZQx8N/RzasJpPE1vGRyaSP+jXYyLimX1VkJ5WRZBQZ1+o3sTxheotJTyNNbhM4DnlS7mtagc2ZaDR++yWocs02Ad5wme6HwXjstfSO/fGr6+Xlc2ausPbAj6uc2lP2ORiqiNODsguMI5mmj05aJ8aOM0c5asF82rRuGwfJylgYIPX48mmWpLOrF4/jyHrt0fy1ny+i3L/pKtAGQvz+Kg44rOG6eXSQGq5FZ0Ht2nckihPqvzE5/grhE7eb9TYBMlPqG/Z9iymgVerovHbqv0yPhurr2twEBZjicC8Un+J6+qHNkToC9UbSZwl8vnk/QYQuJaxhNpjWaL34f3G1/ns6+UF5Izrjc+f17mVtrGOi/cb+PbjGZuxCSvUg1G5BgYvA5+l5HMmMOL6X/F5RhPup7dSxn13r5BrCe+ff/T9xgGfgcD5GiCu/wA8hiAV","3":"eJztV9uWpCAMhJD//+Yl9xAVx5nTL73SHLW0wUooCmztLW/5otK7HHuTKtfzSLVAR/qUQfe2K3z0Zyild6lSCrSGEYK+rGt/GX6uIADOkjjjyhkLZ0mhXjlVztUKP8uZq562nCHoUPoxujmB8DnonOUcYtA/Z/hQ+5Zsi7NA7hbnSTidPEVjsD4VHs5mdtBYIqQXiqQT7BRNVpAPCliKqa6whDC4/YCB3PZR+Np2CA0IbfxgDh5T2VY9t0XPllzwHF3Dlm7CDay+Mfk3Sq2m/Qg1wCb3QMdIzxnCKrEbCClJcAPpDYh04NrAuuBa4bM870oIkuN89LRIFM0r5L0VrkK6oXWgsYb7+7ZNhtmJM0N3rQIfTRzymW7zga92EEysTW9uIIow+KghdPIK4VphCpUVu9j1AX5Kz7wKRplUiJ0tdAU+zLMOTRnlhIwNnj1ldh1P2kIy58b+TOYpVkz6JUywZ3NGF7TAyEKCJYTpscNNfjz25yFbjBGLw5/82VO6wh+abdqm9FjztvDoz6CmR/UIv8SfL/O8KypF6/PR0yJRcTawv1X4H/gzNZlmGSN7DUWqzQWzg+jWLOIQQ0bdpVWYQv1af+atbeQxQRAuDTKnRTM4+P7wcV4VRcRZrar5WBZXqEPDXyRzN8sdrd6VYIwdXzENakyEpcP8dJD1Ivsw+Xef+2yaOUMNv7wmDBjuYfdvZCfp8FCgDZ777oLzhkE6I//YQXtM+o0/21Mel4Zg68cpND3H0NgWKCAWCNIAk4AvoQyxVlslNrCJsM31dvBhnjm1OGzOChT5DYWqxmqbpsmdPzcLQPcDZsEC/UtwFeGNP5eubPHUK/TvuoPFoh4CxgLLJ95pNu+ywDlXMrz0iNMcR+TLKaJonqv2yJ+7fOUhShL2EGJGuNYv4VSNZpL576GsA9pQNXkJxZJpy5Ec+go+yrPk5PVne83rzwFff87l9eclx68//9af/wHD8h31","4":"eJztWOuW3iAIROT9n7nKRRATsranf3rKZpPMZ2IQxpEE4L/9t3/H2viTfRumZ/prAAphXiUA5Aa7szVIUM70ttVX88sjxLEBYFMbJ8T7R3jlxtpZV0j8x0ap9cqSVzR6HoZmyWcOyIqkPtTCnuFfM7Tth7Cpq/Nn3LqhGo5ozCDPcPChuhg/oXkl0Dq2nmPrHfl9gM2pEuF4GLsz97CzCVufrjTs45RSK8Se5FoaG3bEeeBusenR2KjHcX3ntjZ67mhuaE/Tb+KNz+YNwBufpdZ6+IjiT5dDyj6tBBqfY+spI7I5nyO0YG6xpRxq14KYjhLKoDkG4wA1BFxD0qb5I8mB/ynAxhknISDx1KZl2qr0pJUdZUwJQYJp+edEUXj40XoR58qUEV2Tn1slRLrLXWn8zA3iwNCiyg4RI3WofVqYdA/3pilZDzBY8griROGut9Yba579pqQsoBIbTUcrOD1kV6WphoEcqBlNcr1B1FQJn5c4MPdS6xWfUUKt6xuEWcIzZW+9jLMu8579BGcQRCFNFwJ1O/E86m3lebU+6jPM1bsvfZ6wuf6tomH2zJBYNuV+Up4f+syyb3UBpdZ6+OyJ1BR06nMNLyP5JMhvUH9Mc7PvEAWKzKqmmuq+wWd9Nm3Ocr3r8wf8E32u4U2cgX1HIs/+ZJlAJgmghgWz1hmf0B8UDG39V64KaVZdodDJ/HN95nXPL071RmqtuzqndxTkDDtt8MbamrYk2S2hUBVWCVlBkhRwpmYmS3ilz4MmGsmZRKrhnT4zw+aOtxpexlmZN46998VEZU6sHp/02e513VqtK+kx+7S7tyBqyUHsRtb2DHfj7rvsh+UBdl4PWOmFK37QldslEvd5Ese1kan5nZDWowWzifiRVWBSqyqUWTLnIY/mRZ/xEdJe2CorCW05EUhKpTCV52T9gGvQofx4g4hhDfiAnHpfRVk5/F0qwas4t9I0s6aiqVU5if2xq8d702VO/r3Yrr16dON9RF7z0gHjYxG2ehn0e0Zx74VpZYwQ58eCPnQ+XumzKxjzQ8tCI3CCYQJrWwmv+AzN3gEAP+D2Yjn951BztSwlwg6v4tysaiXTZ0JNZfz0QMZJucvrYp1NLbeyIFpp+qXP0hXxpxr14l2k0xBm/exl8IM+4yzbx+jIhBmkNj/1uRbkA57RcHhEWvQZoz7jnT6/wF2Baxhme58+OsQd0m/ps622+AkrQU7wKs6ttKSxwkF+5yJhoxUUYK3IpTiFUUDsZHWVoPS81LL2Klk9IptQ9tnUYazdwd5CNn2O9TIcrQdjK7vTZ2ru2nxjLqG85FmFXMNQsiztLuAFn6VO18AqT16hfMOQ8nh90niDvwA5CB6S"}
 ans=allprop(CS)
 for a,d in ans.items():assert d.tobytes()==zlib.decompress(base64.b64decode(refs[str(a)]))
 check_lifts(CS,ans)
 print('PASS: four exact anchor rows, full symmetry, orbit sizes, ordered/unordered counts verified.')
