"""Integer-only full replay.  The optional first argument supplies standard
output of the sibling charts.cpp enumerator; by default it is compiled/run.
Zhang, Yongxian."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import json,subprocess,hashlib,sys,itertools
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
def generated():
 with TemporaryDirectory() as td:
  p=Path(td)/'charts'
  subprocess.run(['c++','-O2','-std=c++17',str(HERE/'charts.cpp'),'-o',str(p)],check=True)
  return subprocess.check_output([str(p)],text=True).splitlines()
def frames(D,k,E):
 for t,i in itertools.product((0,4),(0,1)):
  O=3855<<t;U=65535^O;A=(3<<t)|(3<<(8+t+2*i));B=O^A
  def h(S):
   cand=[u for u in range(84) if not O>>u&1 and pop(D[u]&S)==2]
   assert len(cand)==10
   for L in itertools.combinations(cand,4):
    if any(sum(D[u]>>w&1 for u in L)!=2 for w in bits(S)):continue
    KK=sum(u<16 for u in L); e=sum(pop(D[u]&U) for u in L)
    if KK>k or e>E:continue
    yield L,KK,e
  for (X,k0,e0),(Y,k1,e1) in itertools.product(h(B),h(A)):
   if k0+k1!=k or e0+e1!=E:continue
   assert not set(X)&set(Y)
   sel=X+Y;old=set(w for w in sel if w<16)
   good=True
   for w in bits(U):
    xp=sum(D[v]>>w&1 for v in X);yn=sum(D[v]>>w&1 for v in Y)
    if xp+yn not in ((1,) if w in old else (0,2)):good=False;break
    if 3*((w in X)-(w in Y))-(xp-yn)!=pop(D[w]&B)-pop(D[w]&A):good=False;break
   if not good:continue
   new=[w for w in sel if w>=16]; roots=list(range(16))+new;idx={v:i for i,v in enumerate(roots)}
   xx=sum(1<<idx[u]for u in X);yy=sum(1<<idx[u]for u in Y)
   for pp,qq in itertools.product(match(),repeat=2):
    g=[D[u]|sum((D[w]>>u&1)<<(16+j) for j,w in enumerate(new)) for u in range(16)]+[D[v] for v in new]
    for S0,mm in [(X,pp),(Y,qq)]:
     for aa,bb in mm:
      a,b=idx[S0[aa]],idx[S0[bb]]
      g[a]|=1<<b;g[b]|=1<<a
    if any((g[u]&65535)!=D[roots[u]] for u in range(len(g))):continue
    if any(pop(g[idx[u]]&(xx|yy))!=1 for u in sel):continue
    if any(pop(g[u]&g[v])+(g[u]>>v&1)>2 for u in range(16,len(g)) for v in range(u)):continue
    ext=Counter(D[q] for q in range(16,99) if q not in sel)
    yield g,ext,A,B,xx,yy
def system(g,ext,A,B,X,Y):
 keys=sorted(ext);n=len(keys);new=X|Y
 pairs=[(u,v)for u in range(16,len(g))for v in range(u+1)]
 target=[ext[r]for r in keys]+[14-pop(g[u]) if u==v else 2-(g[u]>>v&1)-pop(g[u]&g[v])for u,v in pairs]
 choices=[0]+[(1<<a)|(1<<b)for a,b in itertools.combinations(bits(new),2)]
 cols=[]
 pms=[1<<a|1<<b for a,b in pairs]
 for j,r in enumerate(keys):
  for s in choices:
   if s&65535!=r&new&65535 or pop(s&Y)-pop(s&X)!=pop(r&B)-pop(r&A):continue
   m=r|s
   if any(pop(m&h)+(m>>i&1)>2 for i,h in enumerate(g)):continue
   cols.append([j]+[n+l for l,h in enumerate(pms) if h&m==h])
 return target,cols
def ident(g,e,A,B,X,Y):
 return hashlib.sha256(repr((tuple(g),tuple(sorted(e.items())),A,B,X,Y)).encode('ascii')).hexdigest()
def go(lines,k,E,expect):
 path=HERE/('partner-price-%d-%d.json'%(k,E))
 P=json.loads(path.read_text()) if path.exists() else {}
 F=Counter();C=Counter();seen=set();ncol=0;mg=None
 for line in lines:
  ij,D=lift(line);C[ij]+=1
  for g,e,A,B,X,Y in frames(D,k,E):
   assert len(g)==24-k and sum(e.values())==99-len(g)
   assert all(not(g[i]>>i&1) and all((g[i]>>j&1)==(g[j]>>i&1) for j in range(i))for i in range(len(g)))
   assert all(pop(g[v]&(X|Y))==1 for v in bits(X|Y))
   F[ij]+=1;h=ident(g,e,A,B,X,Y);seen.add(h)
   b,T=system(g,e,A,B,X,Y)
   row=P[h];z=dict(row);assert len(row)==len(z) and all(type(j)==int and type(v)==int and 0<=j<len(b)for j,v in row)
   assert all(sum(z.get(j,0)for j in col)>=0 for col in T)
   gap=-sum(b[j]*v for j,v in row);assert gap>0
   mg=gap if mg is None else min(mg,gap);ncol+=len(T)
 order=[(i,j)for i in range(4)for j in range(i,4)]
 assert [C[x]for x in order]==[26,32,2,81,26,2,81,1,4,477]
 assert ([F[x]for x in order],len(seen),ncol,mg)==expect
 assert set(P)==seen
 print('k,E',k,E,'charts',sum(C.values()),'frames',sum(F.values()),'unique',len(seen),'columns',ncol,'gap',mg,flush=True)
if __name__=='__main__':
 lines=generated()
 go(lines,1,15,([0]*10,0,0,None))
 go(lines,1,11,([2,0,0,26,2,0,26,0,0,0],28,16958,1))
 go(lines,0,12,([0,0,0,80,0,0,80,0,0,698],338,345430,1))
 print('PASS matching-octad sibling bounds.')
