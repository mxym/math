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
  if (zb>=0).sum()==old:return 'open',it,old,zb.copy(),W.copy()
 return 'open',50,(zb>=0).sum(),zb.copy(),W.copy()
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


def makeS(H,J):
 sites=[*V,*H,lead,X];po={v:i for i,v in enumerate(sites)};A=np.zeros((28,28),int)
 for t in V:A[t,t^1]=A[t,26]=A[26,t]=1
 for y in [X,*H]:
  for t in vd[y]:A[t,po[y]]=A[po[y],t]=1
 for a,b in J:A[po[a],po[b]]=A[po[b],po[a]]=1
 for a in H:A[po[X],po[a]]=A[po[a],po[X]]=1
 xt=[0,2,*H];Pr=[n for n in vd if n not in {X,*H}]
 pp=[set(vd[n])for n in Pr];xx=[]
 for a,b in C(xt,2):
  if A[po[a],po[b]]:continue
  ids=tuple(x for x in sites if x not in xt and x!=X and A[po[x],po[a]] and A[po[x],po[b]])
  if ids:assert len(ids)==1;continue
  xx.append((a,b))
 assert len(xx)==len(pp)==71
 # signature neighbor S: (rowP, colX, sites)
 U=np.zeros((71,71,28),np.int8)
 for i,y in enumerate(pp):
  for t in y:U[i,:,po[t]]=1
 for j,x in enumerate(xx):
  for t in x:U[:,j,po[t]]=1
 E=np.ones((71,71),bool)
 for t in (0,2):E&=np.array([t in R for R in pp])[:,None]==np.array([t in R for R in xx])[None,:]
 cap=2-A-A@A;np.fill_diagonal(cap,14-np.diag(A@A));assert cap.min()>=0
 for i,j in C(range(28),2):
  if cap[i,j]==0:E&=~(U[:,:,i].astype(bool)&U[:,:,j].astype(bool))
 return sites,Pr,xx,U,E,A
def couple(f,sites,Pr,U,A):
 v=f[sites];vs=f[Pr][:,None];P=(v>0).astype(np.int8);N=(v<0).astype(np.int8)
 yP=U@P;yN=U@N;sP=A@P;sN=A@N
 M=~(((vs<0)&((yN>0)|(yP>2)))|((vs>0)&(yP>0))|((vs==0)&(yP>2)))
 # every neutral b seeing two positives, all its nonnegative neighbors see no positive.
 yn=(U@((v==0)&(sP>0)).astype(np.int8))>0
 sn=(U@((v==0)&(sP==2)).astype(np.int8))>0
 M&=~((vs==0)&(((yP==2)&yn)|((yP>0)&sn)))
 # no other positive when S vertex already sees full P budget
 done=((v<0)&(sP==2))|((v==0)&(sP==2))|(v>0)
 M&=~((vs>0)&((U@done.astype(np.int8))>0))
 return M
def cmat(c,board):
 sites,Pr,xx,U,E,A=board
 v=c[-1];r=D[14]+D[c[0]]-v;m=couple(v,sites,Pr,U,A)&couple(r,sites,Pr,U,A)&E
 # original two other darks: one of two opposite MM at x and one actual exceptional neutral W
 wy,wm=c[2],c[3];MM={F(a,b)for a,b in wm};mseen={s for s in sites if s in MM};assert len(mseen)==2
 for idx,(a,b)in enumerate(wy[1:],1):
  y=F(a,b);i=Pr.index(y)
  for j,xxp in enumerate(xx):
   if not m[i,j]:continue
   if len(mseen&set(xxp))!=1:m[i,j]=False;continue
   w=next(k for k in xxp if k not in mseen)
   if w<14 or w not in rdW(c,idx):m[i,j]=False
 # reflected dual neutral witness for two seen MM has parents negative for refl
 for j,e in enumerate(xx):
  if set(e)!=mseen:continue
  for i,z in enumerate(Pr):
   if any(r[k]>=0 for k in vd[z]) or r[z]!=0 or v[z]!=0:m[i,j]=False
 return m
def rdW(c,k):
 p,yt,yp,mm,v=c;lab={t:u for u,z in enumerate(yp)for t in z}
 return {F(p^1,a)for a in yt}|{F(a,b)for a,b in C(yt,2)if lab[a]!=lab[b]and 3-k in (lab[a],lab[b])}


