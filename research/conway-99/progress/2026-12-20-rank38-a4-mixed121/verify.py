import itertools as I,numpy as np,sys,os,json,time
from collections import Counter,defaultdict
from pathlib import Path




def build(j,f,level):
 with open('weak4_'+str(j)+'.in')as h:t=list(map(int,h.read().split()))
 A=np.array(t[1:577]).reshape(24,24);B=np.array(t[577:721]).reshape(12,12);H=np.array(t[721:817]).reshape(4,24);g=np.array(t[817:829]);z=np.array([f//7**r%7 for r in range(4)])@H%7;c=np.arange(24)//8;bcol=np.arange(12)//4
 Q=2-A-A@A-(c[:,None]==c[None,:]);R=2-B-B@B-(bcol[:,None]==bcol[None,:]);
 C=TABLE;csup=(((c[C]==0).sum(axis=1))*9+(c[C]==1).sum(axis=1)*3+(c[C]==2).sum(axis=1));groups=z if level==0 else z+c*7 if level==1 else np.arange(24);labels=sorted(set(groups));bigpair=Counter();pcap=Counter();mixed=Counter()
 for a,b in I.combinations(range(24),2):
  xy=tuple(sorted([groups[a],groups[b]]));bigpair[xy]+=Q[a,b];pcap[xy]+=int(Q[a,b]>0)
 for a in range(24):
  for b in range(12):mixed[groups[a],b]+=2-int(a//8==b//4)
 # Split physical old-word groups by missing colours and four chosen scalar labels.
 bank=defaultdict(Counter);groupsize=Counter(groups);pt=Counter();
 for w in C:
  k=tuple(sorted(groups[w]));missing=tuple(sorted([x for x in range(3)for _ in range(2-sum(c[w]==x))]));s=int(z[w].sum()%7);bank[missing,s][k]+=1;pt[missing,k]+=1
 E={};T={};Bd=[];rows=[];cols=[];vals=[];ineq=[];ic=[];iv=[];bound=[];b=[];d=[]
 def eq(i,k,v,rhs):
  if k not in E:E[k]=len(b);b.append(rhs)
  rows.append(E[k]);cols.append(i);vals.append(v)
 def ub(i,k,v,rhs):
  if k not in T:T[k]=len(d);d.append(rhs)
  ineq.append(T[k]);ic.append(i);iv.append(v)
 for a,b0 in I.combinations(range(12),2):
  if R[a,b0]<=0:continue
  e=(a,b0);col=(a//4,b0//4);s=int(-(g[a]+g[b0])%7)
  for w,ct in bank[col,s].items():
   i=len(bound);bound.append(min(ct,R[a,b0]));eq(i,('e',e),1,R[a,b0]);ub(i,('k',col,w),1,pt[col,w]);k=Counter(w);pw=Counter(I.combinations(w,2))
   for q,v in pw.items():
    eq(i,('p',q),v,bigpair[q]);
    if level>0 and pcap[q]<bigpair[q]:
     for t in e:ub(i,('s',t,q),v,pcap[q]);
   for t in e:
    for x,v in k.items():eq(i,('x',x,t),v,mixed[x,t])
   if R[a,b0]>1 and level>0:
    for x,v in k.items():ub(i,('w',e,x),v,groupsize[x]);
 # Missing positive equality means immediate infeasibility, not an ignored row.
 for q,b0 in bigpair.items():
  if b0 and ('p',q)not in E:return 'MISS big',q
 for k,b0 in mixed.items():
  if b0 and ('x',*k)not in E:return 'MISS mixed',k
 for e in I.combinations(range(12),2):
  if R[e] and('e',e)not in E:return 'MISS small',e

 l,mu,expected=CERT
 assert len(l)==len(b)and len(mu)==len(d)and all(int(v)<=0 for v in mu)
 co=[0]*len(bound)
 for i,j,x in zip(rows,cols,vals):co[int(j)]+=int(l[int(i)])*int(x)
 for i,j,x in zip(ineq,ic,iv):co[int(j)]+=int(mu[int(i)])*int(x)
 gap=sum(int(x)*int(y)for x,y in zip(b,l))+sum(int(x)*int(y)for x,y in zip(d,mu))-sum(int(v)*max(0,k)for v,k in zip(bound,co));assert gap==expected and gap>0
 return 'CERT',gap
def table(fn):
 L=list(map(int,open(fn).read().split()));A=np.array(L[1:577]).reshape(24,24);c=np.arange(24)//8
 Q=2-A-A@A-(c[:,None]==c[None,:]);np.fill_diagonal(Q,10)
 ids=[]
 for t in I.combinations(range(24),4):
  if max(Counter(c[list(t)]).values())>2 or any(not Q[i,j]for i,j in I.combinations(t,2)):continue
  v=np.zeros(24,int);v[list(t)]=1
  if max(v+A@v)<=2:ids.append(t)
 return np.array(ids)
if __name__=='__main__':
 import gzip
 TABLE=table('weak4_13.in');pool=json.load(open('orbits.json'));assert len(pool)==612 and sum(x[2]for x in pool)==7200
 data=json.load(gzip.open('certs.json.gz','rt'));done=set();tot=Counter();cnt=Counter()
 for j,f,w,level,rec in data:
  assert [j,f,w] in pool and(j,f)not in done
  if rec[0]=='CERT':CERT=rec[1:];got=build(j,f,level);assert got==('CERT',rec[3])
  else: CERT=None;got=build(j,f,level);assert got[0]==rec[0]and tuple(got[1])==tuple(rec[1])
  done.add((j,f));tot[level]+=w;cnt[level]+=1
 assert cnt=={0:57,1:64} and tot=={0:630,1:892}
 print('Integer certificates: 119; absent required pair rows: 2. Level0/1 eliminated:',dict(cnt),dict(tot),'remaining:',612-len(done),7200-sum(tot.values()))
