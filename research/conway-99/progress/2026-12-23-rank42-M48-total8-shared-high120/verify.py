import base64,zlib,itertools,json,sys,hashlib,runpy
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import numpy as np
if len(sys.argv)!=5:raise SystemExit("python verify.py verify-base.py rank42-one-fano-rich.tar.gz ordinary.log census.py")
src=sys.argv.pop(1);assert hashlib.sha256(Path(src).read_bytes()).hexdigest()=='7ede32b76a818b10936fa2552cecac0e58692a1ea99dbd723576ad5cabb7a17b'
v=runpy.run_path(src);free=v['srcf'];G=v['G'];D=[];V=[]
for r in v['Mat']:
 den=lcm(*(F(x).denominator for x in r));D.append(den);V.append([(j,int(x*den))for j,x in enumerate(r)if x])
from fractions import Fraction as F
print('DIMS',len(D),len(free),flush=True)
price={j:int(24*F(q))for j,q in [(19, '9/8'), (56, '3/4'), (61, '3/4'), (81, '1/4'), (86, '1/4'), (131, '5/6'), (314, '7/12'), (465, '1/4'), (466, '1/12'), (467, '1/4'), (468, '1/12'), (470, '1/4'), (472, '1/12'), (473, '1/12'), (475, '1/12'), (476, '1/12'), (478, '1/24'), (480, '1/24'), (481, '1/4'), (482, '1/12'), (661, '1/24'), (663, '1/24'), (664, '1'), (665, '7/12'), (666, '1'), (667, '7/12'), (669, '1/3'), (671, '1/3'), (673, '11/24')]}
P=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)];I=range(8)

from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack
from collections import Counter
from fractions import Fraction as Q

from collections import Counter
from math import lcm
import itertools
# fixed indexing exactly the direct sparse matrix order (entry storage order comes from the exact reconstructed RREF)
EA=[];UA=[];I=range(8);DD=(-1,6,13);Fh=G[1,23,0,0];J=list(itertools.product(I,repeat=2))
for i in I:
 for j in I:
  for dd,ix in G[3,35,*P[(j-i)%8]].items():EA.append(('m',i,j,dd,ix))
 EA.append(('h',i,Fh[13]))
 for ix in range(len(D)):UA.append(('p',i,ix))
EA+=[('v',i,dd,Fh[dd])for i in I for dd in Fh]
UA+=[('b',i,j,dd,ix)for i,j in J for dd,ix in G[2,32,*P[(j-i)%8]].items()]
XX=np.array([x for x in itertools.product(DD,repeat=8)if sum(x[::2])==sum(x[1::2])]);HS=(XX==13);WDS=np.arange(450,651);IK=np.arange(8)
def loadcert(pk):
 cert=json.loads(zlib.decompress(base64.b64decode(pk)));le=[];sc=[]
 for group in cert:
  L=[(j,F(v,10**18).limit_denominator(100000))for j,v in group];le.append(L);sc.extend(b.denominator for j,b in L)
 den=lcm(*sc);E0={i:int(x*den)for i,x in le[0]};U0={i:int(x*den)for i,x in le[1]};assert min(U0.values(),default=0)>=0
 ff=[Counter()for i in I];mc=[];hc=np.zeros(8,int);xv=np.zeros(len(XX),dtype=np.int64);wv={}
 for b,l,book,sg in [(E0,EA,'E',1),(U0,UA,'U',-1)]:
  for j,wt in b.items():
   tag,i,*nums=l[j];slot=nums[-1];ff[i][slot]+=wt*sg
   if tag=='m':jj,dd,ix=nums;mc.append((i,jj,dd,wt))
   elif tag=='h':hc[i]+=wt
   elif tag=='v':dd,ix=nums;xv[XX[:,i]==dd]-=wt
   elif tag=='b':jj,dd,ix=nums;wv[i,jj,dd]=wt
 Z0=[Counter()for _ in I]
 for i,b in enumerate(ff):
  for slot,w in b.items():
   for jj,x in V[slot]:Z0[i][jj]+=F(x*w,D[slot])
 f=len(free);good=all(z[f+1]==0 and all(v>=0 for j,v in z.items()if j<f)for z in Z0);wcoef=sum(z[f]for z in Z0);const=sum(z[f+2]for z in Z0)
 return good,wcoef,const,hc,mc,xv,wv
def pmat(N,M,certs):
 Xsel=np.ones(len(XX),bool)
 for i,j in J:
  ds=list(G[2,32,*P[(j-i)%8]])
  Xsel&=(~HS[:,j])|np.isin(M[i][j]-XX[:,i],ds)
 for k,(ok,wcoef,const,hc,mc,v,ws)in enumerate(certs):
  if not ok:continue
  fee=const-sum(hc*N)-sum(wt for i,j,dd,wt in mc if M[i][j]==dd)
  if fee+min(99*wcoef,735*wcoef)<=0:continue
  vv=v.copy()
  for (i,j,dd),wt in ws.items():vv+=wt*(HS[:,j]&(M[i][j]-XX[:,i]==dd))
  if not np.any(vv[Xsel]<0):return k
 return -1

from itertools import product,combinations
P=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)]
T={(a,b):list(v)for a,b,v in [[0,1,[[4,0,2],[11,1,0],[18,0,0]]],[0,6,[[4,0,2],[11,1,0],[18,0,0]]],[1,0,[[35,0,0]]],[2,2,[[3,24,0],[10,14,0],[17,6,0],[24,0,0]]],[2,5,[[3,24,0],[10,14,0],[17,6,0],[24,0,0]]],[5,2,[[5,0,0],[12,8,0],[19,18,0]]],[5,5,[[5,0,0],[12,8,0],[19,18,0]]],[6,0,[[1,0,2],[8,11,0],[15,20,0],[22,27,0]]]]};out=[];sr=list(range(8))
def range0(w):return sorted(range(8),key=lambda i: (w[i],i))
for i in sr:
 def norm(p):x,y=P[i];a,b=p;return (a*x+b*y)%7,(-a*y+b*x)%7
 orders=[T[norm(p)]for p in P]
 rows=[]
 for zz in product(*orders):
  ds,fee,ic=zip(*zz)
  if sum(d*(1 if not(j%2)else -1)for j,d in enumerate(ds)):continue
  rows.append((ds,sum(fee),ic))
 out.append(rows)