from scipy.sparse.csgraph import maximum_bipartite_matching
from functools import lru_cache
def dualize(H,J):
 b0=makeS(H,J);sites,Pr,xx,U,E,A=b0;rev={}
 idx={s:i for i,s in enumerate(sites)}
 mate={0:next(z for z in H if 0 in vd[z]),2:next(z for z in H if 2 in vd[z])}
 num={0:0,mate[0]:1,2:2,mate[2]:3}
 for i,(a,b)in enumerate(sorted(tuple(sorted(y))for y in J)):num[a]=4+2*i;num[b]=5+2*i
 assert len(num)==14 and set(num.values())==set(range(14))
 rev.update(num);rev[X]=98;rev[98]=X
 for i in range(14):
  if i in num:continue
  ab=[num[t]for t in num if A[idx[i],idx[t]]];assert len(ab)==2
  rev[i]=F(*ab)
 hh=tuple(sorted(rev[i]for i in range(14)if i not in (0,2)))
 jj=tuple(sorted(tuple(sorted((rev[i],rev[i^1])))for i in range(4,14,2)))
 b1=makeS(hh,jj);s1,pr1,xx1,u1,e1,a1=b1;ix={z:i for i,z in enumerate(s1)};to=np.array([ix[rev[z]]for z in sites]);assert np.array_equal(A,a1[np.ix_(to,to)])
 rr=np.array([pr1.index(F(num[a],num[b]))for a,b in xx]);tt={tuple(sorted(q)):i for i,q in enumerate(xx1)}
 cc=np.array([tt[tuple(sorted((rev[a],rev[b])))]for a,b in [vd[j]for j in Pr]])
 assert np.array_equal(E,e1[rr[None,:],cc[:,None]])
 assert np.array_equal(U,u1[rr[None,:],cc[:,None]][:,:,to])
 return hh,jj,b0,b1,rev,rr,cc,to
def validids(H,J,maps,W):
 ns=testH(H,maps);t=testJ(H,J,ns,maps);mm={a:b for a,b in (*J,*[(b,a)for a,b in J])}
 allow=[maps[1][mm[e]]|maps[2][mm[e]] if e in mm else -1 for e in H]
 return list(bits(t&witness(H,W,allow)))
def flatds(H,J,cs):
 hh,jj,b0,b1,rev,rr,cc,to=dualize(H,J)
 full=[b0,b1];pind=np.array(list(range(71)))
 def cm(side,c):
  m=cmat(cs[c],full[side]);return m if not side else m[rr[None,:],cc[:,None]]
 def eqdata(side,k):
  sites,Pr,xx,U,E,A=full[side];xt=[0,2,*(hh if side else H)]
  us=[sites.index(z) for z in xt];fl=[cs[k][-1],D[14]+D[cs[k][0]]-cs[k][-1]];eq=[];ub=[]
  for f in fl:
   sv=f[sites];p0=f[Pr];ran=np.array([p0[jj] for jj in range(71)])[:,None];isP=(sv>0).astype(int);oldY=A@isP
   req=(-4*sv-2)-A@sv
   for j,h in enumerate(us):
    xtip=xt[j];wk=np.array([(xtip in yy) for yy in xx],np.int8)[None,:];w=ran*wk;z=(ran>0)*wk
    if side:w=w[rr[None,:],cc[:,None]];z=z[rr[None,:],cc[:,None]]
    eq.append((w,req[h]))
    if sv[h]:
     pn=2 if sv[h]<0 else int(xtip in (cs[k][0],98));eq.append((z,pn-oldY[h]))
    else:ub.append((z,2-oldY[h]))
  return eq,ub
 def sig(side,k):
  v=cs[k][-1]; s0=full[side][0];z=v[s0] if not side else v[s0][to]
  vv=v[full[side][1]]
  return z,(vv[:,None] if not side else vv[rr][None,:])
 def price0(A0,K):
  ii,jj=np.nonzero(A0)
  sites,Pr,xx,U,E,A=b0;u=np.array([sites.index(z)for z in (0,2,*H)])
  pos=np.zeros((71,14),np.int8)
  for j,pi in enumerate(Pr):pos[j,list(vd[pi])]=1
  op=np.array([[z in y for z in (0,2,*H)] for y in xx],np.int8);cap=2-A-A@A;np.fill_diagonal(cap,14-np.diag(A@A))
  eq=[(ii==i)for i in range(71)]+[(jj==j)for j in range(71)];be=[1]*142;ub=[];bu=[]
  for i in range(14):
   for j in range(14):
    hh1=pos[ii,i]*op[jj,j]
    if hh1.any()or cap[i,u[j]]:eq.append(hh1);be.append(cap[i,u[j]])
  for side,k in K:
   eq0,ub0=eqdata(side,k)
   for w,q in eq0:eq.append(w[ii,jj]);be.append(q)
   for w,q in ub0:ub.append(w[ii,jj]);bu.append(q)
  # Original f dot h bounds and reflected ones; two main stars' arrays aligned.
  # Fields on opposite roles of this signed physical Q share its exact four sites.
  for (a,i),(b,j)in C(K,2):
   if a==b: continue
   fi=cs[i][-1];fj=cs[j][-1]
   ff=[fi,D[14]+D[cs[i][0]]-fi];gg=[fj,D[14]+D[cs[j][0]]-fj]
   for k in (0,1):
    for l in (0,1):
     f,g=ff[k],gg[l];fS=f[b0[0]];gS=g[b1[0]][to]
     ws=f[b0[1]][ii].astype(np.int32)*g[b1[1]][rr[jj]]
     off=int(fS.astype(np.int32)@gS)
     # both distinct 121 -> norm distance>=20 on no018
     ub.append(ws);bu.append(11-off)
     # charge2 minimum22 bound; two obvious real positive units may improve (future)
     ub.append(-ws);bu.append(10+off)
  d=linprog(np.zeros(len(ii)),A_eq=csr_matrix(np.array(eq)),b_eq=be,A_ub=csr_matrix(np.array(ub)),b_ub=bu,bounds=(0,1),method='highs',options={'time_limit':3})
  return d.status,len(ii)
 return (hh,jj,b0,b1,rev,rr,cc,to),cm,price0
