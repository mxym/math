"""Exact bucket, angle, and integer-coordinate certificate. Python 3 stdlib."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from math import lcm
from pathlib import Path
import json
g=[3,3,3,4,4,4];p=[k for k,n in enumerate(g)for _ in range(n)];n=len(p);off=[sum(g[:i])for i in range(6)]
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def mat(a,x):return [dot(r,x)for r in a]
def solve(a,b):
 n=len(b);v=[list(map(F,row))+[F(z)]for row,z in zip(a,b)]
 for i in range(n):
  j=next(j for j in range(i,n)if v[j][i]);v[i],v[j]=v[j],v[i];d=v[i][i];v[i]=[q/d for q in v[i]]
  for j in range(n):
   if j!=i and v[j][i]:
    d=v[j][i];v[j]=[x-d*y for x,y in zip(v[j],v[i])]
 return [r[-1]for r in v]
def gram(ed):
 mate=[-1]*n
 for s,e in zip(off,ed):
  for j in range(e):
   a=s+2*j;mate[a]=a+1;mate[a+1]=a
 K=[[21*(i==j)+7*(mate[i]==j)-2*(p[i]==p[j])-F(49,65)for j in range(n)]for i in range(n)]
 return mate,K
# Pi=(3I-A+J/9)/7, after centering D_P,D_H.
corn=[[F(406,9),-F(224,9)],[-F(224,9),F(406,9)]]
cr=[-4+F(24,9),-12+F(24,9)];beta=solve(corn,cr)
LC=(3*12-8+F(144,9))/7-dot(cr,beta)
mu=F(316,65)
assert LC==F(196,65)
def occ(ed):
 mate,K=gram(ed);ub=[2*g[p[i]]+2-7*(mate[i]>=0)for i in range(n)]
 order=sorted(range(n),key=lambda i:ub[i]);seq=[-1]+order[:-1]
 # Leading observation is the total, then 20 individual counts. Last determined.
 aa=[sum(K[i])for i in range(n)];G=[[sum(aa) if u==v==-1 else aa[max(u,v)]if min(u,v)==-1 else K[u][v]for v in seq]for u in seq]
 L=[[F(i==j)for j in range(n)]for i in range(n)];D=[]
 for i in range(n):
  for j in range(i):L[i][j]=(G[i][j]-sum(L[i][k]*L[j][k]*D[k]for k in range(j)))/D[j]
  D.append(G[i][i]-sum(L[i][k]**2*D[k]for k in range(i)));assert D[-1]>0
 pred={}; 
 for i in order:
  loc=i-off[p[i]];e=ed[p[i]]
  if (loc<2*e and loc%2==1) or loc>2*e:pred[i]=i-1
 out=[];h=[0]*n;h[0]=96-21*mu;initial=h[0]**2/D[0];x=[-1]*n
 def dfs(t,st,cost):
  i=order[t]
  if t==n-1:
   last=96-st
   if not(0<=last<=ub[i]):return
   if i in pred and last<x[pred[i]]:return
   x[i]=last;out.append(tuple(x));return
  center=mu+dot(L[t+1][:t+1],h[:t+1]);room=sum(ub[i]for i in order[t+1:])
  for k in range(max(0,96-st-room,x[pred[i]]if i in pred else 0),min(ub[i],96-st)+1):
   val=k-center;c=cost+val*val/D[t+1]
   if c<=LC:
    x[i]=k;h[t+1]=val;dfs(t+1,st+k,c)
 dfs(0,0,initial)
 return out
def main():
 cases=[(0,0,1,0,1,2),(0,1,1,0,1,1),(0,0,1,1,1,1)]
 outs=[occ(ed)for ed in cases];print('full integer leaf vectors by matching:',[(ed,len(o))for ed,o in zip(cases,outs)])
 assert list(map(len,outs))==[0,0,1]
 l=list(outs[-1][0]);ed=cases[-1];mate,K=gram(ed);u=[mu-k for k in l];z=solve(K,u);rr=LC-dot(u,z)
 assert 0<rr<F(9,1000);print('unique leaf vector',l,'residual norm square',rr)
 # For each physical class and each incidence mask, check the original-coordinate price.
 C=json.loads(Path(__file__).with_name('price.json').read_text());pr=list(combinations(range(21),2))
 pair=[[0]*21 for _ in range(21)]
 for (i,j),c in zip(pr,C['pairs'],strict=True):pair[i][j]=pair[j][i]=c
 cats=[(1,1,1,0,14,4),(1,0,0,None,14,20),(0,1,1,1,5,8),(0,1,0,None,6,12),(0,0,0,0,4,10),(0,0,0,None,5,41)]
 maximum=[];lszs=[];bound=rr*F(4,9)
 # Precompute sums for all subsets of either half and the cross edges.
 def parts(V):return [sum(V[i]for i in range(len(V))if j>>i&1)for j in range(1<<len(V))]
 f1=range(10);f2=range(10,21)
 def intra(ix):
  return [sum(pair[ix[a]][ix[b]]for a,b in combinations([h for h in range(len(ix))if j>>h&1],2))for j in range(1<<len(ix))]
 po1,po2=intra(f1),intra(f2);ds1,ds2=parts(C['degSources'][:10]),parts(C['degSources'][10:])
 cc=[[sum(pair[i][j]for i in f1 if left>>i&1)for j in f2]for left in range(1<<10)]
 bins1=[[a for a in range(1<<10)if a.bit_count()==k]for k in range(11)]
 bins2=[[a for a in range(1<<11)if a.bit_count()==k]for k in range(12)]
 for ci,(a,h,isL,fix,nc,mult) in enumerate(cats):
  v=beta[0]*(F(2,9)-a)+beta[1]*(F(2,9)-h)+sum(z)*F(28*a+2*h+15,65)
  # residual at y = C0 - d/7 + sum_{i negative at y} z_i
  C0=(3*isL+F(12,9))/7-v
  den=lcm(7,C0.denominator,*(k.denominator for k in z))
  zi=[int(k*den)for k in z];a1,a2=parts(zi[:10]),parts(zi[10:]);base=int(C0*den)
  vals=[sum(ta*w for ta,w in zip([a,h,int(ci in (0,2,4)),isL],vw))for vw in zip(*C['incidences'])]
  c1,c2=parts(vals[:10]),parts(vals[10:]);mx=None;cnt=0
  for k in range(max(0,nc-11),min(nc,10)+1):
   for i in bins1[k]:
    for j in bins2[nc-k]:
     r0=base+a1[i]+a2[j]
     # The radius is <1/14; at most one integer d allowed. Include every d in 0..12.
     d=(2*7*r0+den)//(2*den) if fix is None else fix
     if not 0<=d<=12:continue
     if (r0-d*(den//7))**2*bound.denominator>den**2*bound.numerator:continue
     cnt+=1
     price=C['types'][ci]+c1[i]+c2[j]+po1[i]+po2[j]+sum(cc[i][b]for b in range(11)if j>>b&1)+d*(ds1[i]+ds2[j]+C['degTypes'][ci])+d*d*C['squared']
     mx=price if mx is None else max(mx,price)
  assert mx is not None;maximum.append(mx);lszs.append(cnt)
 Kborn=[2*g[p[i]]+2-7*(mate[i]>=0)for i in range(n)]
 rhs=dot(C['types'],[q[-1]for q in cats])+sum(dot(v,y)for v,y in zip(C['incidences'],[[16]*n,[8]*n,Kborn,l]))
 rhs+=dot(C['pairs'],[33-(14 if mate[i]==j else 21 if p[i]==p[j] else 19)for i,j in pr])
 rhs+=dot(C['degSources'],[64-4*k for k in l])+dot(C['degTypes'],[0,20,8,20,0,104])+344*C['squared']
 limit=dot(maximum,[q[-1]for q in cats])
 print('per-class masks',lszs,'per-site maxima',maximum,'graph exact price',rhs,'allowed maximum',limit)
 assert rhs>limit and bound<F(1,196)
 print('PASS: three additional actual matching placements impossible; 7 -> 5 -> 2.')
if __name__=='__main__':assert __debug__;main()
