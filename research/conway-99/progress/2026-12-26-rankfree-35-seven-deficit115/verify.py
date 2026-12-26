from pathlib import Path
import sys, json
from functools import cache
from collections import Counter
from math import comb
@cache
def hist(n,e,m,T):
 z=[];dmax=min(14,7+T)
 def rec(i,left,s,s2,sp,v):
  if i==dmax+1:
   if left==s==s2==0:z.append(tuple(v))
   return
  for j in range(left+1):
   ss=s-j*i;ss2=s2-j*i*i;ll=left-j;pp=sp+j*max(0,i-7)
   if pp>3*T or ss<ll*(i+1) or ss>ll*dmax or ss2<ll*(i+1)**2 or ss2>ll*dmax**2 or ss*ss>ll*ss2:continue
   # integer lower/upper hull given degree interval [i+1,dmax]
   if ll:
    q,r=divmod(ss,ll)
    if ss2<(ll-r)*q*q+r*(q+1)**2 or ss2>(dmax+i+1)*ss-ll*(i+1)*dmax:continue
   rec(i+1,ll,ss,ss2,pp,v+[j])
 rec(0,n,2*e,m,0,[]);return z
@cache
def costs(ds,nn):
 # For a group ds, know own counts deg d, other side size nn. c_v interval [d-(n-1),min(nn,d)].
 n=len(ds);bot=[max(0,d-n+1)for d in ds];top=[min(nn,d)for d in ds];r=[d-c for d,c in zip(ds,bot)]
 own0=sum(x*(x-1)//2 for x in r);other0=sum(x*(x-1)//2 for x in bot);cross0=sum(bot)
 own=[own0];other=[other0]
 for s in sorted([d-c-1 for d,lo,hi in zip(ds,bot,top)for c in range(lo,hi)],reverse=True):own.append(own[-1]-s)
 for s in sorted([c for lo,hi in zip(bot,top)for c in range(lo,hi)]):other.append(other[-1]+s)
 return cross0,own,other
def parity(e,t,m,c,hh):
 x=tuple(i for i,k in enumerate(hh) if i%2 for _ in range(k));y=tuple(i for i,k in enumerate(hh) if not(i%2)for _ in range(k))
 sx=sum(x);sy=sum(y);a,b=len(x),len(y);M=(m-2*e-6*t)//2-4*c;assert M>=0
 lo,own,op=costs(x,b);lo2,ow2,op2=costs(y,a)
 good=[]
 for L in range(max(lo,lo2),min(lo+len(own)-1,lo2+len(ow2)-1,2*M)+1):
  if (sx-L)%2:continue
  # two-step capacity on each parity class. Real triangles contribute once per same-shore internal edge.
  tx=max(0,own[L-lo]+op2[L-lo2]-a*(a-1)+sx-L)
  ty=max(0,ow2[L-lo2]+op[L-lo]-b*(b-1)+sy-L)
  if tx+ty>3*t:continue
  # capacity on cross pairs: any internal center w supplies c_w(d_w-c_w). 
  good.append(L)
 return good

def lb_cut(n,e,U,sd):
 D=n*n-9*(2*e-3*n);w=sd-3*U
 assert D>0
 return max(0,-((-((9*w-U*U)*D+(9*w-n*U)**2))//(9*D)))
def cutbound(e,t,m,c,h):
 m0=(m-2*e-6*t)//2-4*c;tot=0
 for d in range(1,len(h)):
  U=sum(h[d:]);dS=sum(i*k for i,k in enumerate(h)if i>=d);q=lb_cut(35,e,U,dS)
  # established parity c_U ≡ dS mod 2.
  tot+=q+((dS-q)%2)
 return tot,2*m0

from functools import cache
def wipt():
 import inspect
 path=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
 s=path[path.index('def walkcut('):path.index('from functools import cache',path.index('def walkcut('))]
 s=s.replace('if lo+(lo-m)%2<=hi:return True','if lo+(lo-m)%2<=hi:yield w,lo+(lo-m)%2,hi-(hi-m)%2').replace('return False','return')
 z={};exec(path,z);exec(s,z);return z['walkcut']

def boundw(e,t,m,c,h,ww):
 lo,bbb=cutbound(e,t,m,c,h);ds=[d for d,n in enumerate(h)if n];s3=sum(d**3*n for d,n in enumerate(h))
 items=[]
 for i,d in enumerate(ds):
  for f in ds[i+1:]:
   cap=min(h[d]*h[f],h[d]*d,h[f]*f);items.extend([f-d]*cap)
 items.sort(reverse=True);bud=bbb;maxsc=0
 for g in items:
  if g>bud:maxsc+=g*bud;break
  maxsc+=g*g;bud-=g
 L=s3-maxsc;H=s3-lo
 return [(w,a,b)for w,a,b in ww if L<=w<=H]

from itertools import combinations,combinations_with_replacement
def enumerate_mix(e,t,m,c,h,ww):
 ds=sorted((i for i,n in enumerate(h)if n),key=lambda i:h[i]);L=len(ds);nr=[h[i]for i in ds];N=35;D=2*((m-2*e-6*t)//2-4*c);A=[[0]*L for i in ds];q=[n*d for n,d in zip(nr,ds)];flt={w:(low,hi)for w,low,hi in ww};W0=sum(n*d**3 for n,d in zip(nr,ds))
 pcs=[(i,j)for i in range(L-1)for j in range(i,L-1)]
 bounds=[]
 for mask in range(1,1<<(L-1)):
  I=[i for i in range(L)if mask>>i&1];J=[i for i in range(L)if i not in I];n=sum(nr[i]for i in I);ss=sum(nr[i]*ds[i]for i in I);vl=lb_cut(35,e,n,ss);bounds.append((I,J,vl+((ss-vl)%2)))
 def rec(ff):
  if ff<len(pcs):
   i,j=pcs[ff];cap=min(nr[i]*nr[j] if i!=j else comb(nr[i],2),q[i]if i!=j else q[i]//2,q[j])
   for a in range(cap+1):
    A[i][j]=A[j][i]=a;q[i]-=a;q[j]-=a
    yield from rec(ff+1)
    q[i]+=a;q[j]+=a
   A[i][j]=A[j][i]=0;return
  j=L-1;degM=q[j]-sum(q[:-1])
  if degM<0 or degM%2 or degM//2>comb(nr[j],2):return
  A[j][j]=degM//2
  for i in range(j):
   if q[i]>nr[i]*nr[j]:return
   A[j][i]=A[i][j]=q[i]
  wl=[(A[a][b],abs(ds[a]-ds[b]))for a,b in combinations(range(L),2)]
  if sum(x*g for x,g in wl)>D:return
  w=W0-sum(x*g*g for x,g in wl)
  if w not in flt:return
  if any(sum(A[i][j]for i in I for j in J)<l for I,J,l in bounds):return
  # Lower/upper of sum F_i^2 attached to each degree group; F_i is adjacent-degree sum.
  lo=hi=0;budget=[]
  for i,d in enumerate(ds):
   qf=sum(A[i][j]*ds[j]*(1+(i==j))for j in range(L));n=nr[i]
   nb=[ds[j]for j in range(L)for k in range(min(nr[j]-int(i==j),A[i][j]*(1+(i==j))))];nb.sort()
   if len(nb)<d:return
   bot=sum(nb[:d]);top=sum(nb[-d:]) if d else 0
   if n*bot>qf or n*top<qf:return
   a,r=divmod(qf,n);lo+=(n-r)*a*a+r*(a+1)**2
   if bot==top:hi+=n*top**2
   else:
    b0,r=divmod(qf-n*bot,top-bot);hi+=b0*top**2+(n-b0-int(r>0))*bot**2+(bot+r)**2*int(r>0)
   budget.append((qf,bot,top))
  low,high=flt[w];low=max(low,lo);high=min(high,hi)
  if low>high:return
  yield [ds,nr,[[int(y)for y in x]for x in A],w,low,high,budget]
 yield from rec(0)

from itertools import product
def fn_floor(n,F,minmax,choices,weight):
 # solve one-dimensional finite sum exactly; n small, F around 40n
 L=[(f, min(oc for x,oc in choices if x==f))for f in sorted(set(x for x,oc in choices))]
 if not L:return None
 fmin=L[0][0]; fmax=L[-1][0];S=F-n*fmin
 if S<0 or S>n*(fmax-fmin):return None
 val=[0]+[10**12]*S; opts=[(f-fmin,f*f+weight*o)for f,o in L]
 for _ in range(n):
  b=[10**12]*(S+1)
  for a,p in opts:
   for i in range(a,S+1):
    if val[i-a]+p<b[i]:b[i]=val[i-a]+p
  val=b
 return val[S]
def oddcut(r):
 e,t,m,c,h,z=r;de,ns,A,w,L,H,bd=z;Nx=len(ns)
 num=(m-2*e-6*t)//2-4*c;TV=sum(A[i][j]*abs(de[i]-de[j])for i in range(Nx)for j in range(i));slack=2*num-TV
 choices=[]
 for i,d in enumerate(de):
  cand=set()
  for qq in product(*[range(min(ns[j]-int(i==j),A[i][j]*(1+(i==j)),d)+1) for j in range(Nx)]):
   if sum(qq)!=d:continue
   F=sum(q*dd for q,dd in zip(qq,de));o=sum(q*max(d-dd,0)for q,dd in zip(qq,de))%2;cand.add((F,o))
  choices.append(cand)
 for ww in [1,2,4,8,16,32,64,128,256]:
  v=[fn_floor(ns[j],bd[j][0],bd[j][1:],choices[j],ww)for j in range(Nx)]
  if None in v or sum(v)>H+ww*slack:return False
 return True

def apply(rows,ww):
 kept=[];stats=Counter();hsTotal=0
 for e,t,M,c in rows:
  stats['mother']+=1;w3=list(ww(35,7,e,t,M,c)); assert w3
  ok=False
  for h in hist(35,e,M,t):
   a,b=cutbound(e,t,M,c,h)
   if a>b or not parity(e,t,M,c,h):continue
   stats['short_hist']+=1;ok=True
   we=boundw(e,t,M,c,h,w3)
   if not we:continue
   stats['walk_hist']+=1
   for pla in enumerate_mix(e,t,M,c,h,we):
    stats['edge_mix']+=1
    row=[e,t,M,c,list(h),pla]
    if oddcut(row):kept.append(row)
  stats['short_moment']+=ok
 return stats,kept
def main():
 raw=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0];ww=wipt();rows=[]
 for t in range(5):
  e=115+t;s=raw.replace('for e in range(n*(27+n)//18+1):',f'for e in [{e}]:');assert raw!=s;z={};exec(s,z)
  for ee,M,c,_ in z['both'](35,7,t,64):
   if z['walkcut'](35,7,ee,t,M,c):rows.append((ee,t,M,c))
 stats,kept=apply(rows,ww)
 print('all rows',stats,'remaining',[(e,t,M,c,z[2])for e,t,M,c,h,z in kept])
 assert stats['mother']==491 and stats['short_hist']==33 and stats['short_moment']==26 and stats['walk_hist']==15 and stats['edge_mix']==24
 assert len(kept)==8 and {(a,b)for a,b,*_ in kept}=={(119,4)}
 print('PASS e-T=115 possible only at 119 edges,4 triangles')
if __name__=='__main__':main()