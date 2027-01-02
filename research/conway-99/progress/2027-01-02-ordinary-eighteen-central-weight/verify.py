"""Zhang, Yongxian. All arithmetic, including the upstream marked-vertex prices, is over the integers."""
from pathlib import Path
import sys,json,argparse,hashlib
P=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--up',type=Path,default=P.parent/'2027-01-02-ordinary-eighteen-edge-ledger');a=p.parse_args();D=a.up.resolve();sys.path.insert(0,str(D))
assert __debug__
for ln in (D/'SEALED.sha256').read_text().splitlines():
 h,n=ln.split();assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h
assert hashlib.sha256((D/'SEALED.sha256').read_bytes()).hexdigest()=='3f80ef3830c3b77bfc740489ab4a36ebbd2fa257cf56a291da7e9fb9d071adea'
import model
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('upstream_ledger_verify',D/'verify.py');u=module_from_spec(s);s.loader.exec_module(u);u.main()
stock=json.loads((D/'root-prices.json').read_text());cases=[]
for f in stock['shards']:cases+=json.loads((D/f).read_text())
cs=[z for z in cases if z['finish']is None];data=json.loads((P/'prices.json').read_text());assert len(cs)==len(data['cases'])==42
w=(-5,-5,-3,3,-3,3,5);cnt=0;gap=10**20
for c,z in zip(cs,data['cases'],strict=True):
 k=c['k'];assert k==z['k'];orig=sorted({x[:6]for x in model.possible(*k)if x[0]<=6 and not x[6]})
 gone={i for i,j in c['remove']};S=[v for i,v in enumerate(orig)if i not in gone]
 for i,j in z['extra']:
  x=orig[i];assert x in S;gap=min(gap,u.verify(data['prices']['28'][j],*model.rooted(k,S,x)));S.remove(x);cnt+=1
 X,T=model.rooted(k,S,None);rr=[v+(w[x[0]],)for x,v in zip(S,X[:-1],strict=True)]+[X[-1]+(0,),(0,)*15+(1,)];gap=min(gap,u.verify(data['prices']['16'][z['close']],rr,T+(110,)))
assert cnt==94 and gap>0
for m in range(7):
 for n in range(7):
  Q=(56-9*(m+n))*25+9*(m*m+n*n)
  if Q>=0:assert (m+n<=7 and w[m]+w[n]<=6*int(m==n==3))
print(f'PASS: {len(cs)} budgets, {cnt} new integer marked exclusions, min gap {gap}; one-family weight >=111, two orthogonal coherent eighteen-families have >=37 joint 3+3 sites.')
