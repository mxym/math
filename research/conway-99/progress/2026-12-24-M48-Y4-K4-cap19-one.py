"""Conway 99, rank 42 M48/Y4 K=4. Exact two-339-high exclusion.
Zhang, Yongxian. Python 3 standard library only; no floating point, search, or solver in verification.
"""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
from math import gcd
import json,zlib,base64
BANK=json.loads(zlib.decompress(base64.b64decode('eNp1kk0OhCAMhe/Cuia0zmouMLN2aziJ8e5SSn+IEAwtvI9nqV7pl77nuRFsCDJr1FUNe4E50pIVImlbMbRG2uwIdusMPfScsamexW2m55Av9fG8bPtQHF+a27MmFqqgnaNBs1KCRsE1agXSX78Ot9ibVp8P7+11WF9fCDE1INrvHBDq77Qy0S7gV6+lHOFHwaVJuR8pvHPU')))

from itertools import product
from collections import Counter
def makeprof():
 rr=[]
 for a,b,c,d in product(range(3),repeat=4):
  if a+b+c+d!=2:continue
  ot=[0,0,a,18-2*a,6+a];xt=[0,b,4-2*b+c,16+b-2*c,c];single=[d,24-2*d,12+d]
  for o2,o3 in product(range(a+1),range(7)):
   op=[0,0,o2,o3,6-o2-o3]
   if any(x<0 or x>y for x,y in zip(op,ot)):continue
   for x2,x3 in product(range(9),repeat=2):
    xp=[0,b,x2,x3,8-b-x2-x3]
    if any(x<0 or x>y for x,y in zip(xp,xt)):continue
    mass=Counter({(1,3,1):1,(0,0,1):12,(-1,0,0):6})
    for v,nn in enumerate(single):mass[1-v,0,0]+=nn
    for f,t,nn in [(-1,ot,op),(0,xt,xp)]:
     for v,(y,x) in enumerate(zip(t,nn)):
      mass[2-v,-1,f]+=x;mass[3-v,0,f]+=y-x
    mass=Counter({k:v for k,v in mass.items()if v})
    assert sum(mass.values())==99
    if sum(i*i*n for(i,j,k),n in mass.items())!=39:continue
    if sum(i*n for(i,j,k),n in mass.items())!=-33:continue
    if max(i for i,j,k in mass)>1:continue
    if any(i==-2 and j!=-1 for i,j,k in mass):continue
    rr.append((mass,(a,b,c,d,op,xp)))
 return rr
prof=makeprof();print('classes',len(prof),len(set(tuple(sorted(m.items())) for m,q in prof)),flush=True)

from itertools import product,combinations
from collections import Counter
ij=list(combinations(range(4),2))
from functools import cache
@cache
def rawD(a,hi):
 ss=[]
 for S in product(range(4),repeat=4):
  if sum(S)!=3:continue
  b=[8]*4;b[a]=1
  for q in product(range(2),repeat=6):
   if any(not 3<=3-S[j]-S[k]+v<=4 for v,(j,k) in zip(q,ij)if a not in (j,k)):continue
   x=tuple(b[j]-3+S[j]-sum(v for v,kl in zip(q,ij)if j in kl)for j in range(4))
   if min(x)<0:continue
   o=7 if hi==0 else 0
   x0=22-3-o-sum(q)-sum(x)
   if not 0<=x0<=20:continue
   ss.append((S,q,x,x0,o))
 return ss
def weights(pro):
 a,b,c,d,op,xp=pro;ot=[0,0,a,18-2*a,6+a];xt=[0,b,4-2*b+c,16+b-2*c,c]
 def xstats(tt,near):
  m=Counter()
  for i,(n,z) in enumerate(zip(tt,near)):
   if n>z:m[3-i]+=n-z
   if z:m[2-i]+=z
  return m
 return xstats(ot,op),xstats(xt,xp)
