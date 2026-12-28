from pathlib import Path
import argparse,json,hashlib,runpy
from collections import Counter
def validate(data,U,R,h):
 lo=[0]*len(U);hi=U.copy();gaps=[];nsplit=0
 def price(y,lo,hi,extra=None):
  assert len(y)==len(dict(y));coef=[0]*len(lo);b=0
  for t,c in y:
   assert type(t)==type(c)==int and c and 0<=t<len(R)+int(extra is not None)
   if t==len(R):row,rhs=extra
   else:row,rhs=R[t]
   b+=c*rhs
   for v,s in row.items():coef[v]+=c*s
  lower=sum(c*(l if c>=0 else u) for c,l,u in zip(coef,lo,hi));assert lower>b,(lower,b)
  gaps.append(lower-b)
 for T,y in h['cuts']:
  assert len(set(T))==len(T) and all(hi[i]>0 for i in T)
  # Assume at least one selected integral site; nonnegative surplus z=sum_T x−1.
  mx=sum(hi[i] for i in T)-1;assert mx>=0
  C=Counter(T);C[len(hi)]=-1;price(y,lo+[0],hi+[mx],(C,1))
  for i in T:hi[i]=0
 def test(tree,lo,hi):
  nonlocal nsplit
  if tree[0]=='P':price(tree[1],lo,hi);return
  kind,i,s,L,H=tree;assert kind=='S' and 0<=i<len(hi) and lo[i]<=s<hi[i]
  nsplit+=1;up=hi.copy();up[i]=s;low=lo.copy();low[i]=s+1
  test(L,lo,up);test(H,low,hi)
 test(h['tree'],lo,hi)
 assert h['count'][0]==2*nsplit+1 and h['count'][1]==nsplit+1
 return nsplit,len(gaps),min(gaps)
def main():
 pp=argparse.ArgumentParser();pp.add_argument('first',type=Path,help='directory of paired 136-ledger proof, containing verify.py');pp.add_argument('input',type=Path);pp.add_argument('ledgers',type=Path);pp.add_argument('prices',type=Path);pp.add_argument('--partial',action='store_true');a=pp.parse_args()
 base=runpy.run_path(str(a.first/'verify.py'));pr=json.loads(a.prices.read_text())
 assert hashlib.sha256(a.ledgers.read_bytes()).hexdigest()=='b213a945634494cd413d5ee1ea6ffd1c0cc419a81f91c81104857b44d24f6cc2'
 with a.input.open() as f:f.readline();N,*words=map(int,f.readline().split())
 assert N==len(words)==113
 before=json.loads((a.first/'prices.json').read_text());expect={str(i) for i in range(136)}-before.keys()
 if a.partial:assert pr.keys()<=expect
 else:assert pr.keys()==expect
 totals=[0,0];mg=None
 for t,ln in enumerate(a.ledgers.read_text().splitlines()):
  if str(t) not in pr:continue
  board=base['parse'](ln);U,R=base['rows'](board,words)
  s,p,g=validate(board,U,list(R),pr[str(t)]);totals[0]+=s;totals[1]+=p;mg=g if mg is None else min(g,mg)
  print(t,'PASS',s,'integer splits,',p,'strict row combinations, smallest gap',g)
 print('PASS',len(pr),'ledgers;',totals[0],'integer splits;',totals[1],'strict Farkas prices; min gap',mg)
if __name__=='__main__':main()
