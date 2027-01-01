"""Exact integral replay of every pair of eight-high matching signatures. No LP/SAT engine."""
import argparse,base64,gzip,hashlib,itertools,json,os,subprocess,sys,tempfile
from pathlib import Path
from collections import Counter
H=Path(__file__).resolve().parent
CH=(0,3,12,15)
def maskfile(fn):
 R={}
 for l in open(fn):
  a=l.split()
  if a[0]=='CASE':t=int(a[1]);r=R[t]={'k':list(map(int,a[2:])),'m':{}}
  elif a[0]=='G':r['g']=list(map(int,a[1:]))
  elif a[0]=='PORT':u=int(a[1]);q=r['m'][u]=[]
  else:q.append(int(a[0]))
 return R
def boards():
 with open('single.dat')as f:
  for l in f:
   if l.startswith('CASE'):yield [list(map(int,next(f).split()))for _ in range(2)],[next(f).strip()for _ in range(84)]
def extend(r,u,x,M):
 K=r['k'];g=r['g'];D=r['m'];outside=set(range(84))-set(K)
 def val(u,v):return M[u][v]if max(u,v)<84 else '0'if u==v else '?'
 N={v:{j for j in outside if val(v,j)=='1'}for v in D}
 forb=sum(1<<i for i,gg in enumerate(g)if (gg&x).bit_count()+(x>>i&1)==2)
 O={}
 for v,ys in D.items():
  if v==u:continue
  old=len(N[u]&N[v]);e=val(u,v);vv=[]
  for y in ys:
   cost=(x&y).bit_count()+old
   if e!='1' and cost<=2:vv.append(y)
   if e=='0' or cost>=2 or forb&y:continue
   if all((gg&y).bit_count()+(y>>i&1)<2 for i,gg in enumerate(g)if x>>i&1):vv.append(y|1<<len(K))
  O[v]=vv
 return {'k':K+[u],'g':[gg|((x>>i&1)<<len(K))for i,gg in enumerate(g)]+[x],'m':O}
def extend_twins(r,X,M):
 u,v=46,47;K=r['k']
 assert u not in K and v not in K and all((u in side)==(v in side)for f in X for side in(f[:8],f[8:]))
 assert all(M[u][i]==M[v][i]and M[i][u]==M[i][v]for i in range(84)if i not in(u,v))
 choices=sorted(r['m'][u]);assert choices==sorted(r['m'][v])and len(choices)==2 and (choices[0]&choices[1]).bit_count()==2 and min(z.bit_count() for z in choices)>2
 # They cannot have equal masks; their transposition fixes both marked fields/the full 84 matrix.
 r=extend(r,u,choices[0],M);assert r['m'][v]==[choices[1]]
 return extend(r,v,choices[1],M)
def signatures(r,X):
 K=r['k'];G=r['g'];O=r['m'];Q=[]
 for x in X:
  a=list(map(K.index,x[:8]));b=list(map(K.index,x[8:]));A=sum(1<<i for i in a);B=sum(1<<i for i in b);F=A|B
  def dep(s,mask):return [(1<<i)|(1<<j)for i,j in itertools.combinations(s,2)if (G[i]&G[j]&mask).bit_count()==1]
  for side,op,own in [(a,B,A),(b,A,B)]:
   assert all((G[i]&op).bit_count()==4 and not G[i]&own for i in side)
   assert all((G[i]&G[j]&op).bit_count() in (1,2) for i,j in itertools.combinations(side,2))
  l=dep(a,B);rr=dep(b,A);assert len(l)==len(rr)==8
  known=[z&F for i,z in enumerate(G)if not(F>>i&1) and (z&F).bit_count()==4]
  fixed={l.index(m&A):rr.index(m&B)for m in known};assert len(fixed)==len(known)==len(set(fixed.values()))
  avail=sorted(set(range(8))-set(fixed.values()));free=[i for i in range(8)if i not in fixed]
  cand={z&F for vs in O.values() for z in vs}|set(known);sigs=[]
  for w in itertools.permutations(avail):
   q=dict(fixed);q.update(zip(free,w));marks=[l[i]|rr[q[i]]for i in range(8)]
   if not set(marks)<=cand or any((c&d).bit_count()>2 for c,d in itertools.combinations(marks,2)):continue
   if any(sum((m>>i)&(m>>j)&1 for m in marks)>2-(G[i]>>j&1)for i in a for j in b):continue
   sigs.append(tuple(marks))
  assert len(sigs)==18;Q.append((A,F,sigs))
 return Q
