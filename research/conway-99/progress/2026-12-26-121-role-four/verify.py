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
def partition(n,mi=3):
 if n==0:yield ();return
 for k in range(mi,n+1):
  for qs in partition(n-k,k):yield (k,)+qs
def gshape():
 for dspec in mat([0,1,2,3]):
  for t0 in range(11):
   for t1 in range(11-t0):
    for w in partition(10-t0-t1):
     ed=[];i=4
     for (z,y),nb in zip(dspec,(t0,t1)):
      row=[z,*range(i,i+nb),y];i+=nb;ed+=list(zip(row,row[1:]))
     for k in w:
      cy=list(range(i,i+k));i+=k
      ed+=list(zip(cy,cy[1:]+cy[:1]))
     assert i==14 and len(ed)==12
     if any((a,b)in[(0,1),(1,0),(0,2),(2,0),(2,3),(3,2)]for a,b in ed):continue
     yield tuple(tuple(sorted(e))for e in ed)
def board(S,u=False):
 for mm in mat(list(range(4,14))):
  mm=set(tuple(sorted(z))for z in mm)
  if mm&set(S):continue
  mo={i:i for i in range(4)}
  for k,(a,b)in enumerate(sorted(mm)):mo[a]=2*k+4;mo[b]=2*k+5
  ed=tuple(sorted(F(mo[a],mo[b])for a,b in S))
  yield ed
def bmap(cs):
 es=list(far.values());F0=dict.fromkeys(es,0);MN=dict.fromkeys(es,0);WM=dict.fromkeys(es,0);PC=[0]*14
 for j,(p,yy,ym,mm,v) in enumerate(cs):
  k=1<<j;PC[p]|=k
  for i in yy:F0[F(p,i)]|=k;WM[F(p,i^1)]|=k
  for a,b in ym:F0[F(a,b)]|=k
  for a,b in mm:MN[F(a,b)]|=k
 return F0,MN,WM,PC
def bits(n):
 while n:
  z=n&-n;yield z.bit_length()-1;n-=z
def testH(H,maps):
 F0,MN,WM,PC=maps;q0=q1=q2=bad=0
 for y in H:
  bad|=F0[y];b=MN[y];q2|=q0&q1&b;q1^=q0&b;q0^=b
 return q1&~q0&~q2&~bad
def Jgen(E):
 if not E:yield ();return
 a=E[0]
 for j in range(1,len(E)):
  b=E[j]
  if set(vd[a])&set(vd[b]):continue
  for n in Jgen(E[1:j]+E[j+1:]):yield ((a,b),)+n
def testJ(H,J,ns,maps):
 F0,MN,WM,PC=maps
 for a,b in J:ns&=~((MN[a]|WM[a])&(MN[b]|WM[b]))
 return ns

def mkw(cs):
 WY=[dict.fromkeys(vd,0)for _ in (0,1)];CN=dict.fromkeys(vd,0)
 for j,(p,yt,yp,mm,v)in enumerate(cs):
  bit=1<<j;labels={t:u for u,pair in enumerate(yp)for t in pair}
  for t in yt:
   if t^1!=p^1: # p^1 and t are always nonmate: t on other axes
    e=F(p^1,t);WY[0][e]|=bit;WY[1][e]|=bit
  for a,b in C(yt,2):
   k=labels[a];l=labels[b]
   if k==l:continue
   e=F(a,b)
   for w in (1,2):
    if 3-w in (k,l):WY[w-1][e]|=bit
 return WY
def witness(H,W,allowed=None):
 N=0;A=B=S=0
 for i,e in enumerate(H):
  x,y=W[0][e],W[1][e]
  if allowed is not None:
   t=allowed[i];x&=t;y&=t
  S|=(A&y)|(B&x);A|=x;B|=y
 return S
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
from functools import lru_cache
def mask(S):return sum(1<<int(j) for j in S)
BS=[1<<i for i in range(99)]
def bits(v):
 while v:i=v&-v;yield i.bit_length()-1;v-=i
def record(v,c):
 # Far positive/negative supports, since all p and tip adjacency rows are fixed.
 P,N=mask(np.flatnonzero(v[14:98]>0)+14),mask(np.flatnonzero(v[14:98]<0)+14)
 return (P,N,tuple(v[:14]),tuple(vd[y]for y in bits(P|N)))
def records(cs):return [tuple(record(v,c)for v in (c[-1],D[14]+D[c[0]]-c[-1]))for c in cs]
def weak(Recs,ref=True):
 PP=[P for p in Recs for P,N,tip,_ in p];NN=[N for p in Recs for P,N,tip,_ in p];tips=[tip for p in Recs for P,N,tip,_ in p];ff=len(PP)
 S=set().union(*[set(bits(p|n))for p,n in zip(PP,NN)])
 for z in S:
  i,j=vd[z];flag=BS[z];forbid=flag
  for k in range(ff):
   if PP[k]&flag:forbid|=PP[k]
   if NN[k]&flag:forbid|=NN[k]
  for k in range(ff):
   pi,nj=PP[k],NN[k];ti=tips[k]
   if nj&flag:
    req=2-int(ti[i]>0)-int(ti[j]>0)
    if (pi&~forbid).bit_count()<req:return False
   if pi&flag:
    req=6-int(ti[i]<0)-int(ti[j]<0)
    if (nj&~forbid).bit_count()<req:return False
 return True

def lifts2(cs):
 from collections import deque
 gg=genperms(cs);v=np.array([c[-1]for c in cs]);r=np.array([D[14]+D[c[0]]-c[-1]for c in cs]);A=np.zeros((len(cs),len(cs)),bool)
 aa=anchor(cs);seen=set(aa);q=deque(aa);re=records(cs)
 for i in aa:
  nn=pairs0(cs[i],cs,v,r);fi=cs[i][-1];p=cs[i][0]; yp=set(cs[i][2])
  A[i,[j for j in nn if len(yp&set(cs[j][2]))<=2 and (cs[j][0]!=(p^1) or abs(int(fi.astype(int)@v[j])-2)<=5) and weak([re[i],re[j]])]]=True
 while q:
  a=q.popleft()
  for g in gg:
   j=int(g[a])
   if j in seen:continue
   seen.add(j);q.append(j);A[j]=A[a][g]
 assert len(seen)==len(cs) and np.all(A==A.T)
 return A
M10=list(mat(list(range(10))));ALL=(1<<945)-1
MP={(a,b):sum(1<<j for j,m in enumerate(M10)if (a,b) in m)for a,b in C(range(10),2)}
def rangeJ(H,cs,ids,W):
 L=[e for e in H if not {0,2}.intersection(vd[e])];R={e:i for i,e in enumerate(L)};J0=ALL
 for i,j in C(range(10),2):
  if set(vd[L[i]])&set(vd[L[j]]):J0&=~MP[i,j]
 LA=[]
 for u in ids:
  f=cs[u][-1];neg=[i for i,e in enumerate(L)if f[e]<0]
  assert len(neg)==4
  j0=J0
  for a,b in C(neg,2):j0&=~MP[a,b]
  a=b=hit=0
  for e in H:
   if e in R:
    i=R[e]
    if i in neg:continue
    hitj=0
    for j in neg:hitj|=MP[tuple(sorted((i,j)))]
   else:hitj=ALL
   jya=hitj if (W[0][e]>>u)&1 else 0;jyb=hitj if (W[1][e]>>u)&1 else 0
   hit|=a&jyb|b&jya;a|=jya;b|=jyb
  LA.append(j0&hit)
 return LA,J0
