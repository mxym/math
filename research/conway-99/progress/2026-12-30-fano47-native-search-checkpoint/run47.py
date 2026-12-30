
import subprocess,hashlib,pathlib,json,sys,os
P=pathlib.Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
C=dict((int(r.split()[0]),int(r.split()[1])) for r in (P/'catalog40.tsv').read_text().splitlines())
RR={}
for file in P.glob('rank-*.ok'):
 for r in file.read_text().splitlines():
  t,g,m,k,s=map(int,r.split());assert C[t]==g;RR[t]=k,s
assert len(RR)==81142
A=sha(P/'marked47.cpp')
g0,g1,jb=map(int,sys.argv[1:]);S=P/'runs47';S.mkdir(exist_ok=True)
for lo in range(g0,g1,jb):
 hi=min(lo+jb,g1);d=S/('%05d-%05d'%(lo,hi));d.mkdir(exist_ok=True)
 def rd():
  D=list(map(lambda r:list(map(int,r.split())),(d/'rows.tsv').read_text().splitlines()));exp={(t,m)for t in range(lo,hi)for m in ([0,4]if RR[t]==(36,-1)else [0])}
  assert {(t,m)for t,g,r,s,m,n,ij,k in D}==exp and len(D)==len(exp)
  assert all(C[t]==g and RR[t]==(r,s) for t,g,r,s,m,n,ij,k in D)
  return dict(src=A,start=lo,stop=hi,rows=len(D),reached=sum(v[-1]for v in D),sha=sha(d/'rows.tsv'),details=sha(d/'leaves.log'))
 if (d/'receipt.json').exists():
  assert rd()==json.loads((d/'receipt.json').read_text());continue
 with (d/'tmp.rows').open('wb')as stdout,(d/'tmp.log').open('wb')as stderr:
  subprocess.run([P/'marked47',str(lo),str(hi)],stdout=stdout,stderr=stderr,cwd=P,check=True)
 (d/'tmp.rows').replace(d/'rows.tsv');(d/'tmp.log').replace(d/'leaves.log');q=rd();(d/'tmp.json').write_text(json.dumps(q,sort_keys=True)+'\n');(d/'tmp.json').replace(d/'receipt.json');print(q,flush=True)