from scipy.sparse import csr_matrix,vstack,coo_matrix
class SparseRows:
 def __init__(self):self.ir=[];self.ic=[];self.iv=[];self.b=[]
 def add(self,x,val):
  y=len(self.b)
  for j,w in x:
   if w:self.ir.append(y);self.ic.append(j);self.iv.append(w)
  self.b.append(val)
 def mat(self,n):return coo_matrix((self.iv,(self.ir,self.ic)),shape=(len(self.b),n)).tocsr()


def cmapper(cs):
 lookup={c[-1].tobytes():i for i,c in enumerate(cs)};roots=anchor(cs);out=[[]for _ in cs]
 for sw in (0,1):
  for s in permutations(range(2,7)):
   for flips in product((0,1),repeat=5):
    p=[2,3,0,1]if sw else [0,1,2,3]
    for i in range(5):p+=[2*s[i]+flips[i],2*s[i]+1-flips[i]]
    perm=np.array(p+[F(p[a],p[b])for a,b in PF]+[98]);inv=np.argsort(perm)
    for c in roots:
     j=lookup[cs[c][-1][inv].tobytes()];out[j].append((c,perm,inv))
 assert all(out)and sum(map(len,out))==30720
 return lookup,out
def canontuple(H,K,j,lku,mp,cs):
 L=[e for e in H if not {0,2}.intersection(vd[e])];J=[(L[a],L[b])for a,b in M10[j]]
 mi=min(mp[i][0][0]for i in K);best=None
 for u in K:
  for c,g,inv in mp[u]:
   if c!=mi:continue
   K0=tuple(sorted(lku[cs[i][-1][g].tobytes()]for i in K))
   H0=tuple(sorted(int(inv[e])for e in H));L0=[e for e in H0 if not {0,2}.intersection(vd[e])]
   J0=tuple(sorted(tuple(sorted((L0.index(inv[a]),L0.index(inv[b]))))for a,b in J));j0=M10.index(J0)
   row=(H0,K0,j0)
   if best is None or row<best:best=row
 return best

def price(H,BB,cs,K,V):
 sites,Pr,xx,U,E,A=BB;ii,jj=np.nonzero(V);nr=len(ii);g={z:j for j,z in enumerate(sites)};xt=[0,2,*H];us=np.array([g[z]for z in xt])
 y=np.zeros((len(Pr),14),int)
 for i,z in enumerate(Pr):y[i,list(vd[z])]=1
 z=np.array([[t in pair for t in xt]for pair in xx],int)
 eq=[(ii==i)for i in range(71)]+[(jj==j)for j in range(71)];be=[1]*142;ub=[];bu=[]
 cap=2-A-A@A;np.fill_diagonal(cap,14-np.diag(A@A))
 for u in range(14):
  for j,h in enumerate(us):
   a=(y[ii,u]*z[jj,j]);
   if any(a)or cap[u,h]:eq.append(a);be.append(cap[u,h])
 for k in K:
  v=cs[k][-1];r=D[14]+D[cs[k][0]]-v
  for f in (v,r):
   sv=f[sites];pv=f[Pr];right=(-4*sv-2)-A@sv;nump=A@(sv>0).astype(int)
   for j,h in enumerate(us):
    mask0=z[jj,j]
    eq.append(pv[ii]*mask0);be.append(right[h])
    row=(pv[ii]>0)*mask0
    if sv[h]!=0:
     P=2 if sv[h]<0 else int(sites[h] in (cs[k][0],lead))
     eq.append(row);be.append(P-nump[h])
    else:ub.append(row);bu.append(2-nump[h])
 from scipy.sparse import hstack,vstack
 A0=csr_matrix(np.array(eq,dtype=np.int64));U0=csr_matrix(np.array(ub,dtype=np.int64));A=vstack([A0,-A0,U0],format='csr');B=np.r_[be,-np.asarray(be),bu].astype(np.int64)

 return A,B

