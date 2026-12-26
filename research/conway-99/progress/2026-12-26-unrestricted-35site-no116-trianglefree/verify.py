from pathlib import Path
import json,sys,itertools
from math import comb
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
import numpy as np
six=Path(sys.argv[1])/'verify.py';old=Path(sys.argv[2])/'verify.py'
hhsrc=old.read_text().rsplit("if __name__=='__main__':",1)[0];ss=six.read_text().rsplit("if __name__=='__main__':",1)[0];base={};exec(hhsrc,base);wbase={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [116]:'),wbase)
mo=[(e,0,m,c)for e,m,c,_ in wbase['both'](35,7,0,64)if wbase['walkcut'](35,7,e,0,m,c)];st,Mix=base['apply'](mo,base['wipt']());assert [len(mo),st['short_hist'],st['walk_hist'],st['edge_mix'],len(Mix)]==[205,113,52,20,14];print('unrestricted mother and true two-shore/degree-mixing rows:',205,113,52,20,14,flush=True)
z={};exec(hhsrc.replace('lb_cut(35,e,U,dS)','lb_cut(34,e,U,dS)'),z);wr={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [109,110,111,112,113]:'),wr)
rr=set((e,M,c)for e,M,c,_ in wr['both'](34,6,0,64)if wr['walkcut'](34,6,e,0,M,c));assert len(rr)==3358
@cache
def sure(e,M,c,h):
 if (e,M,c)not in rr:return False
 lo,hi=z['cutbound'](e,0,M,c,h);return lo<=hi and bool(z['parity'](e,0,M,c,h))


def subpop(row):
 e,t,M,c,h,p=row;d,ns,G,w,L,H,bd=p;R=(M-2*e)//2-4*c;parts=[]
 for i,di in enumerate(d):
  yy=[]
  for a in itertools.product(*[range(min(di,ns[j]-(i==j),(1+(j==i))*G[i][j])+1)for j in range(len(d))]):
   if sum(a)!=di:continue
   F=sum(x*j for x,j in zip(a,d));dp=tuple((h[j]if j<len(h) else 0)-(j==di)-sum(x for x,dd in zip(a,d)if dd==j)+sum(x for x,dd in zip(a,d)if dd==j+1)for j in range(8));assert min(dp)>=0 and sum(dp)==34
   for rc in range(0,min(comb(di,2),R)+1):
    cc=comb(di,2)-rc;re=F-di-2*cc
    if re<0 or cc+re>34-di or not sure(e-di,M-di*di-2*F+di,c-cc,dp):continue
    yy.append([i,a,F,rc,re,cc])
  parts.append(yy)
 return parts


from functools import cache
from itertools import combinations_with_replacement
import numpy as np
@cache
def part(n,a,b,S):return tuple(t for t in combinations_with_replacement(range(a,b+1),n)if sum(t)<=S)
@cache
def graphical(q):
 q=sorted(q,reverse=True);return sum(q)%2==0 and all(sum(q[:k])<=k*(k-1)+sum(min(k,v)for v in q[k:]) for k in range(1,len(q)+1))
def makeg(Q):
 D,t,M,c,h,P=Q;ds,ns,G,w,V,W,bd=P;e=D;R=(M-2*e)//2-4*c;tv=sum(abs(ds[i]-ds[j])*G[i][j]for i in range(len(ds))for j in range(i));S0=2*R-tv;I=range(len(ds));cols=[];Mdir={(i,j,k):0 for i in I for j in I for k in range(min(ds[i],ds[j]))};mkeys=list(Mdir);Kidx={q:j for j,q in enumerate(mkeys)}
 for s in subpop(Q):
  for i,A,F,rc,re,cc in s:
   dd=ds[i];bas=[max(0,dd-dj)for dj in ds];target=2*rc-sum(b*a for b,a in zip(bas,A));
   if target<0 or target>S0:continue
   choices=[part(n,x,min(dd-1,rc,x+target),2*rc) for n,x in zip(A,bas)]
   for jv in itertools.product(*choices):
    ks=tuple(k for v in jv for k in v)
    if sum(ks)!=2*rc or not graphical(tuple(sorted(ks))):continue
    zz=[0]*len(mkeys)
    for j,v in enumerate(jv):
     for k in v:zz[Kidx[i,j,dd-1-k]]+=1
    cols.append((i,F,rc,re,tuple(zz)))
 if len({x[0]for x in cols})!=len(ds):return None,cols
 K=np.array([x[0]for x in cols]);F=np.array([x[1]for x in cols]);RC=np.array([x[2]for x in cols]);Z=np.array([x[4]for x in cols]).T;A=[];B=[];U=[];C=[]
 for i in I:
  A.append(K==i);B.append(ns[i]);
  for j in I:
   IJ=[Kidx[i,j,k]for k in range(min(ds[i],ds[j]))];A.append(Z[IJ].sum(0));B.append((1+(i==j))*G[i][j]);
   if i<j:
    for k in range(min(ds[i],ds[j])):A.append(Z[Kidx[i,j,k]]-Z[Kidx[j,i,k]]);B.append(0)
 A.append(RC);B.append(R);U.extend([F*F,-F*F]);C.extend([W,-V]);return (np.array(A),np.array(B),np.array(U),np.array(C)),cols


prices={"5":[[0,1000000],[1,-1000000],[2,-1000000],[3,-1000000],[4,-1000000],[5,-1000000],[6,-1000000],[7,-1000000],[8,1000000],[9,-1000000],[10,-1000000],[11,-1000000],[12,-1000000],[13,-383673],[14,1000000],[15,-1000000],[16,546370],[17,1000000],[18,-1000000],[19,-1000000],[20,-1000000],[21,-1000000],[22,-1000000],[23,-190407],[24,1000000],[25,-996751],[26,-10273],[27,1000000],[28,1000000],[29,3332]],"6":[[0,1000000],[1,-1000000],[2,-1000000],[3,-1000000],[4,-1000000],[5,-1000000],[6,-1000000],[7,-1000000],[8,1000000],[9,-1000000],[10,-1000000],[11,1000000],[12,1000000],[13,-383673],[14,1000000],[15,-1000000],[16,549702],[17,1000000],[18,-1000000],[19,-1000000],[20,-1000000],[21,1000000],[22,-210398],[23,-193739],[24,1000000],[25,36568],[26,503054],[27,1000000],[28,-33319],[29,3332]],"7":[[0,-104],[1,-100],[2,-100],[3,-100],[4,-100],[5,-100],[6,-100],[7,-100],[8,67],[9,-100],[10,-100],[11,-100],[12,-100],[13,100],[14,96],[15,100],[16,-17],[17,48],[18,-100],[19,-100],[20,-100],[21,-100],[22,-100],[23,-64],[24,-104],[25,14],[26,-100],[27,14],[28,100]],"8":[[0,1000000],[1,-1000000],[2,-1000000],[3,-1000000],[4,-1000000],[5,-1000000],[6,-1000000],[7,-1000000],[8,1000000],[9,-1000000],[10,-1000000],[11,-1000000],[12,-1000000],[13,-383673],[14,-1000000],[15,-1000000],[16,883035],[17,1000000],[18,-1000000],[19,-1000000],[20,-1000000],[21,-1000000],[22,-1000000],[23,139595],[24,1000000],[25,-996751],[26,319728],[27,1000000],[28,1000000],[29,3332]],"9":[[0,1000000],[1,176177],[2,-1000000],[3,-1000000],[4,-1000000],[5,-1000000],[6,-1000000],[7,-1000000],[8,1000000],[9,-1000000],[10,-1000000],[11,-1000000],[12,-1000000],[13,-386922],[14,1000000],[15,-1000000],[16,546370],[17,1000000],[18,-1000000],[19,-1000000],[20,-1000000],[21,-1000000],[22,-1000000],[23,-190407],[24,1000000],[25,-1000000],[26,-10273],[27,1000000],[28,1000000],[29,3332]],"10":0,"11":0,"12":0,"13":0}
zprint=[]
for j,row in enumerate(Mix):
 D,cc=makeg(row);zprint.append(len(cc));
 if j<5:
  assert D is not None and row[-1][0]==[6,7] and row[-1][1]==[13,22] and row[2:4] in ((1546,158),(1546,159),[1546,158],[1546,159]);continue
 cert=prices[str(j)]
 if cert==0:assert D is None;continue
 A,b,U,u=D;Q=np.vstack((A,-U));B=np.r_[b,-u];v=[0]*len(B)
 for i,w in cert:assert 0<=i<len(v)and not v[i];v[i]=w
 assert max(max(map(abs,B)),int(abs(Q).max()))*sum(map(abs,v))<2**62
 v=np.array(v,np.int64);assert min(v[len(b):])>=0 and int(max(v@Q))<=0 and int(v@B)>0
assert zprint==[11,45,11,45,144,15,70,15,17,18,13,66,19,13];print('complete good rows/9 rejected: ',zprint,flush=True)
assert [(q[-1][2][0][1],q[-1][4]-(13*36**2+22*49**2-26*q[-1][2][0][1]),q[-1][5]-(13*36**2+22*49**2-26*q[-1][2][0][1]))for q in Mix[:5]]==[(50,312,326),(48,288,292),(42,220,258),(40,200,226),(38,182,192)]

from functools import cache
from itertools import product
from math import comb
@cache
def hh(n,s,V):
 if not V:return [(0,())] if n==s==0 else []
 x=V[0];w=[]
 for j in range(n+1):
  if j*x>s:break
  for sq,h in hh(n-j,s-j*x,V[1:]):w.append((sq+j*x*x,(j,)+h))
 return w
@cache
def partnum(n,m):
 if n==0:return [()]
 return [(k,)+g for k in range(1,min(m,n)+1)for g in partnum(n-k,k)]
def twin_opts(h):
 Rs=range(7);V=[]
 for r,n in enumerate(h):
  U=[m for m in range(1,r+2)if m*(6-r)<=12-r]
  V.append(partnum(n,max(U)))
 for ch in product(*V):yield sorted([(r,u)for r,c in enumerate(ch)for u in c],key=lambda a:(-a[1],-a[0]))
def quotient(bs):
 # twin class nodes form arbitrary joined graph; weighted max relation = r−m+1 to others, with option independent relation. For every pair joined L cannot put any edges, and additionally all low-degree L rows targeting a twin class <=1.
 n=len(bs);a=[r-m+1 for r,m in bs];E=[[0]*n for i in bs]
 def rec(i):
  while i<n and a[i]==0:i+=1
  if i==n:yield [x[:]for x in E];return
  if a[i]<0:return
  cand=[j for j in range(i+1,n)if a[j]>=bs[i][1]];oo=[0]*(len(cand)+1)
  for l in range(len(cand)-1,-1,-1):oo[l]=oo[l+1]+bs[cand[l]][1]
  def f(k,q):
   if q==0:yield from rec(i+1);return
   if k==len(cand)or oo[k]<q:return
   j=cand[k];yield from f(k+1,q)
   if bs[j][1]<=q:
    E[i][j]=E[j][i]=1;a[j]-=bs[i][1];yield from f(k+1,q-bs[j][1]);a[j]+=bs[i][1];E[i][j]=E[j][i]=0
  yield from f(0,a[i])
 yield from rec(0)
for X,LL,HH in [(50,312,326),(42,220,258)]:
 from collections import Counter
 C=Counter();out=set()
 for z,a in hh(13,X,tuple(range(7))):
  for v,b in hh(22,X,(0,2,4,6)):
   if not LL<=z+v<=HH:continue
   C['hist']+=1
   for bs in twin_opts(a):
    if sum(comb(n,2)for r,n in bs)<b[1]:continue
    C['parts']+=1
    for adj in quotient(bs):
     if any(any(i<j and adj[i][j]and all(adj[i][l]==adj[j][l]for l in range(len(bs)) if l not in(i,j))for j in range(len(bs)))for i in range(len(bs))):continue
     if any(sum(min(n,m)for j,(s,m) in enumerate(bs)if i!=j and not adj[i][j])<n*(6-r)for i,(r,n) in enumerate(bs)):continue
     C['quot']+=1;out.add((a,b,tuple(bs),tuple(tuple(q)for q in adj)))
 assert not out and C['hist']==({50:16,42:759}[X]) and C['parts']=={50:0,42:2}[X];print('saturated X',X,C,flush=True)


for odd in (0,2,4):
 out=[]
 for s,a in hh(13,38,tuple(range(7))):
  for u,b in hh(22,38,tuple(range(8))):
   if sum(b[1::2])==odd and 182<=s+u<=192:out.append((a,b))
 assert len(out)=={0:4,2:9,4:17}[odd]
 if odd==0:assert all(sum(a[:3])<=3 for a,b in out)
 if odd==2:assert all(max(i for i,n in enumerate(b)if n)<=3 and a[1]<=1 for a,b in out)
 if odd==4:assert all(b[3]+b[5]+b[7]<=2 for a,b in out)
print('PASS: two-unit defect odd-high population banks 4,9,17; all ruled out by the real defect-edge geometry in README.')