def highK(H,cs,maps,A,W,K=7):
 ids=list(bits(testH(H,maps)&witness(H,W)));n=len(ids)
 if n<K:return
 LA,J0=rangeJ(H,cs,ids,W);nb=[int.from_bytes(z.tobytes(),'little')for z in np.packbits(A[np.ix_(ids,ids)],axis=1,bitorder='little')]
 def rec(U,S,u):
  while U and len(u)+U.bit_count()>=K:
   k=U&-U;U-=k;i=k.bit_length()-1;jjs=S&LA[i]
   if not jjs:continue
   v=(*u,ids[i])
   if len(v)==K:yield v,jjs;continue
   yield from rec(U&nb[i],jjs,v)
 yield from rec(sum(1<<i for i,j in enumerate(LA)if j),J0,())


def lifted_geom(cs, rebuild=False):
 from collections import deque
 import base64,zlib
 cert={"0":"eJztV9uSLCEIQ4r//+ZVwEaia69Tuw/nlJRzyWirhBhriG7c+L+ilNr0rX1vb/praxkq8meoDy/9WYQngxmipABYYlc+e0/BuxL8uxARZulbFuicx/9rez4risSstb2wcTL4aBvn2k/Pwrof91bI2jxqvi1Rpb8IWRFKazUG9ddp9TAMeQGEHAXJK5DdBsKzXoxnL3X/w7oAl1TS2DvrOX6SDMsCPp4EUBIEaYjRXveu7APkED+1ZkkpE7UBrEXynYq+iHdQqOdlNd5BsmbL6PY6sW0AwE94/i4ExQDdm16OA+vakOGcIjTxPDILYlcwz0yU7oK8KsNg6IVniXnMSLzq8ewIFzzvAs7+CvYqEmdZO/Qx2OviExeHCivKDVATnu5OhnPMbj3lIaW+XqDp0BiiF4iLRwpqdBke8nz9OWV0/fn687L3+nOO688BcfHf82fdiXPb6JxgW65o0womxW79+cg291PRdFiS6rYLNUpM1ZV/9YZ0TejiFB88pg9wPBDibPjGKP//o8m9/USq5HiCeubEql2/ggM/aS0h2V9AETM/hJLgSFITe4bQy9mfGe06QepXgakV4ByNUd0Su5ACupB1is7ez3mWsaAAeXBNnkQlk0RBVJMDDCDb5ttFkAKmgoUm9+ankOISDQh3SPdgfXAB6eOI6dEFnxRioSN/lrjd9Dhs4VBEs6tsUMD8iT+P9wCpJifV9ftDTGNuvzOEkhzyfP35+nO5/lyuP59ETH/9+dCfvwC1kR6L","1":"eJztmNF62zAIhRHm/Z95AmEJjhIctd0u9pW5zo5RZMD4t2KiX/u1/8oatdbIdrr1fyqGA6R9kh3SnR1pYz/GBjmO3aNp+u9BSTIR931zE/v/O3kWBrVowsJqMnbgPTIMspvPa3PvMX9cjTPbE5SZISZ4FDPT/LIeljXNB1LWrH37zmBeUZkEy97j5o+FzNLmzt7UsTzPunsptx71BC+d7+of7aJR9a567lfsx5nT2zCaN/+yXIwG2RWyl72f/Lo0KN3yPegXY06dvS8qGdOnV/28KsJZZq9MbbtSSo/KKmAfVEtebUaaz+oW0U0nW1JIPBixP23SYMTJKzN0sZuqkhqGl0CP2KnkDoK04u69+vaVOr8xhmaQRlYAr4IWyUtjvSjRy7nNkBvCWUocXEcFNx18t/bug8FLMx2/5LH5OXnPDMjwSk4q3eHMXSG1wfunXQ29ILUM8dDo6Hi5oXRNokyd3v+y187jNbN5Ksk+jXcyg2XvYZ0XI3wNEiRrPTj2dkp/p3eUO5974FdTIPbKaRYK545og+O6VLK19N7huc0SY8FbS8r9jHwucX1USafqOlbL8D3aJCf5LT7LrIahkZNEPtcSgMzA5wR34LM9qQOQM65P6xxwq/lG6ZW484emQnqDF9DHwGeUcXAr7ZGx4E0t8kTvSOAec4HrI5szcjzhG0mcY3bpDEfvX+Nz77WZtpKtlJJpDTLdNdrsmc8lrk/rnDLaJBCpGLx3DrRoPC/IEUdamka2ZwnflYF6HpC+Ni+ZQx8N/RzasJpPE1vGRyaSP+jXYyLimX1VkJ5WRZBQZ1+o3sTxheotJTyNNbhM4DnlS7mtagc2ZaDR++yWocs02Ad5wme6HwXjstfSO/fGr6+Xlc2ausPbAj6uc2lP2ORiqiNODsguMI5mmj05aJ8aOM0c5asF82rRuGwfJylgYIPX48mmWpLOrF4/jyHrt0fy1ny+i3L/pKtAGQvz+Kg44rOG6eXSQGq5FZ0Ht2nckihPqvzE5/grhE7eb9TYBMlPqG/Z9iymgVerovHbqv0yPhurr2twEBZjicC8Un+J6+qHNkToC9UbSZwl8vnk/QYQuJaxhNpjWaL34f3G1/ns6+UF5Izrjc+f17mVtrGOi/cb+PbjGZuxCSvUg1G5BgYvA5+l5HMmMOL6X/F5RhPup7dSxn13r5BrCe+ff/T9xgGfgcD5GiCu/wA8hiAV","3":"eJztV9uWpCAMhJD//+Yl9xAVx5nTL73SHLW0wUooCmztLW/5otK7HHuTKtfzSLVAR/qUQfe2K3z0Zyild6lSCrSGEYK+rGt/GX6uIADOkjjjyhkLZ0mhXjlVztUKP8uZq562nCHoUPoxujmB8DnonOUcYtA/Z/hQ+5Zsi7NA7hbnSTidPEVjsD4VHs5mdtBYIqQXiqQT7BRNVpAPCliKqa6whDC4/YCB3PZR+Np2CA0IbfxgDh5T2VY9t0XPllzwHF3Dlm7CDay+Mfk3Sq2m/Qg1wCb3QMdIzxnCKrEbCClJcAPpDYh04NrAuuBa4bM870oIkuN89LRIFM0r5L0VrkK6oXWgsYb7+7ZNhtmJM0N3rQIfTRzymW7zga92EEysTW9uIIow+KghdPIK4VphCpUVu9j1AX5Kz7wKRplUiJ0tdAU+zLMOTRnlhIwNnj1ldh1P2kIy58b+TOYpVkz6JUywZ3NGF7TAyEKCJYTpscNNfjz25yFbjBGLw5/82VO6wh+abdqm9FjztvDoz6CmR/UIv8SfL/O8KypF6/PR0yJRcTawv1X4H/gzNZlmGSN7DUWqzQWzg+jWLOIQQ0bdpVWYQv1af+atbeQxQRAuDTKnRTM4+P7wcV4VRcRZrar5WBZXqEPDXyRzN8sdrd6VYIwdXzENakyEpcP8dJD1Ivsw+Xef+2yaOUMNv7wmDBjuYfdvZCfp8FCgDZ777oLzhkE6I//YQXtM+o0/21Mel4Zg68cpND3H0NgWKCAWCNIAk4AvoQyxVlslNrCJsM31dvBhnjm1OGzOChT5DYWqxmqbpsmdPzcLQPcDZsEC/UtwFeGNP5eubPHUK/TvuoPFoh4CxgLLJ95pNu+ywDlXMrz0iNMcR+TLKaJonqv2yJ+7fOUhShL2EGJGuNYv4VSNZpL576GsA9pQNXkJxZJpy5Ec+go+yrPk5PVne83rzwFff87l9eclx68//9af/wHD8h31","4":"eJztWOuW3iAIROT9n7nKRRATsranf3rKZpPMZ2IQxpEE4L/9t3/H2viTfRumZ/prAAphXiUA5Aa7szVIUM70ttVX88sjxLEBYFMbJ8T7R3jlxtpZV0j8x0ap9cqSVzR6HoZmyWcOyIqkPtTCnuFfM7Tth7Cpq/Nn3LqhGo5ozCDPcPChuhg/oXkl0Dq2nmPrHfl9gM2pEuF4GLsz97CzCVufrjTs45RSK8Se5FoaG3bEeeBusenR2KjHcX3ntjZ67mhuaE/Tb+KNz+YNwBufpdZ6+IjiT5dDyj6tBBqfY+spI7I5nyO0YG6xpRxq14KYjhLKoDkG4wA1BFxD0qb5I8mB/ynAxhknISDx1KZl2qr0pJUdZUwJQYJp+edEUXj40XoR58qUEV2Tn1slRLrLXWn8zA3iwNCiyg4RI3WofVqYdA/3pilZDzBY8griROGut9Yba579pqQsoBIbTUcrOD1kV6WphoEcqBlNcr1B1FQJn5c4MPdS6xWfUUKt6xuEWcIzZW+9jLMu8579BGcQRCFNFwJ1O/E86m3lebU+6jPM1bsvfZ6wuf6tomH2zJBYNuV+Up4f+syyb3UBpdZ6+OyJ1BR06nMNLyP5JMhvUH9Mc7PvEAWKzKqmmuq+wWd9Nm3Ocr3r8wf8E32u4U2cgX1HIs/+ZJlAJgmghgWz1hmf0B8UDG39V64KaVZdodDJ/HN95nXPL071RmqtuzqndxTkDDtt8MbamrYk2S2hUBVWCVlBkhRwpmYmS3ilz4MmGsmZRKrhnT4zw+aOtxpexlmZN46998VEZU6sHp/02e513VqtK+kx+7S7tyBqyUHsRtb2DHfj7rvsh+UBdl4PWOmFK37QldslEvd5Ese1kan5nZDWowWzifiRVWBSqyqUWTLnIY/mRZ/xEdJe2CorCW05EUhKpTCV52T9gGvQofx4g4hhDfiAnHpfRVk5/F0qwas4t9I0s6aiqVU5if2xq8d702VO/r3Yrr16dON9RF7z0gHjYxG2ehn0e0Zx74VpZYwQ58eCPnQ+XumzKxjzQ8tCI3CCYQJrWwmv+AzN3gEAP+D2Yjn951BztSwlwg6v4tysaiXTZ0JNZfz0QMZJucvrYp1NLbeyIFpp+qXP0hXxpxr14l2k0xBm/exl8IM+4yzbx+jIhBmkNj/1uRbkA57RcHhEWvQZoz7jnT6/wF2Baxhme58+OsQd0m/ps622+AkrQU7wKs6ttKSxwkF+5yJhoxUUYK3IpTiFUUDsZHWVoPS81LL2Klk9IptQ9tnUYazdwd5CNn2O9TIcrQdjK7vTZ2ru2nxjLqG85FmFXMNQsiztLuAFn6VO18AqT16hfMOQ8nh90niDvwA5CB6S"}
 if rebuild:
  rt=allprop(cs)
  for i,row in rt.items():
   assert bytes(row)==zlib.decompress(base64.b64decode(cert[str(i)]))
 G=genperms(cs);A=np.zeros((len(cs),len(cs)),bool);ori=np.full(len(cs),-1,dtype=int)
 for k,x in cert.items():
  a=int(k);raw=np.frombuffer(zlib.decompress(base64.b64decode(x)),np.int8);assert len(raw)==7200;A[a]=raw==1;ori[a]=a
 seen={int(x)for x in cert};q=deque(seen)
 while q:
  a=q.popleft()
  for g in G:
   j=int(g[a])
   if j in seen:continue
   seen.add(j);q.append(j);A[j]=A[a][g];ori[j]=ori[a]
 assert len(seen)==len(cs)
 print('geom',[(a,int((ori==a).sum()),int(A[a].sum()))for a in sorted(seen)if a in [0,1,3,4]],'ord',int(A.sum()),'asym',int((A!=A.T).sum()),flush=True)
 return A&A.T

