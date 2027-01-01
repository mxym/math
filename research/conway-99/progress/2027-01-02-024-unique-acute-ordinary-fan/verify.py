from pathlib import Path
from itertools import combinations,product,permutations
import itertools,collections,os,sys,json,subprocess,tempfile,hashlib
p=Path(__file__).resolve().parent;up=Path(sys.argv[1]).resolve()
src=(up/'verify.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
assert hashlib.sha256((up/'cat18.cjs').read_bytes()).hexdigest()=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
ns={};exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(up/'verify.py'),'exec'),ns)
def rank(M):
 x=[list(s)for s in M];n=len(x);r=0;det=1;p=[]
 for j in range(n):
  i=next((i for i in range(r,n)if x[i][j]%7),None)
  if i is None:continue
  if i!=r:x[r],x[i]=x[i],x[r];det=-det
  z=x[r][j]%7;det=det*z%7;p.append(j)
  for u in range(r+1,n):
   m=x[u][j]*pow(z,-1,7)%7
   for v in range(j,n):x[u][v]=(x[u][v]-m*x[r][v])%7
  r+=1
 return r,det%7,p
def two(m):
 def at(i,j):
  if not i or not j:return 3 # h*h and h*q both 3 modulo 7
  if i==j:return 2
  if (i<=3)==(j<=3):return 1
  return 2 if m>>(3*(min(i,j)-1)+max(i,j)-4)&1 else 4
 A=[[at(i,j)for j in range(7)]for i in range(7)];r,d,v=rank(A)
 return r<6 or r==6 and rank([[A[i][j]for j in v]for i in v])[1]in (1,2,4)
def canon(m):
 return min(sum((m>>(3*u+v)&1)<<(3*i+j)for i,u in enumerate(a)for j,v in enumerate(b))for a in permutations(range(3))for b in permutations(range(3)))
good=collections.Counter(canon(m)for m in range(512)if two(m));assert good=={85:36,94:36}
tmp=tempfile.TemporaryDirectory();os.chdir(tmp.name)
subprocess.run(['node',str(up/'cat18.cjs')],check=True)
boards=[ns['core'](z)for z in json.loads(Path('core18.json').read_text())];hs=[ns['halves'](b)for b in boards]
cs=[];all3=0
for k,(B,V)in enumerate(zip(boards,hs)):
 for ix in combinations(range(len(V)),3):
  if not all(ns['compat'](B,V[i],V[j])for i,j in combinations(ix,2)):continue
  m=V[ix[0]][0]&V[ix[1]][0]&V[ix[2]][0]
  if any(not(B[u]>>v&1)for u in ns['loc'](m&511)for v in ns['loc'](m&(511<<9))):continue
  all3+=1
  A=[V[i][0]for i in ix];D=[a&b for a,b in combinations(A,2)]
  if not all(g.bit_count()==2 and (g&511).bit_count()==1 for g in D):continue
  assert all(B[u]>>v&1 for g in D for u,v in [ns['loc'](g)])
  cs.append((k,ix))
assert len(boards)==26 and all3==301 and cs==[(13,(2,3,6)),(23,(0,3,4)),(23,(1,2,5))]
gs=set();E=list(itertools.combinations(range(3),2))
for k,ix,*_ in cs:
 B=boards[k];Hs=[hs[k][i][0]for i in ix]
 for sw in (0,1):
  for H in itertools.permutations(Hs):
   groups=collections.defaultdict(list)
   for i in range(18):groups[int((i>=9)^sw),sum(((h>>i)&1)<<j for j,h in enumerate(H))].append(i)
   for a in itertools.product(*(list(itertools.permutations(groups[t]))for t in sorted(groups))):
    o=sum(map(list,a),[]);gs.add(tuple(sum(1<<j for j,y in enumerate(o)if B[x]>>y&1) for x in o))
print('board shapes',len(gs),flush=True)
assert len(gs)==512
with Path('tri024boards.dat').open('w')as f:
 print(len(gs),file=f)
 for B in sorted(gs):print(*B,file=f)
