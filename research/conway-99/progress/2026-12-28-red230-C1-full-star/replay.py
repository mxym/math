"""Direct independent integer verification for all marked four-station red contacts."""
import collections,hashlib,itertools,json,os,runpy,subprocess,tempfile
from pathlib import Path
D=Path(__file__).resolve().parent
sh=runpy.run_path(str(D/'shape.py'));pc=int.bit_count
def mask(v):return sum(1<<i for i in v)
def cells(B,P,N):
 p=[a for a in itertools.combinations(P,2)if pc(B[a[0]]&B[a[1]]&mask(N))==1]
 q=[a for a in itertools.combinations(N,2)if pc(B[a[0]]&B[a[1]]&mask(P))==1]
 rows={0}|{mask((x,y))for x in P for y in N}|{mask((*x,*y))for x in p for y in q}
 assert len(rows)==129;return rows
def prices(B,h,price):
 F,G=h[8:24],h[24:40];S=mask(F)&mask(G);p,q=h[:2];assert pc(S)==4
 Q=lambda i,j:14-pc(B[i])if i==j else 2-(B[i]>>j&1)-pc(B[i]&B[j])
 ix=lambda i,j:i*(i+1)//2+j
 c,l=price;w=dict(l);req=71*c+sum(w.get(ix(i,j),0)*Q(i,j)for i in range(28)for j in range(i+1));assert req<0
 anypos=[mask(j for j in range(28)if not Q(i,j))for i in range(28)]
 P=cells(B,F[:8],F[8:]);N=cells(B,G[:8],G[8:]);m=set();cost=None
 for a in P:
  for b in N:
   if(a^b)&S:continue
   z=a|b
   if(z>>p)&(z>>q)&1:continue
   if any((z>>i&1 and z&anypos[i])or pc(z&B[i])>2-(z>>i&1)for i in range(28)):continue
   ids=[i for i in range(28)if z>>i&1];v=c+sum(w.get(ix(i,j),0)for k,i in enumerate(ids)for j in ids[:k+1]);assert v>0;m.add(z);cost=v if cost is None else min(cost,v)
 assert m;return len(m),cost,-req
def main():
 # Complete independent 8! row-permutation test for signed automorphisms.
 e=sh['edge'];R=range(8);S=range(8,16);cols={tuple(e(i,j)for i in R):j for j in S};grp=set()
 for p in itertools.permutations(R):
  t=[]
  for col in S:
   n=[0]*8
   for j in R:n[p[j]]=e(j,col)
   t.append(cols.get(tuple(n)))
  if None not in t:grp.add(p+tuple(t))
 assert grp==set(map(tuple,sh['D']))and len(grp)==8
 ns=sh['output']();assert len(ns)==228
 pref=''.join(' '.join(map(str,l))+'\n'for l in ns).encode()
 with tempfile.TemporaryDirectory()as tmp:
  dat=[]
  for bin,args in [('scan',['-1','0','1','boards']),('alternate',[])]:
   path=Path(tmp)/bin;subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(D/(bin+'.cpp')),'-o',str(path)],check=True)
   q=subprocess.run([str(path),*args],input=pref,check=True,capture_output=True);lines=q.stdout.decode().splitlines()
   assert len(lines)==len(set(lines))==4419;dat.append(set(lines))
  assert dat[0]==dat[1];rows=dat[0]
 bank=json.loads((D/'prices.json').read_text());used=set();ct=collections.Counter();paid=[]
 for line in sorted(rows):
  k,*B=map(int,line.split());h=ns[k];p,q,t,x=h[:4];F,G=h[8:24],h[24:40]
  f=[int(i in F[:8])-int(i in F[8:])for i in range(28)];g=[int(i in G[:8])-int(i in G[8:])for i in range(28)]
  dv=lambda u,i:3*(i==u)-int(B[u]>>i&1)
  W=[dv(p,i)+dv(q,i)-f[i]-g[i]for i in range(28)];assert all(abs(v)<=1 for v in W)and W.count(1)==4
  e=sum(B[i]>>j&1 for i in range(28)for j in range(i)if W[i]==W[j]==1)
  d=(B[t]>>p&1)+(B[t]>>q&1);ct[d,e]+=1
  if d==1:
   s=hashlib.sha256(line.encode()).hexdigest();assert s in bank;used.add(s);paid.append(prices(B,h,bank[s]))
 assert used==set(bank)and ct=={(1,1):4,(2,0):4415}
 print('PASS: 228 templates, 83 with complete boards; two complete 4419-board enumerations agree. (one cross,one positive edge): 4; (both crosses,zero positive edges): 4415.')
 print('Four rejected cases (number of admissible columns, min positive column, negative demand magnitude):',paid)
 print('Every actual red/one-opposition receipt has two agreement crosses and an independent positive shore on its genuine 230.')
if __name__=='__main__':main()
