"""Exact degree/codegree budgets and integer prices. No optimizer is invoked."""
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import base64,hashlib,json,subprocess,tempfile,zlib
P=Path(__file__).resolve().parent
assert hashlib.sha256((P/'cores.json').read_bytes()).hexdigest()=='1725f9d37c8befe2ac0491aee1aeb5f8f485ded0084ec0f00b1df6764140dd0d'
C=json.loads((P/'cores.json').read_text())
files=sorted(P.glob('prices.*.b64'),key=lambda p:int(p.name.split('.')[1]))
cert=json.loads(zlib.decompress(base64.b64decode(''.join(p.read_text().strip() for p in files))))
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'stars';subprocess.run(['c++','-std=c++17','-O2',str(P/'stars.cpp'),'-o',str(exe)],check=True)
 s=subprocess.run([str(exe)],input=' '.join(str(y)for a in C for y in a),text=True,check=True,capture_output=True).stdout
dom=[[]for ci in C]
for line in s.splitlines(): i,m=map(int,line.split());dom[i].append(m)
exc={(24,m)for m in (50905,53973,60305,76722,81250,92467,108963,117425,123539)}
gaps=[None,None];ncol=0;cases=0;small=0
for ci,a in enumerate(C):
 a=[r<<9 for r in a]+[sum((r>>j&1)<<i for i,r in enumerate(a))for j in range(9)];pairs=list(combinations_with_replacement(range(18),2));ei={p:i+1 for i,p in enumerate(pairs)}
 rhs=[81]+[10 if i==j else 2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()for i,j in pairs]+[1];cand=[]
 for h in range(4):
  opts=[list(combinations(range(off,off+9),h))for off in (0,9)]
  for p,m in product(*opts):
   ii=p+m;q=sum(1<<j for j in ii);rr=[0]+[ei[b]for b in combinations_with_replacement(ii,2)]
   if any(rhs[j]==0 for j in rr)or any((v&q).bit_count()+(q>>i&1)>2 for i,v in enumerate(a)):continue
   if h==3:rr.append(len(rhs)-1)
   cand.append((q,rr))
 assert [m for m,d,y in cert[ci]]==dom[ci]
 for m,d,y in cert[ci]:
  assert type(d)==int and d>0
  b=dict(y);assert len(b)==len(y)and all(type(i)==type(w)==int and 0<=i<len(rhs)for i,w in y)
  Y=[b.get(i,0)for i in range(len(rhs))];assert Y[-1]<=0
  val=sum(i*j for i,j in zip(Y,rhs));f=int((ci,m)in exc);g=val-(4 if f else 6)*d;assert g>0
  assert all(sum(Y[j]for j in rr)<=d*((m&q).bit_count()%2)for q,rr in cand)
  gaps[f]=g if gaps[f]is None else min(gaps[f],g);ncol+=len(cand);cases+=1;small+=f
print('PASS partitions',26*((1<<17)-1),'integer priced',cases,'ordinary',cases-small,'exceptions',small,'priced columns',ncol,'minimum gaps',gaps)
assert (cases,small)==(3233,9)