from scipy.sparse import block_diag,vstack
def joint(H,K,J,cs,rich=0):
 BB=pstar([cs[k] for k in K],H=H,J=J,build=True);rv=pruneP(BB);assert rv[0]=='open'
 M,b,N,d,L,edges=BB;zb=rv[3];q=(zb<0);vf=(zb>0).astype(int);fq=np.flatnonzero(q);ix={j:i for i,j in enumerate(fq)};M,N=M[:,q],N[:,q];b=b-BB[0]@vf;d=d-BB[2]@vf;nr=len(fq)
 bb,cm,pr=flatds(H,J,cs);B=bb[2];sites,Pr,xx,U,EE,A=B;MC=np.logical_and.reduce([cm(0,k)for k in K]);ii,jj=np.nonzero(MC);uu=U[ii,jj,:]
 if rich:
  Mf,bf,Nf,df=momentlp(H,J,cs,[(0,k) for k in K],MC,matrix=True)
 else:
  ER=SparseRows();IR=SparseRows()
  def ent(v):return zip(np.nonzero(v)[0].tolist(),v[np.nonzero(v)].tolist())
  for i in range(71):ER.add(ent((ii==i).astype(int)),1);ER.add(ent((jj==i).astype(int)),1)
  cap=2-A-A@A;np.fill_diagonal(cap,14-np.diag(A@A))
  for a in range(14):
   for h in [sites.index(y)for y in H]:ER.add(ent(uu[:,a]*uu[:,h]),int(cap[a,h]))
  for k in K:
   for f in (cs[k][-1],D[14]+D[cs[k][0]]-cs[k][-1]):
    w=f[sites];fn=f[Pr][ii];res=-4*w-2-A@w;rp=A@(w>0).astype(int)
    for t in [sites.index(y)for y in (0,2,*H)]:
     ER.add(ent(uu[:,t]*fn),int(res[t]));z=uu[:,t]*(fn>0)
     if w[t]:ER.add(ent(z),(2 if w[t]<0 else int(sites[t] in (98,cs[k][0])))-int(rp[t]))
     else:IR.add(ent(z),2-int(rp[t]))
  Mf,bf,Nf,df=ER.mat(len(ii)),np.array(ER.b),IR.mat(len(ii)),np.array(IR.b)
 combined=SparseRows()
 for t,h in enumerate(H):
  touched=uu[:,sites.index(h)]>0
  for i,p in enumerate(Pr):
   e=edges.get(tuple(sorted((h,p))));v=int(vf[e]) if e is not None else 0;l=[(int(j)+nr,1)for j in np.flatnonzero((ii==i)&touched)]
   if e in ix:l.append((ix[e],-1))
   if l or v:combined.add(l,v)
 Aeq=block_diag([M,Mf],format='csr');Aeq=vstack((Aeq,combined.mat(Aeq.shape[1])),format='csr');bq=np.r_[b,bf,combined.b]
 Uq=block_diag([N,Nf],format='csr');dq=np.r_[d,df];L=Aeq.shape[1]
 Z=np.zeros(L,np.int8)-1
 return (Aeq,bq,Uq,dq,L,None),Z