def incD(D,rj,oc,xc):
 # Every D has exactly three zero I sites. On each of the other 19 sites all s are -1, except possibly ONE -2 and 0 (not +).
 S,q,x,x0,o=D
 cc=[Counter({-1:y+3,0:6-2*y,1:y})for y in rj]+[xc,oc]
 nums=[*x,x0,o]
 for double in [-1]+[k for k in (4,5)if cc[k][-2] and nums[k]]:
  for zero in ([-1]if double<0 else range(6)):
   a0=tuple(n-int(i==double)-int(i==zero)for i,n in enumerate(nums))
   if any(n<0 or n>c[-1]for n,c in zip(a0,cc))or any(not z[0]for i,z in enumerate(cc)if i==zero):continue
   yield S,q,a0,double,zero

from functools import cache
from collections import defaultdict
def capgroups(pro,rj):
 a,b,c,d,op,xp=pro;ot=[0,0,a,18-2*a,6+a];xt=[0,b,4-2*b+c,16+b-2*c,c]
 cap={}
 for k,(t,n) in enumerate([(xt,xp),(ot,op)]):
  for j,s0 in enumerate(t):
   for near,num in [(0,s0-n[j]),(1,n[j])]:
    if num:cap[4+k,near,3-j-near]=num
 for j,v in enumerate(rj):
  for s0,n in [(-1,3+v),(0,6-2*v),(1,v)]:
   if n:cap[j,0,s0]=n
 return cap
def atom(D,rj,cap):
 S,q,x,x0,o=D
 # h0 case only: no X0, exactly four p neighbors from O.
 nums={(i,0):k for i,k in enumerate(x)}|{(5,0):3,(5,1):4}
 doubles=[k for k in nums if cap.get((*k,-2),0)>0 and nums[k]]
 for dob in [None]+doubles:
  for ze in ([None]if dob is None else [k for k in nums if cap.get((*k,0),0)and nums[k]]):
   mv=Counter({(*k,-1):n for k,n in nums.items()})
   if dob is not None:mv[(*dob,-2)]+=1;mv[(*dob,-1)]-=1;mv[(*ze,0)]+=1;mv[(*ze,-1)]-=1
   if any(n<0 or n>cap.get(k,0)for k,n in mv.items()):continue
   yield S,q,{k:v for k,v in mv.items()if v}