def lin(r,Q):
 K=r['k'];G=r['g'];O=r['m'];n=len(K);f=[];hf=[];mask0=[]
 for A,F,_ in Q:
  height=[-1 if F>>i&1 else (gg&A).bit_count()for i,gg in enumerate(G)]
  hf.append(height);mask0.append([sum(1<<i for i,v in enumerate(height)if v==z)for z in range(3)])
 b=[14-z.bit_count()for z in G];b.extend(2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()for i in range(n)for j in range(i))
 gg={p:i+len(b)for i,p in enumerate(O)};b.extend(15 if p==84 else 1 for p in O);en0=len(b);eq=[];ineq=[];uy=[]
 # Additional row: (field, named-site or -1, high coefficient, blind coefficient).
 for j in range(2):
  b.append(8-hf[j].count(2));eq.append((j,-1,1,0))
  for i,g in enumerate(G):
   h=hf[j][i];n0,n1,n2=[(g&m).bit_count()for m in mask0[j]]
   if h<0:eq.append((j,i,1,0));b.append(2-n2)
   else:
    uy.extend(((5,3,0)[h]-n2,(3,4,4)[h]-n0));ineq.extend(((j,i,1,0),(j,i,0,1)))
    b.append((2,-1,-4)[h]-n2+n0);eq.append((j,i,1,-1))
 en=len(b);rhs=b+uy
 eg=[[]for i in range(n+1)]; # last is an unpinned height count
 for a,row in enumerate(eq+ineq):
  j,i,x,y=row;eg[i].append((en0+a,j,x,y))
 cols=[]
 for p,mm in O.items():
  for m in mm:
   a=[i for i in range(n)if (m>>i)&1];base=[gg[p],*a,*[n+i*(i-1)//2+k for k,i in itertools.combinations(a,2)]]
   c=min(b[i]for i in base)
   if c<=0:continue
   if p==84:c=min(c,1 if len(a)>=3 else 3 if a else 15)
   ht=[(m&A).bit_count()for A,F,ss in Q]
   if any((m&hp[2]).bit_count()>(5,3,0)[h]or(m&hp[0]).bit_count()>(3,4,4)[h]for hp,h in zip(mask0,ht)):continue
   cf=[(i,1)for i in base]
   for i in a+[-1]:
    for z,j,x,y in eg[i]:
     k=x*(ht[j]==2)+y*(ht[j]==0)
     if k:cf.append((z,k))
   cols.append((c,cf,*[m&F for A,F,ss in Q]))
 return en,rhs,cols
def proofs():
 p=[]
 for fn in sorted((H/'banks').glob('*.b85')):
  a=json.loads(gzip.decompress(base64.b85decode(fn.read_text().strip())));p.extend(a)
 return p
def check(t,R,X,M,p):
 cells={(tuple(a),tuple(b))for a in signatures(R,X)[0][2] for b in signatures(R,X)[1][2]};assert len(cells)==324
 done=set();stats=Counter()
 for n in sorted({a[1]for a in p if a[0]==t}):
  assert n in(34,36);r=R if n==34 else extend_twins(R,X,M);q=signatures(r,X);en,b,cols=lin(r,q)
  assert all(len(x)==18 and set(x)==set(signatures(R,X)[j][2]) for j,(A,F,x) in enumerate(q))
  for tt,nn,i,j,nc,ray in p:
   if (tt,nn)!=(t,n):continue
   assert min(i,j)>=-1 and max(i,j)<18 and (i,j)!=(-1,-1)
   y=[0]*len(b)
   for k,v in ray[0]:assert y[k]==0 and 0<=k<len(y) and (k<en or v>=0);y[k]=int(v)
   a=None if i<0 else set(q[0][2][i]);d=None if j<0 else set(q[1][2][j])
   cost=-sum(v*w for v,w in zip(y,b));count=0
   for cap,cf,f,g in cols:
    if a is not None and f.bit_count()==4 and f not in a:continue
    if d is not None and g.bit_count()==4 and g not in d:continue
    count+=1;cost+=cap*min(0,sum(y[k]*v for k,v in cf))
   assert count==nc and cost==ray[1]>0,(t,n,i,j,count,nc,cost,ray[1]);stats[n]+=1
   good={(al,br) for al,br in cells if(i<0 or al==q[0][2][i])and(j<0 or br==q[1][2][j])}
   assert good;done.update(good)
 print('host',t,'certificates per core',dict(stats),'strict coverage',len(done),'/ 324',flush=True)
 assert done==cells,(t,len(cells-done))
def main(w,single,isol):
 # Upstream's ticket-only mode checks signed-source consistency, the 16 physical isomorphism classes and the 12 missing witnesses.
 subprocess.run([sys.executable,'-IBu',str(isol/'verify.py'),'--workdir',str(w),'--single',str(single),'--ticket-only'],check=True)
 os.chdir(w);subprocess.run(['g++','-std=c++17','-O3',str(H/'arc.cpp'),'-o','arc'],check=True)
 with open('arc.raw','wb')as o:subprocess.run(['./arc','columns.raw','single.dat'],stdout=o,check=True)
 f=maskfile('arc.raw');assert set(f)==set(range(16));bs=list(boards());p=proofs()
 assert set(z[0]for z in p)==set(CH)
 for t in CH:check(t,f[t],*bs[t],p)
 print('PASS: no far light ordinary 016 pair; all 16 physical ticket-host orbits are closed.',flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--single',default=H.parent/'2027-01-01-strong-fano-far-single-signatures');p.add_argument('--isolated',default=H.parent/'2027-01-01-far-fano-owner-strong-isolated');p.add_argument('--workdir');a=p.parse_args();up=Path(a.single).resolve();isol=Path(a.isolated).resolve()
 if a.workdir:main(Path(a.workdir).resolve(),up,isol)
 else:
  with tempfile.TemporaryDirectory()as d:main(Path(d),up,isol)
