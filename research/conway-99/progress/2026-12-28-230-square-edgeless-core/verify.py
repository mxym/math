from pathlib import Path
import json,hashlib,sys
from core import group,base,parse
def main():
 input,ledger=map(Path,sys.argv[1:]);s=ledger.read_bytes();assert hashlib.sha256(s).hexdigest()=='8a0b456ef176220b981d39ef1dd6d5c68c72f54805cd398dd9cface4359bd1e0'
 lines=s.decode().splitlines();groups=group(lines);assert len(lines)==3872 and len(groups)==211
 with input.open() as f:f.readline();n,*ms=map(int,f.readline().split())
 assert n==len(ms)==113
 bank=json.loads(Path(__file__).with_name('prices.json').read_text());cert=bank['cert'];op=bank['open'];assert len(cert)==94 and len(op)==117 and set(groups)==set(op)|set(map(int,cert)) and not(set(op)&set(map(int,cert)))
 l=[]
 for i,(p,gap) in cert.items():
  U,R=base(parse(lines[int(i)]),ms);a=[0]*len(U);v=0;price=dict(p)
  for j,(row,rhs) in enumerate(R):
   coeff=price.pop(j,0)
   if coeff:
    v+=coeff*rhs
    for k,u in row.items():a[k]+=coeff*u
  assert not price
  G=sum(m*min(0,z) for m,z in zip(U,a))-v
  assert G==gap and G>0;l.append(G)
 print('PASS: 3872 labelled boards, 211 common native cores, 94 strict integral separators, min gap',min(l),'remaining 117; covered ledgers',sum(len(groups[int(i)]) for i in cert))
if __name__=='__main__':main()