def join(D,E,cap,a,b):
 S,q,x=D;T,r,y=E
 qe=[v*w for v,w in zip(q,r)]
 # Same a forces S_a collision 3 I. Use exact fixed contribution for all single colors.
 isz=sum(min(v,w) for v,w in zip(S,T));assert isz==(3 if a==b else 0)
 bygrp=[]
 for g in [0,1,2,3,5]:
  lo=hi=0
  for k,n in cap.items():
   if k[0]!=g:continue
   lo+=max(0,x.get(k,0)+y.get(k,0)-n);hi+=min(x.get(k,0),y.get(k,0))
  if g<4 and g not in (a,b):
   fixed=isz+sum(v for v,pair in zip(qe,ij)if g in pair)
   lo=max(lo,3-fixed);hi=min(hi,4-fixed)
  bygrp.append(range(lo,hi+1))
 for o in product(*bygrp):
  if isz+sum(qe)+sum(o)==8:yield o

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def matv(M,y):return tuple(dot(r,y)for r in M)
def quad(M,y):return dot(y,matv(M,y))
def rprice(M,y):return quad(M,y)+dot(M[0],y)
@cache
def psd(rows):
 B=[list(row)for row in rows]
 while B:
  n=len(B)
  if any(B[i][i]<0 or B[i][i]==0 and any(B[i])for i in range(n)):return False
  ix=next((i for i in range(n)if B[i][i]),None)
  if ix is None:return True
  a=B[ix][ix];t=[i for i in range(n)if i!=ix]
  B=[[a*B[i][j]-B[i][ix]*B[j][ix]for j in t]for i in t]
  de=gcd(*(x for row in B for x in row))if B else 1
  if de>1:B=[[x//de for x in row]for row in B]
 return True
def grams(D,E,ix,unit,delta):
 q0=[u*v for u,v in zip(D[1],E[1])]
 tv=[ix[j]+sum(x for x,kl in zip(q0,ij)if j in kl)for j in (2,3)]
 q=5+sum(tv);k=q-6
 ch=(-9,3,1,1,1,2,2,2,2,2,2,13-q)
 M=[[0]*12 for _ in ch];M[0]=[-11*x for x in ch]
 M[1][1:]=[39,13,13,-1,5,5,5,5,19,19,q-13-7*delta]
 M[2][2:]=[37,9,2,-10,-10,-10,-10,4,4,19-2*q]
 M[3][3:]=[23,2,-3,-3,-3,-3,4,4,2*(13-q)-7]
 M[4][4:]=[23,4,4,-3,-3,-3,-3,2*(13-q)+7]
 T=[[8 if i!=j else 22 for j in range(6)]for i in range(6)]
 T[0][4]=T[4][0]=T[1][5]=T[5][1]=1
 for i in range(6):
  for j in range(i,6):M[5+i][5+j]=T[i][j]
 sz=[(3 if i<2 else 6)+(ix[i]if i>=2 else 0)+sum(z for z,kl in zip(q0,ij)if i in kl and (2 in kl or 3 in kl))for i in range(4)]+[3+k,3+k]
 for j in range(6):
  bprime=-66+2*sum(T[j][h] for h in (2,3,4,5))+4*q-7*sz[j]
  M[5+j][11]=(8 if j<4 else 15)-bprime
 M[11][11]=2*q*q-59*q+443-14*delta
 H=tuple(tuple(M[min(i,j)][max(i,j)]for j in range(12))for i in range(12))
 pts=[(1,1,1,3,0,-1,-1,-1,-1,0,0,-1),(1,-1,0,0,3,0,0,-1,-1,-1,-1,1)]
 for j in (0,1):pts +=[(1,0,1,0,0,*[-int(i!=j)for i in range(4)],-int(j==0),-int(j==1),0)]*3
 return ch,H,pts

def resrows(D,E,ix,cap,pro,nd):
 ch,H,peg=grams(D,E,ix,True,0);q=13-int(ch[-1]);k=q-6;rows=[tuple(r)for r in peg]
 # X_j singletons in union of D,E. Their d_R=0. Every shared singleton in u,v is s-negative, since delta=0.
 for jj in range(4):
  for sv in (-1,0):
   key=(jj,0,sv);cc=ix[jj] if sv==-1 else 0
   for m,n,r in [(1,0,D[2].get(key,0)-cc),(0,1,E[2].get(key,0)-cc),(1,1,cc)]:
    if r<=0:continue
    isin=int(jj>=2 and m*n)
    vv=-2*(int(jj<2)-m-n)-3*isin-(1-sv)*int(jj>=2)
    rows+=[(1,sv,0,0,0,*[-int(j==jj)for j in range(4)],-m,-n,vv)]*r
 # X_ij except p'=23 and possible uncovered 01; latter may neighbor p'.
 xleft=None
 for h,pair in enumerate(ij):
  if pair==(2,3):continue
  m,n=D[1][h],E[1][h];isin=int((2 in pair or 3 in pair)and m*n)
  vv=-2*(int(0 in pair)+int(1 in pair)-m-n)-3*isin
  xt=(1,-1,0,0,0,*[-int(j in pair)for j in range(4)],-m,-n,vv)
  if m or n:rows.append(xt)
  else:
   assert pair==(0,1)
   xleft=xt
 # Six S2/S3 neighbor totals. Each of ix[j] common negative X_j singletons has two of three S_j neighbors.
 al=[]
 for j in [2,3]:
  opts=[]
  for ds in combinations_with_replacement(range(ix[j]+1),3):
   if sum(ds)!=2*ix[j]:continue
   if any(ix[j]-d>2 for d in ds):continue # any S_j pair has at most two common neighbors
   opts.append([(1,0,1,0,0,*[-int(z!=j) for z in range(4)],0,0,d-1) for d in ds])
  al.append(opts)
 # Common O points: disjoint from S0,S1, so v=4-d_I=1+s+[near].
 ko=[k for k in cap if k[0]==5]
 vmin=[max(0,D[2].get(k,0)+E[2].get(k,0)-cap[k])for k in ko]
 vmax=[min(D[2].get(k,0),E[2].get(k,0))for k in ko];oalts=[]
 for cnt in product(*(range(v,w+1)for v,w in zip(vmin,vmax))):
  if sum(cnt)!=ix[-1]:continue
  oalt=[]
  for nr,(_,pn,sv) in zip(cnt,ko):oalt += [(1,sv,-1,-pn,0,0,0,0,0,-1,-1,1+sv+pn)]*nr
  oalts.append(oalt)
 for A,B,O in product(*al,oalts):
  rr=rows+A+B+O
  for cl in ([()] if xleft is None else [(e,d)for e in range(2)for d in range(e,ix[2]+ix[3]+e+1)]):
   rrr=rr
   if cl:
    e,d=cl;l=list(xleft);l[4]=-e;l[-1]+=d;rrr=rr+[tuple(l)]
   yield rrr

@cache
def class0(unit,H,pts,ch):
 if any(quad(H,g)<0 for g in BANK['G']):return 'nonPSD'
 for h in BANK['H']:
  if dot(ch,h)==2 and quad(H,h)==22:
   if max(dot(w,h)for w in pts)>0 or (not unit and dot(H[1],h)==-2):return 'impossible22'
 return 'retained'
@cache
def out(x):return tuple(tuple(a*b for b in x)for a in x)
def residual(H,rows):
 co=Counter(rows);parts=[(out(r),m)for r,m in co.items()]
 return tuple(tuple(H[i][j]-sum(m*rr[i][j] for rr,m in parts)for j in range(12))for i in range(12))
def verify():
 old={};mats=set();cnt=Counter();countR=Counter();ds=Counter();pcount=Counter();prrange=[]
 for m,pro in prof:
  for rj in product(range(3),repeat=4):
   if sum(rj)!=pro[3]:continue
   cap=capgroups(pro,rj);unit=not any(k[2]==-2 for k in cap)
   M={a:[obj for v in rawD(a,0)for obj in atom(v,rj,cap)]for a in (0,1)}
   for D in M[0]:
    for b in (0,1):
     for E in M[b]:
      for ix in join(D,E,cap,0,b):
       assert b==1
       maxd=int(not unit and any(D[2].get((i,0,0))and E[2].get((i,0,0))and ix[i]for i in (2,3)))
       for delta in range(1+maxd):
        ch,H,pts=grams(D,E,ix,unit,delta);ky=unit,H
        ty=old[ky]=class0(unit,H,tuple(pts),tuple(ch));cnt[unit]+=1
        if ty!='retained':continue
        assert delta==0 and ch[-1]==2 and ix[-1]==3
        for coords in resrows(D,E,ix,cap,pro,0):
         R=residual(H,coords);countR[unit]+=1
         if R in mats:continue
         mats.add(R);ps=psd(R);ds[ps]+=1
         debit=rprice(R,BANK['R'][0]);prrange.append(debit)
         assert debit<0
 print('35 physical parameter choices; 27 signed histograms.')
 print('Initial ticket occurrences, unit/nonunit:',cnt[True],cnt[False])
 print('Distinct (phase,Gram) and statuses:',len(old),dict(Counter(old.values())))
 print('Remaining anchored completions, unit/nonunit:',countR[True],countR[False])
 print('Distinct residual Grams; exact nonPSD, PSD:',len(mats),ds[False],ds[True])
 print('Exact residual sum of y(y+1), min/max:',min(prrange),max(prrange))
 assert (len(old),Counter(old.values()))==(29,Counter({'nonPSD':17,'impossible22':6,'retained':6}))
 assert (cnt[True],cnt[False],countR[True],countR[False],len(mats),ds[False],ds[True])==(121,1400,88,3256,1216,1175,41)
if __name__=='__main__':verify()
