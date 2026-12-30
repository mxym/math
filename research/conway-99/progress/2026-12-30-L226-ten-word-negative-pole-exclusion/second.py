from collections import defaultdict
from pathlib import Path
from scipy.sparse import coo_matrix, vstack

import sys,subprocess, numpy as np
from itertools import combinations
def bits(v):
 while v:
  a=v&-v;yield a.bit_length()-1;v^=a
def system(l):
 zz=subprocess.run(['./outer','META'],input=l+'\n',capture_output=True,text=True,check=True).stdout.splitlines();m,n=map(int,zz[0].split()[1:]);b=list(map(int,zz[1].split()));h=[];cr=[];cv=[];tri={};tags=[]
 for j,line in enumerate(zz[2:]):
  v,r,ms,ub,*rows=map(int,line.split());tags.append((v,r,ms));h.append(min(1,ub)if v.bit_count()>=3 else ub)
  t=list(bits(v))
  for T in combinations(t,3):
   if T not in tri:tri[T]=m+len(tri)
   rows.append(tri[T])
  cr+=rows;cv+=[j]*len(rows)
 A=coo_matrix(([1]*len(cr),(cr,cv)),shape=(m+len(tri),n)).tocsr();l=b+[0]*len(tri);u=b+[1]*len(tri);return A,np.array(l),np.array(u),np.array(h),tags

