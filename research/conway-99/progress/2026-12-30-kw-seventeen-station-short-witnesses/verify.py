"""Only exact integer and rational arithmetic; no search for a floating price."""
from pathlib import Path
import os,tempfile,subprocess,sys,json,base64,zlib,runpy
P=Path(__file__).resolve().parent
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def short(g,marked,fields,pr,prop,price):
 B,L,U=map(list,zip(*(list(map(int,w.split(':')))for w in marked.split())))
 H,B0,_,Y,V,E,D=prop(g,B,17);assert B==B0
 raw=[[22 if i==j else 1 if H[i][j]<0 else 8 for j in range(17)]+[22]for i in range(17)]+[[22]*17+[99]]
 ld={b:i for i,b in enumerate(B)};eligible=[i for i,e in enumerate(E)if e==28*D or e<19*D]
 for c in fields:
  assert len(c)==18 and all(type(t)==int for t in c);p=[dot(v,c)for v in raw];w=dot(c,p);q,r=divmod(p[-1],11);assert r==0 and(q,w)in((0,28),(2,36))
  v=[(1<<j,a)for j,a in enumerate(c[:17])if a]
  def val(b):return c[-1]+sum(a for m,a in v if b&m)
  keep=[]
  for i in eligible:
   b=B[i];x=val(b);bad=False
   for t in (-2,-1,1,2):
    s=w+23*t*t+2*t*(7*x-2*q);bad|=(s<11*abs(q-t))or(q==t and 0<s<28)
   if bad:continue
   if q==0 and abs(x)==2 and E[i]!=28*D:continue
   if q==2 and x==-2 and E[i]!=28*D:
    sig=[p[j]+7*((b>>j)&1)-4 for j in range(17)]
    if not all(a in(-3,4)for a in sig):continue
    mb=sum(1<<j for j,a in enumerate(sig)if a==-3);k=ld.get(mb)
    if k is None or b&mb or(i==k and U[i]<2)or E[k]!=E[i]or val(mb)!=-2 or dot(Y[k],V[i])!=20*D-E[i]:continue
   keep.append(i)
  eligible=keep
 marked=' '.join(f'{B[i]}:{L[i]}:{U[i]}'for i in eligible)
 cost,terms=pr;A=price(g,marked,terms,17);assert cost==A[1]and cost>0;return len(fields),*A
def main(basic,deep,source,root):
 src=runpy.run_path(str(source/'verify.py'));props=runpy.run_path(str(deep/'projection.py'))['props'];ids={int(g)for a in basic.glob('record-*.txt')for g,t,p in json.loads(zlib.decompress(base64.b64decode(a.read_bytes())))if t==2};ids-={int(f.stem[6:])for f in root.glob('board-*.txt')};assert len(ids)==14
 A=json.loads((P/'witnesses.json').read_bytes());assert set(map(int,A))<=ids and len(A)==12
 with tempfile.TemporaryDirectory()as td:
  exe=Path(td)/'station';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-fsanitize=shift,signed-integer-overflow','-fno-sanitize-recover=all',basic/'station.cpp','-o',exe],check=True);stats=[]
  for x,(fields,pr)in A.items():
   g=int(x);m=subprocess.run([exe,'1'],input=src['fmt'](g).encode(),capture_output=True,check=True).stdout.decode().strip();v=short(g,m,fields,pr,props,src['check']);stats.append(v);print('PASS',x,*v,flush=True)
  print('PASS boards/fields/price terms/min gap/columns',len(A),sum(t[0]for t in stats),sum(t[1]for t in stats),min(t[2]for t in stats),sum(t[3]for t in stats));print('sole further necessary kw encodings:',sorted(ids-set(map(int,A))))
if __name__=='__main__':
 names=('native-seventeen-full-stations','native-eighteen-span-fifteen','native-nineteen-span-fifteen','native-seventeen-rooted-stations')
 paths=[Path(v).resolve()for v in sys.argv[1:]]if len(sys.argv)>1 else [P.parent/('2026-12-30-'+n)for n in names];main(*paths)