from scipy.sparse import coo_matrix,csr_matrix
class Rows1:
 def __init__(self):self.a=[];self.b=[];self.v=[];self.r=[]
 def add(self,ix,vl,r):
  j=len(self.r)
  for i,k in zip(ix,vl):
   if k:self.a.append(j);self.b.append(i);self.v.append(k)
  self.r.append(r)
 def mat(self,n):return coo_matrix((self.v,(self.a,self.b)),shape=(len(self.r),n)).tocsr()
def pstar(cfields,H=None,J=None,Tlim=8,integ=False,build=False):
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
 assert build
 return M,np.array(R.r),N,np.array(B.r),L,edge
def pruneP(B,detail=False):
 from scipy.sparse import vstack
 M,b,N,d,L,e=B;F1=len(e);Cb=vstack((M,N),format='coo');Cr=Cb.tocsr();lr=np.r_[b,np.full(len(d),-20000)];ur=np.r_[b,d]
 oo=Cb.row;cc=Cb.col;vv=Cb.data.astype(np.int64);Cneg=Cr.minimum(0).astype(np.int64);Cpos=Cr.maximum(0).astype(np.int64)
 zb=np.full(L,-1,np.int8)
 pe=np.array(list(e.keys()));e1,e2=pe.T
 W=np.zeros((99,99),np.int8);W[98,:14]=W[:14,98]=1
 for i in range(14):W[i,i^1]=1
 for (i,j),t in far.items():W[t,i]=W[t,j]=W[i,t]=W[j,t]=1
 W[e1,e2]=W[e2,e1]=-1
 mask=~np.eye(99,dtype=bool)
 for it in range(50):
  z0=(zb>0).astype(int);zv=(zb<0).astype(int);const=Cr@z0
  bl=Cneg@zv+const
  bu=Cpos@zv+const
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

