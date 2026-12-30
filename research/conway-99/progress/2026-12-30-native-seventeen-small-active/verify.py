from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
from functools import reduce
import json,runpy,sys,os,tempfile,subprocess
P=Path(__file__).resolve().parent
def mat(n,g):
 return [[22 if i==j else -5 if g>>(min(i,j)+max(i,j)*(max(i,j)-1)//2)&1 else 4 for j in range(n)]for i in range(n)]
def inv(H):
 n=len(H);a=[[F(x)for x in row]+[F(i==j)for j in range(n)]for i,row in enumerate(H)]
 for j in range(n):
  x=a[j][j];assert x>0;a[j]=[z/x for z in a[j]]
  for i in range(n):
   if i!=j and a[i][j]:
    f=a[i][j];a[i]=[x-f*y for x,y in zip(a[i],a[j])]
 a=[r[n:]for r in a];d=lcm(*(x.denominator for r in a for x in r));return d,[[int(x*d)for x in r]for r in a]
def add(n,g):
 H=mat(n,g);D,Q=inv(H);Y=[4]*n;z=[4*sum(row)for row in Q];last=0;hits=[]
 for k in range(1<<n):
  m=k^(k>>1)
  if k:
   i=(m^last).bit_length()-1;s=-9 if m>>i&1 else 9;Y[i]+=s;z=[v+s*r[i]for v,r in zip(z,Q)]
  last=m
  if sum(a*b for a,b in zip(z,Y))==22*D:hits.append((Y.copy(),z.copy()))
 return len(hits),sum(sum(a*b for a,b in zip(x[0],y[1]))in(4*D,-5*D)for x,y in combinations(hits,2))
def rel(H):
 n=len(H);H=[a.copy()for a in H];p=[];rows=[];C=set(range(n))
 while H:
  for i,v in enumerate(H):
   d=reduce(gcd,v)
   if d:H[i]=[x//d for x in v]
  k=next(((i,j)for i,v in enumerate(H)for j in sorted(C)if v[j]%2),None)
  if k is None:assert not any(any(q)for q in H);break
  i,j=k;a=H.pop(i);C.remove(j);p.append(j);rows.append(sum((x%2)<<t for t,x in enumerate(a)))
  H=[[a[j]*y-v[j]*x for x,y in zip(a,v)]for v in H]
 K=[]
 for m in range(1<<len(C)):
  w=sum((m>>t&1)<<j for t,j in enumerate(sorted(C)))
  for j,b in reversed(list(zip(p,rows))):
   if(w&b).bit_count()%2:w|=1<<j
  K.append(w)
 return K
def subcodes(H,W):
 K=rel(H);assert len(K)==4;A=[sum(1<<j for j,v in enumerate(r)if v==-5)for r in H];S=set()
 for x in range(1,1<<14):
  if x in K:continue
  L=sorted(K+[x^v for v in K])
  if all(t.bit_count()==8 and all(not((t&a).bit_count()%2)for a in A)for t in L[1:]):S.add(tuple(L))
 assert len(S)==2 and tuple(W)in S
 def mp(v,p):return sum((v>>i&1)<<j for i,j in enumerate(p))
 # Search a complete graph isomorphism in the second coloring with 14 labels in order.
 target=next(w for w in S if w!=tuple(W));f=[-1]*14
 def go(i,used):
  if i==14:return tuple(sorted(mp(v,f)for v in W))==target
  for j in range(14):
   if used>>j&1 or A[i].bit_count()!=A[j].bit_count()or any(H[i][k]!=H[j][f[k]]for k in range(i)):continue
   f[i]=j
   if go(i+1,used|(1<<j)):return True
  return False
 assert go(0,0);print('PASS inherited binary relation lists: two, related by',f)
def main(W,prior,deep):
 z=runpy.run_path(str(deep/'verify.py'));orb=runpy.run_path(str(deep/'orbit.py'));group=runpy.run_path(str(deep/'flow.py'))['group'];props=runpy.run_path(str(deep/'projection.py'))['props']
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-fsanitize=shift,signed-integer-overflow','-fno-sanitize-recover=all',prior/'station.cpp','-o',W/'station'],check=True)
 for g,cnt in [(0,0),(38392770298888319144034304,0),(77087845875720640266240000,15)]:
  v=add(14,g);assert v==(cnt,0);print('PASS full-span 14 chart',g,'single additions and compatible pairs',v)
 stat=[]
 for n,g in [(14,3627664633643778032271360),(14,4537238027789069218480128),(15,799904431797225674617490769056)]:
  H=mat(n,g);code,st=json.loads((P/f'{n}-{g}.json').read_text());op,perms=st[:2]
  pp=subprocess.run([W/'station',str(n),'17'],input=f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'.encode(),check=True,capture_output=True);ms=pp.stdout.decode().strip()
  if code is not None:
   subcodes(H,code);ms=' '.join(l for l in ms.split()if not any((int(l.split(':')[0])&s).bit_count()%2 for s in code))
  G=orb['loadgraph'](g,ms,n,props);H,B,L,U,*_=G;V=z['maps'](H,B,L,U,perms);mc=group(len(B),V);res=[]
  if op=='all':res=[orb['check'](G,None,st[2],mc)]
  else:
   assert op=='cover';m=st[2];ii=[i for i in range(n)if m>>i&1];assert len(ii)==2 and H[ii[0]][ii[1]]==-5;ban=set()
   for k,proof in st[3]:
    assert mc[k]not in ban;ban.add(mc[k]);cl=group(len(B),[v for v in V if v[k]==k]);res.append(orb['check'](G,k,proof,cl))
   assert {mc[i]for i,b in enumerate(B)if b&m==m}==ban
  print('PASS',n,g,len(B),len(res),sum(x[0]for x in res),min(x[1]for x in res));stat+=res
 print('PASS all six partial diagrams; prices/terms/columns/minimum gap',len(stat),sum(x[0]for x in stat),sum(x[2]for x in stat),min(x[1]for x in stat))
if __name__=='__main__':
 prior=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
 deep=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else P.parent/'2026-12-30-native-eighteen-span-fifteen'
 with tempfile.TemporaryDirectory()as w:main(Path(w),prior,deep)
