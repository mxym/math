"""Pure-integer verifier of the 350 five-root mass-23 cases. No dependencies."""
from itertools import combinations, permutations
from math import comb,gcd
from functools import reduce
from collections import Counter
from pathlib import Path
import base64,gzip,json
r=5
def beta(v,n):
 if n<=0:return 0 if not v else 10**7
 q,t=divmod(v,n);return n*q*(q-1)//2+t*q
def graphs(t):
 P=list(combinations(range(r),2));seen=set()
 for er in combinations(P,t):
  if er in seen:continue
  for p in permutations(range(r)):seen.add(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in er)))
  adj=[sum(1<<y for y in range(r)if tuple(sorted((x,y)))in er)for x in range(r)]
  if max(y.bit_count()for y in adj)>2 or any(adj[i]&adj[j] for i,j in er):continue
  yield adj
def cats(m,a,b,adj):
 z=sum(w.bit_count()for w in adj)//2
 d=[w.bit_count()for w in adj];tp=sum(comb(h,2)for h in d)
 pcl=m-2*a-r;ncl=m+11-2*b
 ps=4*r-2*z;ns=10*r
 pair=r*(r-1)-z-tp
 if beta(ps,pcl)+beta(ns,ncl)>pair:return
 def heights(n,demand,other,noth):
  return [h for h in range(6)if demand>=h and comb(h,2)+beta(demand-h,n-1)+beta(other,noth)<=pair]
 hp=heights(pcl,ps,ns,ncl);hn=heights(ncl,ns,ps,pcl)
 C=[];mass={}
 for v,n,hs in [(1,pcl,hp),(-1,ncl,hn),(2,a,[0]),(-2,b,[0]),(0,99-2*m-11+a+b,[0])]:
  if not n:continue
  mass[v]=n
  for q in range(1<<r):
   if q.bit_count()not in hs:continue
   if v==1 and any((q&1<<j) and (adj[j]&q) for j in range(r)):continue
   if any((adj[j]&q).bit_count()>(1 if (q>>j)&1 else 2) for j in range(r)):continue
   C.append((v,q))
 return C,mass
def profiles(k):
 m,a,b,Fz=k;r=5;c,tot=cats(m,a,b,Fz)
 idx={ca:i for i,ca in enumerate(c)}
 mult=tuple(x for x in c if x[0]==1 and x[1].bit_count()>=2 or x[0]==-1 and x[1].bit_count()>=3)
 dpos=[4-z.bit_count()for z in Fz];dneg=[10]*5;np=tot[1];nn=tot[-1]
 pp=list(combinations(range(5),2));qt=[(1<<x)|(1<<y)for x,y in pp]
 cap=[2-(Fz[x]>>y&1)-(Fz[x]&Fz[y]).bit_count()for x,y in pp]
 pre={q:([x for x in range(r)if q>>x&1],[i for i,t in enumerate(qt)if q&t==t])for v,q in mult}
 group=[per for per in permutations(range(5))if all((Fz[i]>>j&1)==(Fz[per[i]]>>per[j]&1)for i in range(5)for j in range(i))]
 trans=[[idx[v,sum(1<<per[i]for i in range(r)if q>>i&1)]for v,q in c]for per in group]
 seen=set()
 def rec(i,p,n,rx,dp,dn,mp,mn,acc):
  if min(np-p,nn-n,*dp,*dn,*rx)<0:return
  # Pair quota can be reduced only from this remaining cap.
  if beta(sum(dp),np-p)+beta(sum(dn),nn-n)>sum(rx):return
  if i==len(mult):
   raw=list(acc)
   for j in range(len(qt)):
    amt=rx[j];q=qt[j]
    if not amt:continue
    if (-1,q) not in idx:return
    dn=dn.copy()
    for t in pp[j]:dn[t]-=amt
    raw.append((-1,q,amt));n+=amt
   if min(*dn,*dp)<0:return
   for v,de,num,sz in [(1,dp,p,np),(-1,dn,n,nn)]:
    for o,h in enumerate(de):
     if h:
      if (v,1<<o)not in idx:return
      raw.append((v,1<<o,h))
    z=sz-num-sum(de)
    if z<0 or (z and(v,0)not in idx):return
    if z:raw.append((v,0,z))
   for v in (2,-2,0):
    if v in tot:raw.append((v,0,tot[v]))
   out=[0]*len(c)
   for v,q,h in raw:out[idx[v,q]]=h
   tok=tuple(out)
   if tok in seen:return
   seen.update(tuple(out[j]for j in t)for t in trans)
   yield out;return
  v,q=mult[i];sel,faces=pre[q]
  k=min(rx[j]for j in faces)
  for h in range(k+1):
   r1=rx.copy();d1=dp.copy();d2=dn.copy()
   for j in faces:r1[j]-=h
   for j in sel:(d1 if v==1 else d2)[j]-=h
   yield from rec(i+1,p+(h if v==1 else 0),n+(h if v==-1 else 0),r1,d1,d2,mp,mn,acc+([(v,q,h)]if h else[]))
 yield from rec(0,0,0,cap,dpos,dneg,0,0,[])