STATION="const readline=require(\"readline\"), rl=readline.createInterface({input:process.stdin});\nconst P0=98,X=14,ALL=(1n<<945n)-1n,FB=(1<<10)-1;let Cs,MM,tables,tot=[0,0,0,0],byshape={},lefts=[];\nconst E=[],F=Array.from({length:14},()=>[]);for(let a=0;a<14;a++)for(let b=a+1;b<14;b++)if((a^1)!==b){F[a][b]=F[b][a]=14+E.length;E.push([a,b])}\nfunction field(c){const [p,Y,yp,mm]=c,f=new Int8Array(99),r=new Int8Array(99),il=new Int8Array(99),wl=[];f[P0]=f[p]=r[P0]=r[p]=1;f[p^1]=r[p^1]=-1;let ml=0;\n for(const b of Y){f[b]=-1;r[b^1]=-1;f[F[p][b^1]]=-1;r[F[p][b]]=-1}\n for(let i=0;i<3;i++){let [a,b]=yp[i];let t=F[a][b];f[t]=1;r[t]=-1;il[t]=i+1;[a,b]=mm[i];t=F[a][b];f[t]=-1;r[t]=1}\n const yl=new Int8Array(14);yp.forEach(([a,b],i)=>yl[a]=yl[b]=i);\n for(let k=1;k<=2;k++){let w=new Int8Array(99);for(let a of Y){w[F[p^1][a]]=1;for(let b of Y)if(yl[a]!=yl[b] && (yl[a]==3-k || yl[b]==3-k))w[F[a][b]]=1}wl.push(w)}\n return {p,f,r,il,wl}\n}\nfunction makes(H){\n const S=[...Array(14).keys(),...H,P0,X],ix=new Int16Array(99).fill(-1);S.forEach((v,i)=>ix[v]=i);const G=Array.from({length:28},()=>new Set);\n function add(a,b){a=ix[a];b=ix[b];G[a].add(b);G[b].add(a)}\n for(let a=0;a<14;a++){add(a,a^1);add(a,P0)}for(let y of [X,...H])for(let a of E[y-14])add(a,y);for(let y of H)add(y,X);\n const xt=[0,2,...H],L=H.filter(e=>!E[e-14].some(t=>t==0||t==2)),li=new Int8Array(28).fill(-1);L.forEach((v,i)=>li[ix[v]]=i);const LX=L.map(x=>ix[x]);\n const Pr=E.map((_,i)=>14+i).filter(y=>ix[y]<0),pp=Pr.map(y=>E[y-14]),xr=[],xbd=[],xim=[],xfull=[];\n for(let i=0;i<14;i++)for(let j=i+1;j<14;j++){\n  let a=ix[xt[i]],b=ix[xt[j]];if(G[a].has(b)||[...G[a]].some(t=>G[b].has(t)&&S[t]!=X&&!xt.includes(S[t])))continue;\n  xr.push([a,b]);let ia=li[a],ib=li[b];xbd.push(ia>=0&&ib>=0?tables[ia][1<<ib]:0n);xim.push([ia,ib]);xfull.push([S[a],S[b]])\n }\n if(xr.length!=76)throw Error('bad length '+xr.length);\n const n=71*76;let ba=new Uint16Array(n),bb=new Uint16Array(n),ok=new Uint8Array(n).fill(1);\n for(let y=0;y<71;y++)for(let e=0;e<76;e++){\n  let i=76*y+e,[a,b]=xr[e],v=xfull[e];if([0,2].some(q=>pp[y].includes(q)!=v.includes(q))){ok[i]=0;continue}\n  for(let h of [a,b])for(let t of pp[y])if(t!=h){\n   let u=2-G[t].has(h);for(let s of G[h])u-=G[t].has(s);\n   if(u<=0)ok[i]=0;else if(u==1&&li[h]>=0){let ban=0;for(let k=0;k<10;k++)if(G[t].has(LX[k]))ban|=1<<k;(h==a?ba:bb)[i]|=ban}\n  }\n }\n return {S,ix,G,xt,L,li,LX,Pr,pp,xr,xbd,xim,xfull,ba,bb,ok}\n}\nfunction fieldtab(c,B){\n const {S,ix,G,xt,L,li,LX,Pr,pp,xr,xfull,ok}=B, n=71*76, keys=new Uint32Array(71*3), ba=new Uint16Array(n),bb=new Uint16Array(n),\n  ids=new Int8Array(n).fill(1),W=new Uint8Array(28),M=new Uint8Array(28);for(let h of xt)if(c.r[h]>0)M[ix[h]]=1;\n for(let j=0;j<2;j++){\n  let v=j?c.r:c.f;const live=new Int8Array(28),pos=new Int8Array(28),neg=new Int8Array(28);\n  for(let u=0;u<28;u++){for(let s of G[u]){if(v[S[s]]>0)pos[u]++;if(v[S[s]]<0)neg[u]++}live[u]=v[S[u]]<0?2:v[S[u]]>0?Number(S[u]==P0||S[u]==c.p):Math.max(pos[u],neg[u]-2)}\n  // Ban all actual mate choices that fail after attaching this outside site. An unpaired station returns FB for a fixed impossibility.\n  const gates=new Uint16Array(28*9);\n  for(let u=0;u<28;u++)for(let sign=-1;sign<=1;sign++)for(let ty=0;ty<=2;ty++){\n   const m=li[u],z=v[S[u]],key=9*u+3*(sign+1)+ty;let ban=0;\n   for(let k=0;k<(m<0?1:10);k++){let l=m<0?-1:LX[k],sp=pos[u]+(l>=0&&v[S[l]]>0),sn=neg[u]+(l>=0&&v[S[l]]<0);\n    // JS false/true coercion in sums is numeric.\n    let low=z==0?Math.max(sp+(sign>0),sn+(sign<0)-2):live[u];let bad= z<0?(sign<0||sp+(sign>0)>2): z>0?(sign>0||sn+(sign<0)>(S[u]==P0||S[u]==c.p?7:6)):\n      (low>2 || low==2 && ((sign>=0&&ty>0)||[...G[u]].some(s=>v[S[s]]>=0&&live[s]>0)||(l>=0&&v[S[l]]>=0&&live[l]>0)));\n    if(sign==0&&ty==2&&z>=0&&low>0)bad=true;\n    if(bad)ban|=m<0?FB:1<<k;\n   }gates[key]=ban;\n  }\n  const pOnly=pp.map(q=>q.filter(t=>t!=0&&t!=2)),ph=pOnly.map(q=>q.reduce((a,t)=>[a[0]+(v[t]>0),a[1]+(v[t]<0)],[0,0])),xh=xfull.map(q=>q.reduce((a,t)=>[a[0]+(v[t]>0),a[1]+(v[t]<0)],[0,0]));\n  for(let y=0;y<71;y++){let z=Pr[y],sg=v[z],p=pOnly[y],u0=3*(sg+1);for(let e=0;e<76;e++){let oi=76*y+e;if(!ok[oi]||!ids[oi])continue;\n   let pp=ph[y][0]+xh[e][0],nn=ph[y][1]+xh[e][1],ty=sg==0?Math.max(pp,nn-2):sg<0?2:0;\n   if(sg<0&&(nn||pp>2)||sg>0&&pp||ty>2){ids[oi]=0;continue}\n   let key=u0+ty,[a,b]=xr[e],g1=gates[9*a+key],g2=gates[9*b+key];\n   if(g1==FB||g2==FB||p.some(t=>gates[9*t+key]==FB)){ids[oi]=0;continue}\n   ba[oi]|=g1;bb[oi]|=g2;\n   if(!j){\n    if(c.il[z]>1){let w=c.wl[c.il[z]-2],ta=M[a],tb=M[b];if(ta+tb!=1||!w[S[ta?b:a]]){ids[oi]=0;continue}\n      let h=ta?b:a;if(li[h]>=0){let mb=0;for(let t=0;t<10;t++)if(v[L[t]]>=0)mb|=1<<t;(ta?bb:ba)[oi]|=mb}\n    }\n    if(M[a]&&M[b]&&(c.f[z]!=0||c.r[z]!=0||B.pp[y].some(t=>c.r[t]>=0))){ids[oi]=0;continue}\n   }\n  }}\n }\n for(let i=0;i<n;i++)if(ids[i]&&ok[i]){let y=(i/76)|0,j=i%76;keys[3*y+(j>>5)]|=1<<(j&31)}\n return {keys,ba,bb}\n}\nfunction pop32(v){v-=v>>>1&0x55555555;v=(v&0x33333333)+(v>>>2&0x33333333);return ((v+(v>>>4)&0x0f0f0f0f)*0x01010101)>>>24}\nconst ROWMASK=(1n<<71n)-1n;\nfunction pop(x){return pop32(Number(x&0xffffffffn))+pop32(Number((x>>32n)&0xffffffffn))+pop32(Number(x>>64n))}\nfunction degreeFeasible(need,tall,Fsets,maybe,forced,nlim){\n if(forced&~maybe)return false;let count=0;\n function solve(sel,free){\n  if(++count>nlim)return true; // conservative \"unresolved\"\n  let few=null,fc=1e6;\n  for(;;){\n   few=null;fc=1e6;let no=0n,yes=0n,bad=false;\n   const seln=pop(sel),fn=pop(free),nn=need-seln;\n   if(nn<0||nn>fn)return false;\n   function req(t,a,b){\n    const S=free&t,f=pop(S);\n    if(b<0||a>f||a>b){bad=true;return}\n    if(!b)no|=S;\n    else if(a==f)yes|=S;\n    else if(S&&a==b){\n     let r=Math.min(a,f-a),cost=r==1?f:r==2?f*(f-1)/2:100+f;\n     if(cost<fc){fc=cost;few=[S,a,f,r]}\n    }\n   }\n   req(ROWMASK,nn,nn);\n   for(let [t,d]of tall){let rem=d-pop(sel&t);req(t,rem,rem);if(bad)return false}\n   for(let [ps,ns,zs,opts]of Fsets){\n    let lP=pop(sel&ps),lN=pop(sel&ns),lZ=seln-lP-lN,up=pop(free&ps),un=pop(free&ns),uz=fn-up-un;\n    let mi=[100,100,100],ma=[-1,-1,-1];for(let [tp,tn,tz]of opts){\n     let p=tp-lP,n=tn-lN,z=tz-lZ;if(p<0||p>up||n<0||n>un||z<0||z>uz)continue;\n     mi[0]=Math.min(mi[0],p);mi[1]=Math.min(mi[1],n);mi[2]=Math.min(mi[2],z);\n     ma[0]=Math.max(ma[0],p);ma[1]=Math.max(ma[1],n);ma[2]=Math.max(ma[2],z)\n    }if(ma[0]<0)return false;req(ps,mi[0],ma[0]);req(ns,mi[1],ma[1]);req(zs,mi[2],ma[2]);if(bad)return false;\n   }\n   if(yes&no)return false;\n   if(!nn||!free)return true;\n   if(!(yes|no))break;sel|=yes;free&=~(yes|no);\n  }\n  if(few&&few[3]<=2){\n   let [S,a,f,r]=few,T=S,rest=free&~S,inc=a<=f-a;\n   while(T){let x=T&-T;T-=x;if(r==1){if(solve(sel|(inc?x:S&~x),rest))return true}else{\n    for(let U=T;U;){let y=U&-U;U-=y;let both=x|y;if(solve(sel|(inc?both:S&~both),rest))return true}\n   }}return false\n  }\n  let x=(few?few[0]:free)&-(few?few[0]:free);return solve(sel|x,free&~x)||solve(sel,free&~x)\n }\n return solve(forced,maybe&~forced)\n}\nfunction accurate(B,fs,tids,j,candidate,mode=0){\n const {Pr,xt,S,G,ix,L,LX,ba,bb,xim,xbd,xfull}=B, n=14,maybe=Array(n).fill(0n),must=Array(n).fill(0n),jbit=1n<<BigInt(j);\n let mate=new Int8Array(10);for(const [a,b]of MM[j]){mate[a]=b;mate[b]=a}\n for(let y=0;y<71;y++){\n  let _or=0,_and=(1<<14)-1;\n  for(let c=0;c<3;c++)for(let mm=candidate[3*y+c]>>>0;mm;){let k=31-Math.clz32((mm&-mm)>>>0);mm=(mm&(mm-1))>>>0;\n   const e=(c<<5)+k,[a,b]=xim[e],oi=76*y+e;if(xbd[e]&jbit)continue;\n   let ma=a<0?0:1<<mate[a],mb=b<0?0:1<<mate[b];if(ba[oi]&ma||bb[oi]&mb||fs.some(f=>(f.ba[oi]&ma)||(f.bb[oi]&mb)))continue;\n   const z=xfull[e],q=1<<xt.indexOf(z[0])|1<<xt.indexOf(z[1]);_or|=q;_and&=q;\n  }\n  if(!_or)return true;\n  for(let k=0;k<14;k++){let yt=1n<<BigInt(y);if(_or>>k&1)maybe[k]|=yt;if(_and>>k&1)must[k]|=yt}\n }\n let T=[...G].map(s=>new Set(s));for(let [a,b]of MM[j]){T[LX[a]].add(LX[b]);T[LX[b]].add(LX[a])}\n let tall=Array.from({length:14},(_,t)=>Pr.reduce((m,z,i)=>E[z-14].includes(t)?m|1n<<BigInt(i):m,0n))\n let fv=[];for(let id of tids){let cs=Cs[id];for(let v of [cs.f,cs.r]){\n   let p=0n,n=0n;for(let y=0;y<71;y++){let s=v[Pr[y]];if(s>0)p|=1n<<BigInt(y);if(s<0)n|=1n<<BigInt(y)}\n   let pos=new Int8Array(28),neg=new Int8Array(28),min=new Int8Array(28);\n   for(let i=0;i<28;i++){for(let a of T[i]){pos[i]+=(v[S[a]]>0);neg[i]+=(v[S[a]]<0)}\n    min[i]=v[S[i]]<0?2:v[S[i]]>0?Number(S[i]==P0||S[i]==cs.p):Math.max(pos[i],neg[i]-2)}\n   fv.push({v,cs,p,n,z:ROWMASK&~(p|n),pos,neg,min})\n }}\n // prioritize ordinary stations with the tightest supported neighborhood and include both caps.\n let ord=Array.from({length:14},(_,i)=>i).sort((a,b)=>pop(maybe[a]&~must[a])-pop(maybe[b]&~must[b]));\n for(let k of ord){\n  let h=ix[xt[k]],need=14-T[h].size;\n  if(k<2)continue; // centers 0/2 already known exactly in p chart; skip only as a weakening\n  let ti=tall.map((m,t)=>{let d=2-Number(T[t].has(h));for(let a of T[t])d-=T[h].has(a);return [m,d]});\n  let ff=[];for(let o of fv){let {v,cs,p,n,z,pos,neg,min}=o,sg=v[S[h]],ops=[];\n   let full=sg<0?[2]:sg>0?[Number(S[h]==P0||S[h]==cs.p)]:[0,1,2];\n   if(sg==0&&[...T[h]].some(a=>v[S[a]]>=0&&min[a]>0))full=[0,1];\n   for(let t of full){let P=t-pos[h],N=(sg<0?0:sg>0?(6+(S[h]==P0||S[h]==cs.p)):t+2)-neg[h],Z=need-P-N;if(P>=0&&N>=0&&Z>=0)ops.push([P,N,Z])}\n   if(!ops.length)return true;ff.push([p,n,z,ops])\n  }\n  if(!degreeFeasible(need,ti,ff,maybe[k],must[k],3000))return true;\n }\n return false\n}\n\nfunction processH(H,ks,shape){\n let B=makes(H),nn=0,d=0,keep=0,tt=0,Fs={};const {xr,xbd,xim,ba,bb}=B;\n for(let z of ks){let tids=z[0],js=z[1];tt+=js.length;let jj=0n;for(let t of js)jj|=1n<<BigInt(t);\n  let fs=tids.map(i=>Fs[i]||(Fs[i]=fieldtab(Cs[i],B))),candidate=new Uint32Array(213).fill(0xffffffff);\n  for(let f of fs)for(let a=0;a<213;a++)candidate[a]&=f.keys[a];\n  let counts=new Uint8Array(71),order=Array.from({length:71},(_,y)=>y);for(let y of order)counts[y]=pop32(candidate[3*y])+pop32(candidate[3*y+1])+pop32(candidate[3*y+2]);\n  order.sort((a,b)=>counts[a]-counts[b]);if(!counts[order[0]])continue;\n  for(let y of order){let viable=0n;\n   outer: for(let c=0;c<3;c++){let m=candidate[3*y+c]>>>0;while(m){let k=31-Math.clz32((m&-m)>>>0);m=(m&(m-1))>>>0;let e=(c<<5)+k,oi=76*y+e,[a,b]=xim[e],a1=ba[oi],b1=bb[oi];\n    for(let f of fs){a1|=f.ba[oi];b1|=f.bb[oi]}\n    viable|=jj&~(xbd[e]|(a<0?0n:tables[a][a1])|(b<0?0n:tables[b][b1]));if(viable==jj)break outer;\n   }}\n   jj=viable;if(!jj)break;\n  }\n  if(jj){keep++;let arr=js.filter(t=>(jj&(1n<<BigInt(t)))!=0n);let uncut=arr.filter(j=>!accurate(B,fs,tids,j,candidate));d+=uncut.length;if(uncut.length)lefts.push([shape,H,tids,uncut])}\n }\n return [ks.length,tt,keep,d]\n}\nrl.on('line',l=>{let part=JSON.parse(l);if(part[0]=='init'){Cs=part[1].map(field);MM=part[2];tables=Array.from({length:10},()=>Array(1024).fill(0n));\n for(let j=0;j<945;j++)for(let [a,b]of MM[j]){tables[a][1<<b]|=1n<<BigInt(j);tables[b][1<<a]|=1n<<BigInt(j)}\n for(let u=0;u<10;u++)for(let m=1;m<1024;m++){let b=m&-m;tables[u][m]=tables[u][b]|tables[u][m^b]}\n }else if(part[0]=='H'){let n=processH(part[2],part[3],part[1]);for(let i=0;i<4;i++)tot[i]+=n[i]}else if(part[0]=='log'){console.log(JSON.stringify([part[1],tot,lefts.length,require('zlib').deflateSync(JSON.stringify(lefts)).toString('base64')]));lefts=[]}});\n"
FRONTIER=[[0,"eJyLjgUAARUAuQ=="],[10,"eJztzrsJA0EMANGGJpBW361lUf9tGB8YLnTgyFw+POac5miyGhd8U4tyWumgk61sZ9dwugRLS0JECBcnZedwzGrewddSx6+k5+l5ep7++UnlRoWR9dHsouxGNUurCdEgXJvoHcNZNTMv8cUNzA=="],[20,"eJztzEsRwEAIBUFDcwjLZx9aKPzbiIxc0gJ6xi5jhT94k0aKEgpUtNFOB32X8eOGl4mIa2TqoY60jFK7/Ndn176O4GJJ"],[30,"eJzt2Fty2zAMBdAN3Q+8Qa5F4/1vowPKkh9pOlNHbtyYP/lyDi9ESgK0LKJYOKACU3jAG6IjCWloiubohp4nLMIaEO4EdQoEZSKC+gmLppzqF8+xDO5lFSTD4mEpetQ/WDg0heHCjiAnRDNfl4EIHeEFHev9w3xzX+e+zn39//LVXujwBM12j6kZNlQKNXg2PWFxaQ9ZjaBJeW/B87Fsw/uY7WHvx9Saw8tBjnNSN1is91hLghBHnQiGWndEMJ+whBpC/encO+3EO9U6T92r7MQ71fpyp84+cDdvbEPnlWPyhIgmlL3BjRzJWhci897SS7Rz5/S7aA0irZ2j+doXtBxUrhTDZGvCorQWI5BemjBhgrE7zHrAKQPBVI2JSYOpTu9lPekw3rx2vsNuPdZxpFihwQ3emZHkdISneqw38818b5fP7r3zO0M3zwJKoXDyPZ8MT+mLlsSVBT+/0r7o+XHerHXWOmudtT67VrV6rlsf7fvau9tVazZa7kaw8BpTat2uVapWW5YRk/o+qu2UXw1N+wAW+7gp1KkGpg71HtCQGHSt4n+g9IqSbXIVh44v15EO69Wk+6DE7c6KrULdPoFfiqy1rQI1rn5BYPUnYqySXT6hKtZNeeeLZR0iErtX145kzNP0l5TzJ1TKOmH2lQpYXl0svtJqZF0nmoS6D6bBqWb9znUnMssRlvhx1sw1c81cPz+X0mZp3z7c7U96vbHGe8NzgL49pqOehdym9a3W6Rfgh1Lp"],[40,"eJyt1ltu5EAIBdAN3Q8eBRRrsbz/bYzq1XbcnYla9nesowsFdLZNGRs71KEJC1iFB6KgKqojGanIsmNTax+5Gow0YMmEILUdG7Pu7YubltGw4BZwy5um2ClfM5/wbmY8OOZy6WEBW4KdnjBnzqfMcy+7+YS3Mr5b3KzQj5aICtSC2uMIrHBtRWtD9EOu/1oWATUzqHOguEsLV1ed9UPfvvVcavfuWCo/s31vpZysmz3L3/rfevbmFT7NBnfysmfGjaowErnsRJ17Vp8w57zdtc678FS+Yx/e7tSf1sG83RTKuf/8hDn695h56iN9OzMfrZHvepuKzXn2gOeyGoSMHVstCREtr5mmNc5CDGOFCT1A9s0VunbtD0pUGlP7RbEfF0Xoy1iimr9Y7AkOwTL1ZcYyHV5Reb3EMoUDKmLQjP4m5VWryhOWdsv13dJ+pQgh61DZEPtIuUC99iMcsELNStmx2Zy2aTGKouTp4pVLLpYwlJIFRr1l4XBP37FlvVAxqdn/KxVaIUavA+rt496t4JGqDEpPO5CnCv0YsnAIZVOERpVBpYUqczUnFUeB8+eZl+MzVaVGBYRrjAnxiPYXz5HKTwV+TsVjM6NN1/jPaaWy1P4itu/7P2KtOaI="],[50,"eJyLjgUAARUAuQ=="],[60,"eJzt2UFuGzEMRuELcSGRoiSexfD9r1FoxkaSwuOO7UUZ4O3bP6r1BfBTLxevcqldrIhNcZfepU+ZTabL7BJVwiTaVS7VRpE6SojVcLGIJq7ar3KJater/LU1pIcMk9FkVpm2zTWJ9RemV6mjuZiPLtZNpfeYV7m04dvU2KdUWhFv4nNb021nP5lKjKtcRu+itlbMmtgYKl5s/RDzIuZt/Qxpdb44O+s/Zj+cXGviEbZNvjE3Z4jWvg5jIa03F6++bkq9i/Yhs8THkz0s1uT7c8OPTtjeP+VtceyL0tvGSr2/NnW7jhZfNyw+xu2agQhEIAIRiEAE4m+AOOq2Ve9btn/dHN1FdS5vEdLGCHGtvr5uruvtKmMcXfH5yV5aWZNvzc3y7IQe750yluvaq5gWFVtf3ltsn6E3FW8h7ipdj6756ey6n6PZDyfXmvQZZZt8c87Uvh1OulfdT/ja1Pdr2ZKnuvgI3e8GiEAEIhCBCEQg/gaIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYiqIxAqxkiJWgAhEIAIRiEAEYjqItm21HwmgRdR0fX9d1zq1iddRTkM8N9lHPwfx0Zz5sxOegvhgNqyLauli1YfYWH+4aH0J4uGs1uPZDyfXmvT9A3h7zur8drg7nucQH0x9vxaL7VruqIEIRCACEYhABOIvgbjeJG17k2w/UkCraFv/ShvrXVKHtIj60oP2o9n14T2d/XByrUkf9dyD9oO52dqCuJ6L5/qNK0W8Rpx+0D432bWee9A+nNNydMIzD9oHs7dF2xfvj9DPH7QfTN2uI9rXDd8fx5//zwoQgQhEIAIRiEBMA5FYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiEBMBZFYIVZSxAoQgQhEIAIRiED8XxCvfwCoT9iw"],[70,"eJzt1E2uwjAMBOALzcK/4/gsVe5/jacU+igqrGHB2tLnOPJ429jYlLBGGJLIATYqMBwj0YIOdE1soxKmLYgOgqoC5uiJTYNz4kd9lHJ/puSk3SnTSniVIxgCehIcjIktqn/Wd1ixW35Y9spqgRfXTmgjQxuUsUocP+ubrOhLtO0R7Q7sexGsQmoG6Hu00/mjPkaVnLehFrUi/b8NgVa0rxMskTDzgjcTkZ0olWWtqFc9ef7wWCjdvTgf+0rC3BXRrkgtBWvY3kmuVB6Uv6OUd8rDwGxeqfOUelB+aKt3y4CZKUIlEC0KDllNXAZc9cLd/v9u6eJO/2/aXKdwTSkJahVYtUqd7yg9qHxBJW9Uuheot0fnnPMPqKboXw=="],[80,"eJyLjgUAARUAuQ=="],[90,"eJyd1EsSozAMBNAL9UJ/2WehuP81pmQgYwhkktmwfFY3lpelKRYOKMMCnvCGJKQgDU3RAp3RdcUi1AkilNAQglkm3ChWLI3X+u5UDoo/U/miEmaNitI3iqH9mOrqoNvnqUL+gzorSFJfsXT7kRIRqGtAQx1uwvDONVX6b9SNgiSnFQvTpfey+HPCp97PZX1JnZX7sr6g9rI6NEzgxq1i6ltZ/6ZulPuypMP4KJ6HZW+WcyVUuLjCu7RXwna57wzrnykrqhUV8K58oXyj/O8WRiAamsxaxdAkGBHXJWW4N0IkbafIbG1r6J+tLMvOFq9YzHOyqq1ElTBH9MOqw7N2x92hwVExbTRWFM2UalHXts5UyzPVR2Nl5JYwXm3p25vFR8gcPz3qwrND2VvdUkey9pGwwzrNXg7Pv/AEyqF1yaS8GO0bovnsKczv3tTNG69dJqZnJyKRZOOZCPqN2keTWpJwmPeKOh5CUbvE9ONnPozVCNOC72NVa9L9N2ofSwnaU2BB1RiVpdofItZ584Lva9QyHtoyS4S3h9EeOX1K6QJpuq7rHyXghlA="],[100,"eJyLjgUAARUAuQ=="],[110,"eJyLjgUAARUAuQ=="],[120,"eJyLjgUAARUAuQ=="],[130,"eJztzruNAzAMBNGGNuCK/1oI9t+GYUVOD7hQ+eBhZniIYeA0LGCFCKShiHJUoIk2dC6GJx3MdKg3od0NF/PFlNbe4g9Yyz9i7+ydvbN3Njx6MRVYXqyR53r6631TmkMjEy6ScJNGkFxM5O5+AFlqGRU="],[140,"eJztzEERwEAIBEFD84Bw7IEWCv82IiOftICe8QjGRTjRpJHFfSijRDsd9KHvMhEtzqlLZhmyDpSuZR5plz/7NtsXoSBjUQ=="],[150,"eJztmF1yGkEMhC/UD/rX6CwU979GSrO7DuC4KmWwTcI8A992jzRLS6cTG+PEATWYwgU+EIUUpGEohqMMlWechG1AOB3qGrDQhHPYGadIOZ/xdTDfYckHjCdMUf0LdXdoKMOsBMEkiDGfwzTA7I8AFstjgd+rcFV3VXdV99+srl8URI+C2BuQOQsHVWA2Cj5U+yPXz8GSoMF5C4PFJ9VN4Ht1nwf+N3bzAOZkznbpuxbbdUsnCKtCVBhqg7pvqiFVEKKv5r1YOV7M7uq+pyrHi9l9zu6T91EoD8N/4BlBpOPQxht9FCPrlpUXseBgDUXJdnhlCpGWxUFwEkNwzsBV+7nlxhJYwHnqipY2AsVbFfaIptnf4ymH4dSPJaemjAQXLeCzA62BVhM4ZrvIvGsbc8bPCaQImCXDfRDCied1yztgI65hJrgfGPxA4LK77C67y+5P2eVroN286lmDoaIMDeHdc/B81RuB7R6gxoOBS+FS+KIKpRroNnO57MDfyS1nks+eXAQurvCSTm3qvcgrXqyfZo03Vu6sntW24SrmcLXPamNUb61Hb60LGumwsO6LPJL337PqI9bg/Ih1uUvfbcqu68C02yR4Zc/MTles7ma/0KXX0vbVvPRsO3cE1sT+86MpeZshnTZWTl1xsPiCxds8Kj2p7Jieg4kdXvMiyW7yXpj4A2FL2VK2lL2UsvMvbeX3Fw=="],[160,"eJzt1jty3EAMBNALdTD4A2dh8f7XcM2HuxRtBSvS5cSBolW96hkSTWwbGWEjhwSkYA5LhCAUSUhBOopQumPjVgG2aBAzg7gw1M12bCGx7/iP/XuMJ0ZQW5gHvIbnKEEpKnZsqQpmIcgAXRqsyMcvjsxElj1hCk3zQ4uFu5P9nGTjnHCuiX0ajEX8G8xF4RK4ogGlNxp0oDTdHZuYKcRVYI2s315DNOmPg1nAyeCUR1BrE72Lsf2FhAOdCZM/xd4OEX29Q1KY9D9/BJ0Jn0NPd0n6CDYSmujl5b7WglwwZrbXxDFMmY5R5s+xU71QzElZM8xUCLmO3k/ANXr3sFV+R7qfYL0PXtjde8tvHwIVruCp7Psr8gdQTKqPGcPa7ObTZOQj2JqIXEVwO+F5Igb6CHg35dv7vWFqlcG1+n+GrqSPoef7HOgj4JFyYvb6hMaBOTzH8rE2j/UJZWqQUTWVBGvjBR+jJ8fycReT3n+aXzB5Y9EQfJzUJtn/tY0RzgZ1D5i2glWNtaj0jHGh9y6d5lgvyYjDoJoFa96bKgTu1ZPVChbnlpdxyjoF8/c6FIKxs4lzzHDRtMab7mdr5YrTs6QD8mlFtm41MGWbq4xHjA/GccZ65Yp1xmuutUdGMdasHbmsOAey7/svwpySlg=="]]
import sys,json,subprocess,threading,base64,zlib
def decode(pack):
 return json.loads(zlib.decompress(base64.b64decode(pack)))
