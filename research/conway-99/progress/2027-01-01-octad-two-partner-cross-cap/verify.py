"""Integer-only full replay.  The optional first argument supplies standard
output of the sibling charts.cpp enumerator; by default it is compiled/run.
Zhang, Yongxian."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import json,subprocess,hashlib,sys
HERE=Path(__file__).resolve().parent
def bits(m):return [i for i in range(m.bit_length()) if m>>i&1]
def pop(m):return m.bit_count()
def match():
 for j in (1,2,3):
  k,l=[n for n in (1,2,3) if n!=j]
  yield ((0,j),(k,l))
def lift(line):
 i,j,*v=map(int,line.split());old=v[:16];ds=v[16:]
 assert len(ds)==20 and all(pop(x)==4 for x in ds)
 one=[]
 for a,b in product(range(8),range(8,16)):
  w=1<<a|1<<b;n=2-sum((d&w)==w for d in ds)
  assert 0<=n<=2;one += [w]*n
 assert len(one)==48
 D=old+ds+one+[0]*15
 return (i,j),D
def frames(D):
 def halves(S):
  pool=[i for i in range(16,36) if pop(D[i]&S)==2]
  for Q in combinations(pool,4):
   if all(sum(D[x]>>k&1 for x in Q)==2 for k in bits(S)):yield Q
 for t,k in product((0,4),(0,1)):
  O=3855<<t;A=(3<<t)|(3<<(8+t+2*k));B=O^A;U=bits(O^65535)
  for X,Y in product(halves(B),halves(A)):
   if any(sum(D[v]>>u&1 for v in X+Y)!=2 for u in U):continue
   if any(sum(D[v]>>u&1 for v in Y)-sum(D[v]>>u&1 for v in X)!=pop(D[u]&B)-pop(D[u]&A) for u in U):continue
   sel=X+Y
   for pp,qq in product(match(),repeat=2):
    g=[D[u]|sum((D[w]>>u&1)<<(16+j) for j,w in enumerate(sel)) for u in range(16)]+[D[v] for v in sel]
    for off,pm in [(16,pp),(20,qq)]:
     for a,b in pm:
      g[off+a]|=1<<(off+b);g[off+b]|=1<<(off+a)
    if any(pop(g[u]&g[v])+(g[u]>>v&1)>2 for u in range(16,24)for v in range(u)):continue
    ext=Counter(D[v] for v in range(16,99) if v not in sel)
    assert sum(ext.values())==75
    yield g,ext,A,B
def system(g,ext,A,B):
 # First coordinates: one count per observed original 16-root row profile;
 # then the upper triangular entries on 24 roots involving at least one new root.
 keys=sorted(ext);n=len(keys)
 pairs=[(u,v) for u in range(16,24) for v in range(u+1)]
 tar=[ext[r]for r in keys]+[14-pop(g[u]) if u==v else 2-(g[u]>>v&1)-pop(g[u]&g[v]) for u,v in pairs]
 choices=[0]+[(1<<a)|(1<<b) for a,b in combinations(range(16,24),2)]
 E=[]
 for j,r in enumerate(keys):
  for s in choices:
   if pop(s&0xF00000)-pop(s&0x0F0000)!=pop(r&B)-pop(r&A):continue
   m=r|s
   if any(pop(m&K)+(m>>i&1)>2 for i,K in enumerate(g)):continue
   E.append([j]+[n+k for k,(u,v) in enumerate(pairs) if m>>u&1 and m>>v&1])
 return tar,E
def ident(g,ext,A,B):
 return hashlib.sha256(repr((tuple(g),tuple(sorted(ext.items())),A,B)).encode('ascii')).hexdigest()
def generated():
 with TemporaryDirectory() as td:
  p=Path(td)/'charts'
  subprocess.run(['c++','-O2','-std=c++17',str(HERE/'charts.cpp'),'-o',str(p)],check=True)
  return subprocess.check_output([str(p)],text=True).splitlines()
def go(lines,price):
 C=Counter();F=Counter();seen=set();ncol=0;gap=None
 for s in lines:
  ij,D=lift(s);C[ij]+=1
  for g,e,A,B in frames(D):
   F[ij]+=1;key=ident(g,e,A,B);seen.add(key)
   b,T=system(g,e,A,B)
   z=price(key,b,T)
   for col in T:assert sum(z.get(j,0) for j in col)>=0
   d=-sum(b[j]*coef for j,coef in z.items())
   assert d>0;ncol+=len(T);gap=d if gap is None else min(d,gap)
 print('chart counts',sorted(C.items()))
 print('24-root surviving preliminary frames',sorted(F.items()))
 print('totals charts / frames / unique prices / columns / minimum strict gap',sum(C.values()),sum(F.values()),len(seen),ncol,gap,flush=True)
 return (tuple(C.get((i,j),0) for i in range(4) for j in range(i,4)),tuple(F.get((i,j),0) for i in range(4)for j in range(i,4)),len(seen),ncol,gap),seen
if __name__=='__main__':
 prices=json.loads((HERE/'prices.json').read_text())
 def rd(k,b,T):
  a=prices[k];assert all(type(j)==int and 0<=j<len(b) and type(c)==int for j,c in a)
  return dict(a)
 h,S=go(Path(sys.argv[1]).read_text().splitlines() if len(sys.argv)>1 else generated(),rd)
 assert set(prices)==S

 assert h==((26,32,2,81,26,2,81,1,4,477),(0,0,0,24,0,0,24,4,0,166),218,80406,1)
 print('COMPLETE: integer certificates exclude every full-cross second partner.')
