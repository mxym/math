"""Usage: python3 verify.py rank40.json.gz [public unrestricted color archive or certificates.json.gz]."""
import sys,hashlib,gzip,tarfile,itertools,json
from functools import cache
from fractions import Fraction as F
from pathlib import Path
def rd(p):return json.load(gzip.open(p))
src=Path(sys.argv[1]);assert hashlib.sha256(src.read_bytes()).hexdigest()=='2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4'
x=rd(src);K='016 018 020 024 026 121 125 127 226 228 230 337'.split();D=rd(Path(__file__).resolve().with_name('certificates.json.gz'));G=D['geometry'];rows=dict(x['ie']);N=x['native'];n=len(x['basis']);assert n==139
if len(sys.argv)>2:
 pp=Path(sys.argv[2])
 if tarfile.is_tarfile(pp):
  tf=tarfile.open(pp);mb=[m for m in tf if m.name.split('/')[-1]=='certificates.json.gz'];assert len(mb)==1;b=gzip.decompress(tf.extractfile(mb[0]).read())
 else:b=gzip.decompress(pp.read_bytes())
 assert hashlib.sha256(b).hexdigest()=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'
 bb={}
 for z in json.loads(b):
  for t in 'ie':
   for tag,v,w in z[t]:
    if tag[0] not in ('color','cone'):continue
    if t=='i':assert F(w)>0
    k=json.dumps(['unres',tag],separators=(',',':'));assert bb.setdefault(k,[t,v])==[t,v]
 assert all(bb[k]==val for k,val in G.items());print(len(G),'public neighborhood row recipes matched')
@cache
def f(t):return F(t)
def vec(v):return {j:q for j,s in enumerate(v) if (q:=f(s))}
def comb(l):
 d={}
 for c,v in l:
  for j,b in v.items():d[j]=d.get(j,0)+c*b
 return {j:b for j,b in d.items() if b}
@cache
def u(k):return comb([(50,vec(N['U'+k]))])
@cache
def a(k):return vec(rows[k])
def chk(r):
 ab=set(r['abs']);assert r['rank']==40 and ab<=set(K);terms=[(1,u(t))for t in r['obj'].split('+')];b=f(r['bound'])
 def rw(k,t):
  if k in rows:assert t=='i';return a(k)
  if k in G:
   dep,tag=json.loads(k);assert dep=='unres' and G[k][0]==t
   return comb([(f(v),a('atom'+j))for j,v in G[k][1].items()])
  if k.startswith('abs:'):assert t=='e' and k[4:]in ab;return u(k[4:])
  if k=='noZcap026':assert t=='e'and '337'in ab;return a('atom3703')
  assert t=='i'
  if k.startswith('no026:'):assert '026'in ab and k[6:]not in ('Theta','no-triangle-040');return vec(x['conditional-No026'][k[6:]])
  one={n-1:1}
  if k=='Fano4physical':
   assert ('026'in ab or {'125','121'}<=ab or '024'in ab)and ('127'in ab or '024'in ab)and ('230'in ab or '020'in ab)
   return comb([(4,one),(-1,vec(N['G014']))])
  if k=='Hof014':return comb([(1,vec(N['G222'])),(-1,vec(N['G014']))])
  if k=='127from016':return comb([(1,u('127')),(-1,u('016'))])
  k,h,i,j,l=k.split(':');assert k=='Rank40Fano';h,i,j,l=map(int,(h,i,j,l));assert h>=2 and 0<=i<3 and 0<=j<2 and 0<=l<2
  return comb([(h*(h+1)-2,one),(1-h,vec(N['G014']))]+[[(14,u('125')),(8,u('121'))],[(1,u('024'))],[(1,u('026'))]][i]+[[(1,u('127'))],[(1,u('024'))]][j]+[[(1,u('020'))],[(6,u('230'))]][l])
 for t in ('i','e'):
  for k,w in r[t]:
   w=f(w);assert t=='e'or w>0;terms.append((-w,rw(k,t)))
 assert comb(terms)=={n-1:b}
 return b
seen={};S=set(K)
for r in D['complements']:
 assert not r['abs'];z=r['obj'].split('+');assert len(z)==len(set(z))==9 and '018'in z;t=tuple(sorted(S-set(z)));assert len(t)==3 and t not in seen;seen[t]=chk(r)
assert set(seen)==set(itertools.combinations(sorted(S-{'018'}),3))
main=('024','026','230');assert seen.pop(main)==F(4725091,179407) and min(seen.values())==F(1248242,5693)
flo={}
for r in D['third18']:
 assert r['obj']=='018' and len(set(r['abs']))==9
 t=tuple(sorted(S-set(r['abs'])));assert t not in flo and '018'in t;flo[t]=chk(r)
assert len(flo)==10 and min(flo.values())==F(1127301,1808)
print('165/165 omitted triples checked; complement >=27 for 024/026/230 and >=220 for every other delete-three choice (among the other 11, assuming no 018).')
print('Ten exact support-wise true 018 floors; missing 3 earlier candidates were excluded at all ranks. Smallest exact bound',min(flo.values()),'=> 624 oriented. No new five-dimensional assumptions.')
print(sorted(flo.items()))