def terminal(packs,cs):
 rows=set();ct=Counter();untrim=0
 for p in packs:
  for sid,H,K,J in decode(p):
   untrim+=len(J)
   for j in J:rows.add((tuple(H),tuple(K),j))
 assert untrim==3448 and len(rows)==312,(untrim,len(rows))
 for H,K,j in sorted(rows):
  L=[e for e in H if not {0,2}.intersection(vd[e])];J=[(L[i],L[t])for i,t in M10[j]]
  T=pstar([cs[i]for i in K],H=H,J=J,build=True)
  o=('excluded',0,0)if len(T)==2 else pruneP(T);ct[o[0]]+=1
  assert o[0]!='open',(H,K,j,o)
 assert dict(ct)=={'row':158,'codegree':102,'edge':48,'common':4},ct
 print('PASS 3448 named fills, 312 distinct triples: ',dict(ct),flush=True)
def full(cs,atlas):
 A=lifts2(cs)&lifted_geom(cs,atlas);maps=bmap(cs);W=mkw(cs);stats=Counter()
 proc=subprocess.Popen(['node','-e',STATION],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
 logs=[]
 def collect():
  for ln in proc.stdout:
   a=json.loads(ln);logs.append(a);print('topology',a[0],a[1],flush=True)
 th=threading.Thread(target=collect);th.start()
 def send(a):print(json.dumps(a,separators=(',',':')),file=proc.stdin)
 send(['init',[[p,Y,yp,mm]for p,Y,yp,mm,f in cs],M10])
 for k,S in enumerate(gshape()):
  stats['topologies']+=1
  for H in board(S):
   stats['boards']+=1
   G=[[K,list(bits(J))]for K,J in highK(H,cs,maps,A,W,5)]
   if G:
    stats['high']+=1;send(['H',k,H,G])
  if k%10==0 or k==160:send(['log',k]);proc.stdin.flush()
 proc.stdin.close();assert proc.wait()==0;th.join()
 assert stats=={'topologies':161,'boards':57019,'high':10549},stats
 assert [i for i,*_ in logs]==list(range(0,161,10))
 assert logs[-1][1]==[431193,9236122,190991,3448],logs[-1][1]
 # Compare to separately archived full-domain terminal input as labelled records, never modulo a graph symmetry.
 def data(p):return [(s,tuple(h),tuple(k),tuple(j))for s,h,k,j in decode(p)]
 for a,(_,packed) in zip(logs,FRONTIER):
  assert Counter(data(a[3]))==Counter(data(packed))
 return [a[3] for a in logs]
if __name__=='__main__':
 cs=gen()
 if '--terminal' in sys.argv:packs=[p for _,p in FRONTIER]
 else:packs=full(cs,'--rebuild-atlas' in sys.argv)
 terminal(packs,cs)