assert {len(z)for z in out}=={510}
def joint(N,threshold):
 global HN;HN=N
 opts={i:[ds for ds,fee,c in out[i] if fee+sum(x*y for x,y in zip(c,N))<=442-24*N[i]]for i in sr}
 if not all(opts.values()):return
 def sel(opts,R):
  if not opts:
   M=tuple(R[i] for i in sr)
   if any(M[i][j]+M[j][k]-M[i][k]>35 for i in sr for j in sr for k in sr if len({i,j,k})==3):return
   for i,j,k in combinations(sr,3):
    for x,y,z in [(i,j,k),(i,k,j),(j,i,k)]:
     if M[x][y]+M[y][z]-M[x][z]==35:
      p=((P[x][0]-P[y][0]+P[z][0])%7,(P[x][1]-P[y][1]+P[z][1])%7)
      if p not in P:return
      l=P.index(p)
      if any(M[x][c]-M[y][c]+M[z][c]!=M[l][c]for c in sr):return
   from fractions import Fraction as F
   G=[[F(9*v-99)for v in r]for r in M]
   for i in sr:
    if G[i][i]<0 or G[i][i]==0 and any(G[i][i:]):return
    if G[i][i]:
     for j in range(i+1,8):
      x=G[j][i]/G[i][i];G[j]=[a-x*b for a,b in zip(G[j],G[i])]
   key=min(tuple(HN[p]for p in pi)+tuple(M[p][q]for p in pi for q in pi)for pi in dihs)
   if key in seen:return
   seen.add(key);k=pmat(np.array(HN),M,certs);hist[k]+=1
   if k<0:surv.append([HN,M])
   return
  i=min(opts,key=lambda i:len(opts[i]))
  for ds in opts[i]:
   new={j:[z for z in L if z[i]==ds[j]]for j,L in opts.items()if j!=i}
   if any(not v for v in new.values()):continue
   rr=sel(new,{**R,i:ds})
   if rr:return rr
  return
 return sel(opts,{})
def comps(m,k):
 if k<=1:yield (m,);return
 for j in range(m+1):
  for v in comps(m-j,k-1):yield (j,*v)
checked=[]
certs=[loadcert(pk)for pk in ["eNp1kMsNxDAIRFuhAFYymF9qQe6/jbWdwyobc0FonpgZkZmmCB8n4dDflIGQ5gh/ekhscs2bM3JBeOpql22ilZ37smvPEn0fUW/Tj/neaToQ7T3oXVvaQswdoSBSEi2J1UF+RIslk73D7r+6RNVwomPFMb5RNFk/","eNp1jt0NwCAIBldhAJqARcBZSPdfo/68aKvm3i4fXkSYIVy30YzQgxCcmzKhGZWhCkIqupC1KyUEFl9IPpSeV3ZcOdcM/jzqHYnrxX98U5FdBWGbb9lttxvKz6psf3teyShEbg==","eNp1jskRACEIBFMhAKwSBNFYqM0/jfV4efWTKWba3QsC5RWWD8ErQkkLxP1O2j424vggQwiPqLUFtoU66pgeO8wIujGDhLBVWR5BMwt3Z2krNE1UT5Vc5qLemnvkieTQkVEoVh8+JvSOOF63vh9xa1Ud","eNp1jsENACEIBFuhAC4BRNRaiP23ceJL75TsbzK7uHtFkGZbsnUEbwisdYvUAJxvCtvVGW1PUVpjGkRG28Ofo4lYwkqF1ihNSwThTwJ5YkU4bhWN34+FA9kdleNYfwG/gEKj","eNp1jskNADEIxFqhAFYCQg5qQem/jc3xyuWvBWN3l4jwSV5JFcFzQeAN0m4KtZuHkvOdyTCKUMICT9EK4sYUCeFaZk1wWpExb/kxwhRa2FUJ022nKw9U7KjTMRUk6qMvq9Fb8XWt/mCKU8M=","eNp1kNsJxCAQRVtJAS7M+1GLpP82dqIJuyQR/LhwPOMde+9sbftIcpCjwRlob1vnaBumK0OYnEFikGxbhpsKE8xAcgDRlSK2UBTr/d/tEWQQZHg4EZOUdOt8Ob50YuUoVwUSS2QNmMFpolroY+gUnAojCIx5hGUhsah5wgwx5hGVdBtnsB+o17181JjfXTnfvEIuCmuEK6THYuzwf+RC8mxPJ9K3xfb9C4fodNw="]]
dihs=[[((j+si*i)%8)for i in sr]for j in sr for si in(-1,1)]
for deficit,need in [(4,3),(5,6),(6,43),(7,123)]:
 seen=set();hist=Counter();surv=[]
 ne=0
 for z in comps(deficit,8):
  if z!=min(tuple(z[(i+s*j)%8]for j in sr)for i in sr for s in(-1,1)):continue
  N=tuple(17-i for i in z);ne+=1;m=joint(N,deficit)
  if m:
   print('SURV',sum(N)-8,N,m,flush=True);quit()
 print('LEVEL',128-deficit,ne,len(seen),sorted(hist.items()),flush=True);assert not surv and len(seen)==need;checked.append(ne)