import json,sys,threading,subprocess,base64,zlib
from pathlib import Path
def unpack(s):return json.loads(zlib.decompress(base64.b64decode(s)))
def rows(P):return [(s,tuple(H),tuple(K),tuple(J))for s,H,K,J in unpack(P)]
def full(cs,Q,rebuild=False):
 STATION=Path(__file__).with_name("station.cjs").read_text()
 A=lifts2(cs)&lifted_geom(cs,rebuild);maps=bmap(cs);W=mkw(cs);stats=Counter();known=set()
 proc=subprocess.Popen(['node','-e',STATION],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 logs=[]
 def collect():
  for l in proc.stdout:
   z=json.loads(l);logs.append(z);print('shape',z[0],z[1],flush=True)
 th=threading.Thread(target=collect);th.start()
 def send(z):print(json.dumps(z,separators=(',',':')),file=proc.stdin)
 send(['init',[[p,Y,yp,mm]for p,Y,yp,mm,f in cs],M10])
 for k,S in enumerate(gshape()):
  stats['shape']+=1
  for H in board(S):
   stats['labelled']+=1
   if H in known:continue
   known.add(H)
   G=[[K,list(bits(J))]for K,J in highK(H,cs,maps,A,W,4)]
   if G:send(['H',k,H,G]);stats['high']+=1
  if k%5==0 or k==160:send(['log',k]);proc.stdin.flush()
 proc.stdin.close();assert proc.wait()==0;th.join()
 assert stats=={'shape':161,'labelled':57019,'high':12554} and len(known)==22302,(stats,len(known))
 assert len(logs)==len(Q['front'])==33 and logs[-1][1:4]==[[815566,26172554,535794,900],5002,14110]
 for z,t in zip(logs,Q['front']):
  assert z[:5]==t[:5] and Counter(rows(z[5]))==Counter(rows(t[5]))
 return [p[5] for p in logs]
def matrix(B,zb):
 M,b,N,d,L,ed=B;lo=(zb>0).astype(int);ix=(zb<0);be=b-M@lo;du=d-N@lo
 A=M[:,ix];F=N[:,ix];return vstack([A,-A,F],format='csr'),np.r_[be,-be,du]
def check(A,b,c):
 A=A.astype(np.int64);b=np.array(b,np.int64);idx=[i for i,w in c]
 assert sorted(set(idx))==idx and all(0<=i<len(b)and 0<w<=1000000000 for i,w in c)
 w=np.zeros(len(b),np.int64);w[idx]=[v for i,v in c]
 # All 64-bit products AND sums are guaranteed safe before use.
 assert int(w.sum())*max(1,int(abs(A.data).max()),int(abs(b).max()))*(1+A.shape[1])<2**63
 v=w@A;gap=int(np.minimum(v,0).sum())-int(w@b);assert gap>0,gap
 return gap
def terminal(cs,packs,Q):
 C0=set()
 for pk in packs:
  for s,H,K,js in rows(pk):
   for j in js:C0.add((H,K,j))
 assert len(C0)==900
 lk,mp=cmapper(cs);covers=sorted({canontuple(H,K,j,lk,mp,cs)for H,K,j in C0});assert len(covers)==166
 D1={(tuple(H),tuple(K),j):c for H,K,j,c in unpack(Q['p1'])};assert len(D1)==103
 L2=unpack(Q['live']);D2={tuple(map(tuple,[H,K]))+(tuple(map(tuple,J)),):i for i,(H,K,J)in enumerate(L2)};assert len(D2)==41
 p2={int(i):unpack(code)for i,code in Q['p2']};p3={i:unpack(res[-1])for i,res in unpack(Q['p3'])}
 assert sorted(p3)==[3,8,11,16,25,39,40]and set(p2)|set(p3)==set(range(41)) and not(set(p2)&set(p3))
 cnt=Counter();gi={}
 for H,K,j in covers:
  L=[e for e in H if not {0,2}.intersection(vd[e])];J=[(L[a],L[b])for a,b in M10[j]]
  B=pstar([cs[k]for k in K],H=H,J=J,build=True);r=pruneP(B);t=r[0]
  if t!='open':cnt[t]+=1;continue
  if (H,K,j)in D1:
   bb=makeS(H,J);M=np.logical_and.reduce([cmat(cs[k],bb)for k in K]);g=check(*price(H,bb,cs,K,M),D1[H,K,j]);t='double-star'
  else:
   i=D2[H,K,tuple(J)]
   if i in p2:g=check(*matrix(B,r[3]),p2[i]);t='far graph'
   else:
    D,z=joint(H,K,J,cs,0);g=check(*matrix(D,z),p3[i]);t='glued'
  cnt[t]+=1;gi[t]=min(gi.get(t,g),g)
 assert cnt=={'codegree':13,'row':7,'edge':2,'double-star':103,'far graph':34,'glued':7},cnt
 print('PASS fixed-role-three, canonical cells',len(covers),dict(cnt),'minimum strict integer gaps',gi,flush=True)
def run(Q):
 cs=gen()
 packs=[x[5]for x in Q['front']] if '--terminal-only'in sys.argv else full(cs,Q,'--rebuild-atlas'in sys.argv)
 terminal(cs,packs,Q)
if __name__=='__main__':
 Q=json.loads(Path(__file__).with_name('receipts.json').read_text());Q['p1']=Path(__file__).with_name('first-prices.b64').read_text().strip();run(Q)
