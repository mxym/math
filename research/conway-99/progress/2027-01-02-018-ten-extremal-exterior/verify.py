from pathlib import Path
import sys,tempfile,subprocess,json,hashlib
from collections import Counter
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from station import board,flags,extend,loc,P,N,BIT
up=Path(sys.argv[1]).resolve()
src=(up/'verify.py').read_bytes();cat=(up/'cat18.cjs').read_bytes()
assert hashlib.sha256(src).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
assert hashlib.sha256(cat).hexdigest()=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
env={};exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(up/'verify.py'),'exec'),env)
with tempfile.TemporaryDirectory()as td:
 subprocess.run(['node',str(up/'cat18.cjs')],cwd=td,check=True)
 data=json.loads((Path(td)/'core18.json').read_text());assert len(data)==26
A=env['core'](data[13]);U=env['halves'](A);h=U[0][0];assert h==19991
from itertools import combinations
perm=[17,14,13,15,16,12,9,11,10,6,8,7,5,2,1,3,4,0]
def pm(m):return sum(1<<perm[i] for i in loc(m))
assert all(pm(A[i])==A[perm[i]]for i in range(18)) and pm(U[0][0])==U[4][0] and pm(P)==N
fours=set()
for c in combinations(range(len(U)),4):
 if not all(env['compat'](A,U[i],U[j])for i,j in combinations(c,2)):continue
 for i,j,k in combinations(c,3):
  m=U[i][0]&U[j][0]&U[k][0]
  if any(not (A[x]>>y&1)for x in loc(m&P)for y in loc(m&N)):break
 else:fours.add(c)
assert fours==set(combinations([0,1,3,4,5],4))
_,_,_,ds,_,_,_=env['setups'](A);fs=[0]+[(1<<i)|(1<<j)for i in range(9)for j in range(9,18)]+ds
charts=[list(f)+list(g)for f,g in env['charts'](A,h)]
def digest(a):return hashlib.sha256(' '.join(map(str,a)).encode()).hexdigest()
charts={digest(c):c for c in charts}
assert len(charts)==224
prs={}
for f in sorted(HERE.glob('receipts-*.jsonl')):
 for line in f.read_text().splitlines():
  d,q=json.loads(line);assert d not in prs;prs[d]=q
assert prs.keys()==charts.keys()
cnt=Counter()
def certify(B,pre,q):
 need,m3,vals,tr=flags(B,h,fs,pre);assert m3>=0
 assert set(q) in ({'P'},{'P','E'},{'R','F'})
 cnt['max vertices']=max(cnt['max vertices'],len(B))
 if 'R'in q:
  r=int(q['R']);assert need[r]>0
  ch=[v for v in vals if r&v==r];assert set(map(str,ch))==set(q['F'])
  for v in ch:certify(extend(B,v),vals,q['F'][str(v)])
  cnt['branch']+=1;return
 for v,rec in q.get('E',[]):
  assert v in vals
  certify(extend(B,v),vals,rec);vals.remove(v);cnt['veto']+=1
 pr=q['P'];ub=0
 for m,c in pr:
  assert type(m)==type(c)==int and c
  if m==-1:assert c>=0;ub+=m3*c
  elif m in need:ub+=need[m]*c
  else:assert c>0 and 0<=m<(1<<len(B))and BIT(m)==3;ub+=c
 assert ub<0
 for v in vals:assert sum(c for m,c in pr if (m==-1 and tr[v])or(m>=0 and m&v==m))>=0
 cnt['prices']+=1;cnt['terms']+=len(pr);cnt['columns']+=len(vals)
for j,(d,c)in enumerate(charts.items()):
 certify(board(A,h,c),None,prs[d]);cnt['charts']+=1
 if j%32==31:print(j+1,dict(cnt),flush=True)
print('PASS excluded all 224, degree at most four:',dict(cnt))