facts=[list(map(int,l.split()))for l in open('pole.rows')]
def physical(l):
 ix,h,S,*a=map(int,l.split());r=facts[ix-1];cr=r[:20:2];ms=r[1:20:2];a+= [0]*8;B=lambda k:1<<k
 def edge(i,j):a[i]|=B(j);a[j]|=B(i)
 for i,c in enumerate(cr):
  if c>=0:edge(i,10+c)
 for h0 in range(4):
  edge(10+h0,10+(h0+1)%4);edge(10+h0,14+h0);edge(10+(h0+1)%4,14+h0)
 pos=sum(B(i) for i,v in enumerate(ms)if v==0);hu=1|(1<<h);D=sum(B(i)for i,g in enumerate(a)if(g&1023).bit_count()==2)
 NG=[sum(B(i)for i,v in enumerate(ms)if v>>c&1)|(15<<14)|B(10+(c+2)%4)for c in range(4)];pg=[B(10+(c+1)%4)|B(10+(c+3)%4)for c in range(4)]
 def feat(tag):
  v,r,m=tag;L=v&1023;w=int(r>=0)-m.bit_count();iso=m if r<0 else m&B(r)
  q=[14-v.bit_count(),4+2*w+(L&pos).bit_count()-L.bit_count()//2-int(bool(L&1))-(v&(15<<14)).bit_count(),10-int(bool(L))-2*(L&hu).bit_count()-(v&D).bit_count()]
  f=[1,int(w==-2),int(bool(L))]
  for h in range(4):q.append(4*(1-(m>>h&1))+(v&pg[h]).bit_count()-(v&NG[h]).bit_count());f.append(m>>h&1)
  for i in range(18):q.append(2-(v>>i&1)-(v&a[i]).bit_count());f.append(v>>i&1)
  return np.array(q),np.array(f),iso
 return feat
def process(l,which=None,solve=None):
 X,d,e,h,tags=system(l);feat=physical(l);data=[feat(k)for k in tags];qs=np.array([x[0]for x in data]);fs=np.array([x[1]for x in data]);Is=np.array([x[2]for x in data]);T=len(tags);vs=np.array([t[0]for t in tags]);ms=np.array([t[2]for t in tags]);R,C=X.shape
 def ext(t):
  v,r,m=tags[t];qt,ft,iso=data[t];d0=d-X[:,t].toarray().flatten();e0=e-X[:,t].toarray().flatten()
  hh=h.copy();hh[t]-=1
  ov=np.array([(v&z).bit_count()for z in vs]);ok=(ov<=2)&(hh>0)
  adj=ok&(ov<=1)&((Is&m)==0)&((ms&iso)==0)
  adj &= ((fs<=qt).all(axis=1)) & ((1-fs<=qt[0]-qt).all(axis=1))
  adj &= ((ft<=qs).all(axis=1)) & ((1-ft<=qs[:,[0]]-qs).all(axis=1))
  ords=np.where(ok)[0];ne=np.where(adj)[0];ds=np.r_[d0,qt,[0]*len(ne)];es=np.r_[e0,qt,hh[ne]];js=np.r_[ords,ne]
  G=X[:,js].tocoo();cr=list(G.row);cv=list(G.col);dd=list(G.data);n0=len(ords);where={j:i for i,j in enumerate(ords)}
  for k,j in enumerate(ne):
   a=np.where(fs[j])[0];cr.extend(R+a);cv.extend([n0+k]*len(a));dd.extend([1]*len(a));cr.extend([R+len(qt)+k]*2);cv.extend([where[j],n0+k]);dd.extend([1,1])
  A=coo_matrix((dd,(cr,cv)),shape=(len(es),len(js))).tocsr();eq=ds==es
  return solve(t,A,ds,es,hh[js])
 pool=defaultdict(list)
 for i,(v,r,m)in enumerate(tags):
  pool['O',v&1023].append(i);pool['r',r,m].append(i)
 if which is not None:
  jset=pool[which];assert jset;return [ext(j)for j in jset]


qs=list(combinations(range(4),2));facts=list(map(lambda l:list(map(int,l.split())),Path('pole.rows').read_text().splitlines()))
def key(l):
 ix,y,S,*a=map(int,l.split());r=facts[ix-1]
 def f(d):
  p=lambda i:d*i%4 if i>=0 else -1
  def m(s):return sum(1<<p(b)for b in range(4)if s>>b&1)
  rr=[(p(r[2*i]),m(r[2*i+1]))for i in range(10)]
  arm=[(int(S>>i&1),*rr[i])for i in range(10)]
  pairs=tuple(sorted(tuple(sorted([arm[v],arm[w]]))for v in range(1,10)for w in range(v+1,10)if y not in(v,w)and a[v]>>w&1))
  pops=tuple(sorted((p(c),m(15^(1<<((c+2)%4))),r[20+c*5])for c in range(4)))+tuple(sorted((p(c),1<<p(b),r[20+c*5+1+b])for c in range(4)for b in range(4)))+tuple(sorted((-1,m((1<<b)|(1<<c)),r[40+j])for j,(b,c)in enumerate(qs)))
  return rr[0],rr[y],pairs,pops
 return min(f(1),f(-1))

class Frame:
 def __init__(s,l):
  X,s.lo,s.up,s.h,s.tag=system(l);s.X=X.tocsc();s.R,s.C=s.X.shape
  data=[physical(l)(k)for k in s.tag];s.q=np.array([x[0]for x in data]);s.f=np.array([x[1]for x in data]);s.iso=np.array([x[2]for x in data]);s.v=np.array([t[0]for t in s.tag]);s.m=np.array([t[2]for t in s.tag]);s.live=np.ones(s.C,dtype=bool)
  s.ok=[];s.adj=[]
  for t,(v,r,m)in enumerate(s.tag):
   ov=np.array([(v&int(w)).bit_count()for w in s.v]);ok=ov<=2;adj=(ov<=1)&((s.iso&m)==0)&((s.m&s.iso[t])==0)
   adj &= ((s.f<=s.q[t]).all(axis=1))&((1-s.f<=s.q[t,0]-s.q[t]).all(axis=1))
   adj &= ((s.f[t]<=s.q).all(axis=1))&((1-s.f[t]<=s.q[:,[0]]-s.q).all(axis=1))
   s.ok.append(ok);s.adj.append(adj)
 def matrix(s,t):
  if t==-1:return s.X[:,s.live],s.lo,s.up,s.h[s.live]
  rt=s.X[:,t].toarray().flatten();d=s.lo-rt;e=s.up-rt;h=s.h.copy();h[t]-=1
  ok=s.ok[t]&s.live&(h>0);adj=s.adj[t]&ok
  ii=np.where(ok)[0];jj=np.where(adj)[0];z=np.r_[ii,jj]
  qt=s.q[t];lo=np.r_[d,qt,[0]*len(jj)];up=np.r_[e,qt,h[jj]]
  X=s.X[:,z].tocoo();cr=list(X.row);cv=list(X.col);dd=list(X.data);n0=len(ii)
  jjix={int(j):n for n,j in enumerate(ii)}
  for k,j in enumerate(jj):
   ar=np.where(s.f[j])[0];cr.extend(s.R+ar);cv.extend([n0+k]*len(ar));dd.extend([1]*len(ar))
   cr.extend([s.R+len(qt)+k]*2);cv.extend([jjix[j],n0+k]);dd.extend([1,1])
  return coo_matrix((dd,(cr,cv)),shape=(len(up),len(z))).tocsr(),lo,up,h[z]

def audit(A,lo,up,h,price,stats):
 ref,pr=price;y=np.zeros(len(up),dtype=np.int64);last=-1
 for j,k in pr:
  assert last<j<len(y) and 0<abs(k)<=1048576;last=j;y[j]=k
 assert np.all(y[lo<up]<=0) and np.all(up>=0) and up.max()<=99 and np.all(h>=0) and np.max(h)<=99
 assert A.shape[0]<20000 and A.shape[1]<20000 and A.data.max()<=1 and A.data.min()>=0
 gap=int(up@y - h@np.maximum(0,A.T@y))
 assert gap==ref and gap>0
 stats[0]+=1;stats[1]+=A.shape[1];stats[2]=min(stats[2],gap)
def replay():
 import json
 tail=Path('tail').read_text().splitlines();rows=Path('secondary').read_text().splitlines();ixs={r:i for i,r in enumerate(tail)}
 assert len(ixs)==len(tail)==8584 and len(rows)==len(set(rows))==66
 groups=defaultdict(list)
 for l in rows:groups[key(l)].append(ixs[l])
 assert len(groups)==33 and all(len(v)==2 for v in groups.values())
 reps={min(v)for v in groups.values()}
 certs=[json.loads(l)for l in Path('cert2').read_text().splitlines()]
 assert len(certs)==len(reps) and {a[0]for a in certs}==reps
 stats=[0,0,10**12];count=[0,0]
 for ix,tag,data in certs:
  l=tail[ix]
  if tag=='sequential':
   count[1]+=1;fr=Frame(l);assert data and data[-1][0]==-1
   for j,rec in enumerate(data):
    v=rec[0];assert (v==-1 and j==len(data)-1)or(0<=v<fr.C and fr.live[v])
    D=fr.matrix(v);audit(*D,rec[1:],stats)
    if v>=0:fr.live[v]=False
  else:
   count[0]+=1;pp={int(j):(v,y)for j,v,y in data};assert len(pp)==len(data)
   def ck(t,A,lo,up,h):
    audit(A,lo,up,h,pp.pop(t),stats);return True
   st=process(l,tuple(tag),ck);assert st and all(st)and not pp
 print('19-site receipts',count,stats,flush=True)
if __name__=='__main__':replay()