def labels(row):
 P=row[:6];M=row[6:]
 if any((P[i].bit_count()+M[i].bit_count())!=10 for i in range(6)):return
 old=[[((P[i]>>v)&1) for i in range(6)]for v in range(12)]+[[-((M[i]>>v)&1)for i in range(6)]for v in range(12)]
 for s in itertools.product((-1,1),repeat=6):
  qs=old[:]
  for k,(i,j) in enumerate(E+[(u+3,v+3)for u,v in E]):
   r=[0]*6;r[i]=s[k];r[j]=-s[k];qs.append(r)
  li=85;le=[]
  for i in range(3):
   for j in range(3):
    if (li>>(3*i+j))&1:
     a=len(qs)
     for b in (-1,1):
      r=[0]*6;r[i]=b;r[j+3]=-b;qs.append(r)
     le.append((a,a+1))
  for i in range(6):
   for t in (-1,1):
    num=8-sum(r[i]==t for r in qs)
    for _ in range(max(0,num)):
     r=[0]*6;r[i]=t;qs.append(r)
  if len(qs)!=46 or any(sum(w[i]==a for w in qs)!=8 for i in range(6)for a in (-1,1)):continue
  fs=[];ids=[]
  for v,r in enumerate(qs):
   h=(1 if v<12 else -1)if v<24 else 0;fs.append(r+[r[k+i]+r[k+j]-h for k in (0,3)for i,j in E]+[sum(r[k:k+3])-h for k in (0,3)])
  if any(abs(t)>1 for f in fs for t in f):continue
  for k in (0,3):
   z=[i for i,g in enumerate(fs)if g[12+k//3]]
   if len(z)!=18:break
   key=lambda i:(int(fs[i][12+k//3]<0),sum((fs[i][j+k]!=0)<<j for j in range(3)),i)
   o=sorted(z,key=key)
   if collections.Counter(key(i)[:2] for i in o)!=collections.Counter({(a,b):1 if b in (3,5,6)else 2 for a in (0,1)for b in (1,2,4,3,5,6)}):break
   ids.append(o)
  if len(ids)!=2:continue
  req=set(le)
  for i in range(3):
   for j in range(3,6):
    x=[v for v in range(12)if fs[v][i] and fs[v][j]]
    y=[v for v in range(12,24)if fs[v][i] and fs[v][j]];req.update(itertools.product(x,y))
  for k in (0,3):
   for i,j in E:
    x=[v for v in range(24)if fs[v][i+k] and fs[v][j+k]];assert len(x)==2;req.add(tuple(x))
  yield ids,fs,req
def shore():
 S=[]
 for z in product(range(3),repeat=6):
  Q=[(7^(1<<i),1<<z[i])for i in range(3)]+[(1<<z[3+i],7^(1<<i))for i in range(3)]
  for i in range(3):
   for j in range(3):
    rem=2-sum((a>>i&1) and (b>>j&1)for a,b in Q);Q.extend([(1<<i,1<<j)]*max(0,rem))
  if len(Q)!=12:continue
  S.append(tuple(sum(((u>>i)&1)<<k for k,u in enumerate(A))for A in zip(*Q)for i in range(3)))
 return S
def core24(row):
 P=row[:6];M=row[6:]
 if any((a.bit_count()+b.bit_count())!=10 for a,b in zip(P,M)):return False
 A=[0]*24
 for i in range(3):
  for j in range(3,6):
   X=P[i]&P[j];Y=(M[i]&M[j])<<12
   assert X.bit_count()==Y.bit_count()==2
   for a in ns['loc'](X):A[a]|=Y
   for b in ns['loc'](Y):A[b]|=X
 for i in (0,3):
  for j,k in combinations(range(i,i+3),2):
   X=P[j]&P[k];Y=(M[j]&M[k])<<12
   assert X.bit_count()==Y.bit_count()==1
   for a in ns['loc'](X):A[a]|=Y
   for b in ns['loc'](Y):A[b]|=X
 return all((A[i]&A[j]).bit_count()<=2-((A[i]>>j)&1)for i,j in combinations(range(24),2)) and all((A[i]&S).bit_count()<=4 for a,b in zip(P,M)for S in [a|b<<12]for i in ns['loc'](S))
S=shore();assert len(S)==144 and len(set(S))==144
n=cores=0
with Path('inputs.dat').open('w')as f:
 for l,r in product(S,repeat=2):
  row=l+r
  if not core24(row):continue
  cores+=1
  for ids,fs,req in labels(row):
   n+=1;print(len(req),file=f)
   for z in ids:print(*z,file=f)
   for a in fs:print(*a,file=f)
   for a,b in sorted(req):print(a,b,file=f)
assert cores==132 and n==384,(cores,n)
subprocess.run(['g++','-std=c++17','-O2',str(p/'glue.cpp'),'-o','glue'],check=True)
with Path('inputs.dat').open()as f:g=subprocess.check_output(['./glue'],stdin=f,text=True).strip()
print('two-triangle join',g,flush=True);assert list(map(int,g.split()))==[384,384,56,0,0]
print('PASS: 512 to 72 to 2 signed matrices; 301 fans to 3; 512 marked 018 graphs; 144^2 to 132 to 384 to zero; at most one unit-024 ticket.')
