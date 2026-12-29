from pathlib import Path
from itertools import combinations_with_replacement
from collections import Counter
import argparse,runpy,json
def verify(dat,pp,rays):
 d,z,K,NN,C,types,D,L,den,M,axes,sh,orth,p3=dat;rhs=[];uk={}
 def new(v):rhs.append(v);return len(rhs)-1
 typ={v:new(NN[v]-K[v])for v in types}
 for i,u in enumerate(C):
  uk[u]=[new(14*K[u]),new((-4*z[u]-8)*K[u]),*[new(-4*d[u][j]*K[u])for j in range(5)],*[new(2*K[u]*K[v])for v in C[:i]]]
  if K[u]>1:uk[u].append(new(K[u]*(K[u]-1)))
 st=len(rhs);ur={u:[(no,new(K[u]))for no,(a,y)in enumerate(axes)if a[u]==1]for u in C}
 axscore=[new(2)for y in axes];shscore=[new(1)for s in sh];dim=len(rhs);r22=128;rr=[];q=[4,0,0,0,0,0]
 Q=[[9*int(i==j)*(76 if i==0 else 44)-21*sum(K[u]*D[u][i]*D[u][j]for u in C)+3*(49*L[i]*L[j]-42*q[i]*q[j])//7 for j in range(6)]for i in range(6)]
 for sel,h,a,gcd in rays:
  assert len(sel)==len(types) and all(x in(0,1)for x in sel) and len(h)==len(C) and len(a)==6 and type(gcd)==int and gcd>0
  assert all(type(v)==int for v in h+a)
  selected={u for u,t in zip(types,sel)if t};m=sum(NN[u]-K[u]for u in selected)
  rhs0=(21*sum(x*y*Q[i][j]for i,x in enumerate(a)for j,y in enumerate(a))+r22**2*(9*m+m*m+sum(K[u]*k*(k+1)for u,k in zip(C,h))))
  assert rhs0%gcd==0
  rr.append((new(rhs0//gcd),selected,dict(zip(C,h)),a,gcd))
 w=[0]*len(rhs)
 assert len({i for i,x in pp})==len(pp)
 for i,x in pp:
  assert type(i)==type(x)==int and 0<=i<len(rhs)and x and(i<st or x>0);w[i]=x
 gap=-sum(a*b for a,b in zip(w,rhs));assert gap>0
 cum=0
 for B in combinations_with_replacement(C,4):
  nc=Counter(B)
  if any(t>K[u]for u,t in nc.items()):continue
  bs=[sum(D[u][i]for u in B)-L[i]for i in range(6)]
  MMbs=[sum(r[i]*bs[i]for i in range(6))for r in M];bsq=sum(x*y for x,y in zip(MMbs,bs))
  # Separate native-block quadratic once from the type-specific part. All integers exact.
  flags=[sum(a[u]==1 for u in B)for a,y in axes]
  qsc=sum(w[uk[u][0]]*e for u,e in nc.items())
  for u,eb in nc.items():
   i=C.index(u);qsc+=sum(eb*nc[v]*w[uk[u][7+j]]for j,v in enumerate(C[:i])if v in nc)
   if K[u]>1:qsc+=(eb*(eb-1)//2)*w[uk[u][-1]]
  dsc=[sum(w[uk[u][k]]for u in B)for k in range(1,7)]
  zneg=[j for j,v in enumerate(flags)if v>1]
  for v in types:
   if any(v<32 and u<32 and (v^u).bit_count()<=1 for u in B):continue
   if any(axes[j][1][v]==1 for j in zneg):continue
   g=tuple(3*t+x for t,x in zip(D[v],bs))
   if 7*sum(g[i]*sum(M[i][j]*g[j]for j in range(6))for i in range(6))>2*den:continue
   sg=[a*g[i]+b*g[j]for i,j,a,b in sh]
   if any(t>4 for t in sg)or any(sg[i]==sg[j]==4 for i,j in orth):continue
   cst=w[typ[v]]+qsc+sum(a*b for a,b in zip(dsc,D[v]))
   cst+=sum(w[idx]for u in B for no,idx in ur[u]if axes[no][1][v]==1)
   cst+=sum(w[i]*t for (a,y),t,i in zip(axes,flags,axscore)if y[v]==1)
   cst+=sum(w[i]for i,t in zip(shscore,sg)if t==4)
   for p,sel,h,a,gcd in rr:
    if v in sel and w[p]:
     val=42*r22*sum(x*y for x,y in zip(a,g))+r22**2*sum(2*h[u]+1 for u in B);assert val%gcd==0;cst+=(val//gcd)*w[p]
   assert cst>=0,(v,B,cst)
   cum+=1
 return cum,gap
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent/'2026-12-29-230-native-high12-clusters');p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
 B=runpy.run_path(str(a.base/'verify.py'));bank={}
 for src in a.files:
  t=json.loads(src.read_text());j,k=t['case'];n=list(map(int,B['pops'][j-1]))
  if j not in bank:bank[j]=B['census'](n)[-1]
  print(j,k,*verify(B['make'](n,bank[j][k]),t['dual'],t['rays']),flush=True)
