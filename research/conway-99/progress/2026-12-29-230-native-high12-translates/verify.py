"""Exact dual checker for actual signed-site edge totals and the two 99-point spectral projectors."""
from pathlib import Path
from itertools import combinations,product,combinations_with_replacement
from collections import Counter
from math import comb
import argparse,runpy,json
def check(n,c,tab,dirs,B,receipt):
 d,z,K,NN,C,types,D,L,den,IQ,ax,sh,orth,p3=B['make'](n,c);N=[a-b for a,b in zip(NN,K)]
 pairs=[(u,v)for u,v in combinations_with_replacement(types,2)if(u!=v or N[v]>1)and not(u<32 and v<32 and (u^v).bit_count()<2)]
 ES=[];US=[]
 def add(rows,rhs,x=(),sl=()):rows.append((rhs,list(x),list(sl)));return len(rows)-1
 pop={v:add(ES,N[v])for v in types};basee={}
 for i,u in enumerate(C):
  b=[14*K[u],(-4*z[u]-8)*K[u],*[-4*d[u][j]*K[u]for j in range(5)],*[2*K[u]*K[v]for v in C[:i]]]
  if K[u]>1:b.append(K[u]*(K[u]-1))
  basee[u]=[add(ES,k)for k in b]
 baseu={u:[(i,add(US,K[u]))for i,(a,y)in enumerate(ax)if a[u]==1]for u in C}
 sa=[add(US,2) for _ in ax];ss=[add(US,1)for _ in sh]
 def av(v,inn,out):
  return [((v,46+u),inn[u])for u in C if inn[u]]+[(p,(1+(p[0]==p[1]))*out[p[0]+p[1]-v])for p in pairs if v in p and out[p[0]+p[1]-v]]
 for u,v in pairs:add(US,comb(N[u],2)if u==v else N[u]*N[v],[((u,v),1)])
 for v in types:
  add(ES,14*N[v],av(v,[1]*46,[1]*46))
  for f,q in [(z,4),*[([t[i]for t in d],0)for i in range(5)]]:add(ES,(-4*f[v]-2*q)*N[v],av(v,f,f))
 for a,y in ax:
  A=[int(k==1)for k in a];Y=[int(k==1)for k in y]
  add(US,2,[((v,46+u),1)for v in types for u in C if Y[v]*A[u]]+[(p,1)for p in pairs if all(Y[v]for v in p)])
  for v in types:
   if Y[v]:add(US,N[v],av(v,A,Y))
 for idx in combinations(range(5),3):
  for sig in product((-1,1),repeat=3):
   S={u for u in range(32)if all(d[u][i]==t for i,t in zip(idx,sig))}
   add(US,1,[((v,46+u),1)for v in types for u in C if v in S and u in S]+[(p,1)for p in pairs if set(p)<=S])
 sl=0
 for idx in combinations(range(5),4):
  for sig in product((-1,1),repeat=4):
   S={u for u in range(32)if all(d[u][i]==t for i,t in zip(idx,sig))}
   if sum(NN[u]for u in S)!=3:continue
   f=[sum(s*r[i]for s,i in zip(sig,idx))//2 for r in d];tag=[int(u in S)for u in range(46)];fst=sl
   cases=[(v,N[v],av(v,tag,tag))for v in types if v not in S]+[(u,K[u],[((v,46+u),1)for v in types if v in S])for u in C if u not in S]
   for v,m,x in cases:
    add(US,m*(1-f[v]),x,[(sl,-1)]);sl+=1;add(US,m*f[v],[(p,-k)for p,k in x],[(sl,-1)]);sl+=1
   add(US,1,(),[(k,1)for k in range(fst,sl)])
 labels=types+[46+u for u in C];sizes=[N[v]for v in types]+[K[u]for u in C]
 all_edges=[(v,46+u)for v in types for u in C]+pairs
 raw={u:([z[u%46]]+d[u%46]) for u in labels}
 generators=[[int(u>=46)for u in labels],[z[u%46] for u in labels]]+[[(raw[u][0]+raw[u][i])//2 for u in labels]for i in range(1,6)]
 code={0}
 for g in generators:
  v=sum((int(x)%2)<<i for i,x in enumerate(g));code.update(k^v for k in list(code))
 for t,a in dirs:
  if t in (0,2):
   a,k=a;step=1 if t==0 else 2
   assert len(a)==len(k)==len(labels) and all(type(x)==int for x in a+k) and all(x%step==0 for x in k)
   if t==2:assert sum((x%2)<<i for i,x in enumerate(a))in code
   f=dict(zip(labels,a));g=dict(zip(labels,[2*x+step for x in k]))
   q1=sum(m*x*x for m,x in zip(sizes,a));q2=sum(m*x for m,x in zip(sizes,a))**2
   add(US,12*q1+2*q2+sum(m*x*(x+step)for m,x in zip(sizes,k)),[(e,2*f[e[0]]*f[e[1]]+g[e[0]]*f[e[1]]+g[e[1]]*f[e[0]])for e in all_edges]);continue
  assert t in (9,-11) and len(a)==len(labels) and all(type(x)==int for x in a)
  f=dict(zip(labels,a));q1=sum(m*x*x for m,x in zip(sizes,a));q2=sum(m*x for m,x in zip(sizes,a))**2
  add(US,27*q1+q2 if t==9 else 44*q1-2*q2,[(e,2*t*f[e[0]]*f[e[1]])for e in all_edges])
 W=[0]*(len(ES)+len(US))
 for i,a in tab:
  assert type(i)==type(a)==int and 0<=i<len(W) and not W[i] and a and(i<len(ES) or a>0);W[i]=a
 we,wu=W[:len(ES)],W[len(ES):];edges=Counter();sls=[0]*sl;rhs=0
 for w,(b,els,ss0)in zip(W,ES+US):
  if not w:continue
  rhs+=w*b
  for e,k in els:edges[e]+=w*k
  for i,k in ss0:sls[i]+=w*k
 assert rhs<0 and min(sls)>=0 and all(edges[e]>=0 for e in pairs)
 mn=None;cols=0
 for block in combinations_with_replacement(C,4):
  nc=Counter(block)
  if any(m>K[u]for u,m in nc.items()):continue
  bs=[sum(D[u][i]for u in block)-L[i]for i in range(6)]
  flags=[sum(a[u]==1 for u in block)for a,y in ax]
  value=sum(we[basee[u][0]]*m for u,m in nc.items())
  for u,m in nc.items():
   value+=sum(m*nc[v]*we[basee[u][7+j]]for j,v in enumerate(C[:C.index(u)]))
   if K[u]>1:value+=(m*(m-1)//2)*we[basee[u][-1]]
  ds=[sum(we[basee[u][i]]for u in block)for i in range(1,7)]
  for v in types:
   if v<32 and any(u<32 and(u^v).bit_count()<2 for u in block):continue
   if any(f>1 and y[v]==1 for f,(a,y)in zip(flags,ax)):continue
   g=[3*a+b for a,b in zip(D[v],bs)]
   if 7*sum(g[i]*sum(IQ[i][j]*g[j]for j in range(6))for i in range(6))>2*den:continue
   sg=[a*g[i]+b*g[j]for i,j,a,b in sh]
   if any(k>4 for k in sg)or any(sg[i]==sg[j]==4 for i,j in orth):continue
   b0=value+we[pop[v]]+sum(a*b for a,b in zip(ds,D[v]))
   b0+=sum(wu[t]for u in block for i,t in baseu[u]if ax[i][1][v]==1)
   b0+=sum(wu[t]*f for (a,y),t,f in zip(ax,sa,flags)if y[v]==1)
   b0+=sum(wu[t]for t,a in zip(ss,sg)if a==4)
   b0+=sum(edges[v,46+u]for u in block)
   if b0<0:assert receipt(v,block,g),(v,block,b0)
   else:mn=b0 if mn is None else min(mn,b0)
   cols+=1
 return cols,len(pairs),sl,-rhs,mn
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent/'2026-12-29-230-native-high12-clusters');p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
 B=runpy.run_path(str(a.base/'verify.py'));bank={}
 for src in a.files:
  doc=json.loads(src.read_text());j,k=doc['case'];n=list(map(int,B['pops'][j-1]))
  if j not in bank:bank[j]=B['census'](n)[-1]
  result=check(n,bank[j][k],doc['dual'],doc['rays'],B);print(j,k,*result,flush=True)
