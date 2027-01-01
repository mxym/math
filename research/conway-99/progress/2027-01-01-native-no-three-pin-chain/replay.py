"""Rebuild every root and verify nonnegative-integer obstructions, no solver required."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from domain import *
from project import calc,Invalid
from canonical import sig
ISO={43,50,57,59}

def load(stage,sub):
 ans={};bank={}
 parts=sorted(HERE.glob('receipt-%s-*.json'%stage));assert parts
 for path in parts:
  for row in json.loads(path.read_text()):
   tag,key,value=row
   if tag=='p':
    key=tuple(key);assert key not in bank;bank[key]=value
   else:
    assert tag=='r';k=tuple(key)
    if k[0]not in sub:continue
    assert k not in ans;ans[k]=tuple(value)if isinstance(value,list)else value
 return ans,bank

def check(ledger,key,b,O,tally):
 ans,bank=ledger
 value=ans.pop(key)
 if value is None:return False
 if value=='P':
  assert propagate(b,O);tally['interval']+=1;return True
 w=bank[value];z=[0]*len(b)
 for i,x in w:
  assert 0<=i<len(z) and z[i]==0 and x!=0;z[i]=x
 assert sum(t*x for t,x in zip(z,b))<0
 assert all(sum(z[i]for i in c)>=0 for c in O)
 tally['prices']+=1;tally['terms']+=len(w);return True

def census(part):
 cert=[load(s,part)for s in (24,25,33)]
 stats=Counter()
 for i,pa in enumerate(anchored()):
  if i not in part:continue
  G=board(True,pa);old=pre(G);hs=trace(G);c=Counter();seen=set()
  for j,(cc,h0)in enumerate((cc,h)for cc in marks(G)for h in hs if tuple(h[t]for t in cc)==(3,1,3)):
   c['24']+=1
   if check(cert[0],(i,j),*matrix(G,cc,h0,old),c):continue
   c['pass24']+=1
   for I,m in enumerate(red_pins(G,cc,h0,old)):
    c['pin']+=1;valid=set()
    for t,(b,O,_,g,h,C,rr)in enumerate(system(G,cc,h0,m,old)):
     c['25']+=1
     if check(cert[1],(i,j,I,t),b,O,c):continue
     c['pass25']+=1;valid.add(rr)
    if not valid:continue
    for J,U in enumerate(inp(G,cc,h0,m,old[1])):
     if tuple(sorted(U[3]))not in valid:continue
     g,h,C,roles,edge,_,_=U;hh=h+tuple(t for t,r in roles);H=[mk(t for t,v in enumerate(hh)if v==u)for u in range(2)]
     try:pm,qp=(calc(g,C,sg)for sg in (0,1))
     except Invalid:c['base-bad']+=1;continue
     sol,nd=actual(*U,cap=10**7);assert nd<=10**7
     for n,S in enumerate(sol):
      c['raw']+=1;q=build(g,edge,S)
      if not q:continue
      c['physical']+=1
      if i in ISO:
       code=sig(q,C,H,P,M)
       if code in seen:c['duplicate']+=1;continue
       seen.add(code)
      if not pm(S,edge):continue
      c['minus']+=1
      if not qp(S,edge):continue
      c['both']+=1
      b,O=sys33(q,C,H,old[1]);assert check(cert[2],(i,j,I,J,n),b,O,c)
  stats+=c;print(i,dict(c),flush=True)
 assert all(not ann for ann,_ in cert)
 if len(part)==60:assert (stats['24'],stats['pass24'],stats['pin'],stats['25'],stats['pass25'])==(703,96,194,347,75)
 print('PASS' if len(part)==60 else 'PARTIAL',dict(stats),flush=True)
if __name__=='__main__':census(set(map(int,sys.argv[1:]))if len(sys.argv)>1 else set(range(60)))