def exacttab(k,fx):
 m,a,b,adj=k;C=[x for x,n in zip(cats(*k)[0],fx)if n];pop=[n for n in fx if n];E=[]
 for i,(v,q)in enumerate(C):
  for j,(w,t)in enumerate(C[:i+1]):
   meet=q&t
   if (i==j and pop[i]==1)or meet.bit_count()>1 or (v==w==1 and meet):continue
   E.append((i,j))
 co=[];rhs=[];n=len(E)
 for i,(v,q)in enumerate(C):
  for k in range(2+r):
   dr=[14-q.bit_count(),-4*v-2-q.bit_count(),*(2-(q>>p&1)-(adj[p]&q).bit_count()for p in range(r))][k]
   V={}
   for e,(l,j) in enumerate(E):
    if i not in(l,j):continue
    w,t=C[l if i==j else j]
    V[e]=[1,w,*(t>>p&1 for p in range(r))][k]
   co.append(V);rhs.append(dr*pop[i])
 for e,(i,j)in enumerate(E):
  cap=pop[i]*(pop[j]-(i==j))
  if cap>=14*min(pop[i],pop[j]):continue
  co.append({e:1,n:1});rhs.append(cap);n+=1
 return co,rhs,n

def cutrow(k,fx,certificate):
 m,a,b,adj=k;C=[x for x,n in zip(cats(*k)[0],fx)if n];pop=[n for n in fx if n]+[1]*5;nc=len(C);n=nc+5
 u,t,w=certificate;u=list(map(int,u));t=list(map(int,t));w=int(w)
 assert len(u)==len(t)==n and w>0
 g=[2*z+1 for z in t];kn=[0]*n;edges=[]
 for i,(v,q)in enumerate(C):
  for j,(v2,q2)in enumerate(C[:i+1]):
   meet=q&q2
   if (i==j and pop[i]==1)or meet.bit_count()>1 or (v==v2==1 and meet):continue
   edges.append((i,j))
  for p in range(5):
   if q>>p&1:kn[i]+=pop[i]*u[nc+p];kn[nc+p]+=pop[i]*u[i]
 for p,j in combinations(range(5),2):
  if adj[p]>>j&1:kn[nc+p]+=u[nc+j];kn[nc+j]+=u[nc+p]
 A=[(g[i]+u[i])*u[j]+((g[j]+u[j])*u[i]if i!=j else 0)for i,j in edges]
 h=12*sum(a*a*z for a,z in zip(u,pop))+2*sum(a*z for a,z in zip(u,pop))**2+sum(h*(h+1)*z for h,z in zip(t,pop))-sum((x+y)*v for x,y,v in zip(g,u,kn))
 d=abs(reduce(gcd,[h,*A]))or 1
 return [v//d*w for v in A],h//d*w
def main(data):
 dic={(tuple([*k[:3],tuple(k[3])]),i):(base,more)for k,i,base,more in data};assert len(dic)==len(data)==350
 allseen=set(); counts=Counter();hard=0;cuts=0;least=None
 for a in range((23-5)//2+1):
  for b in range((23+11)//2+1):
   for t in range(1,6):
    if beta(20-2*t,23-2*a-5)+beta(2*t,5)+beta(50,34-2*b)>20-t:continue
    for adj in graphs(t):
     k=(23,a,b,tuple(adj))
     if cats(*k)is None:continue
     for i,fx in enumerate(profiles(k)):
      counts[k]+=1;(bc,mc)=dic[k,i];allseen.add((k,i))
      co,rhs,n=exacttab(k,fx);P=[0]*n;B=0;used=set()
      for ix,val in bc:
       j=int(ix);v=int(val);assert j not in used and v!=0 and 0<=j<len(co);used.add(j);B+=rhs[j]*v
       for pos,z in co[j].items():P[pos]+=z*v
      for c in mc:
       ar,v=cutrow(k,fx,c);B+=v
       for j,z in enumerate(ar):P[j]+=z
      hard+=bool(mc);cuts+=len(mc)
      assert min(P)>=0 and B<0,(k,i,min(P),B)
      least=B if least is None else max(least,B)
 assert allseen==dic.keys()and len(counts)==13 and hard==18 and cuts==45
 for k,n in counts.items():print('PASS',k,'profiles',n)
 print('PASS all',len(allseen),'named integer profiles; 332 edge-only; 18 with',cuts,'actual integer SRG moment prices; least strict margin',-least)
 return True
if __name__=='__main__':
 d=[] 
 for line in Path(__file__).with_name('cert.b64').read_text().split():
  d.extend(json.loads(gzip.decompress(base64.b64decode(line,validate=True))))
 main(d)
