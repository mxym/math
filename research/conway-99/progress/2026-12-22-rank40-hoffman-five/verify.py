"""Usage: python3 verify.py rank40.json.gz allrank-trip-joint-reduced.json.gz [unrestricted color archive]."""
import sys,hashlib,gzip,tarfile,itertools,json
from functools import cache
from fractions import Fraction as F
from pathlib import Path
def rd(p):return json.load(gzip.open(p))
src=Path(sys.argv[1]);assert hashlib.sha256(src.read_bytes()).hexdigest()=='2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4'
x=rd(src);K='016 018 020 024 026 121 125 127 226 228 230 337'.split();D=rd(Path(__file__).resolve().with_name('certificates.json.gz'));G=D['geometry'];rows=dict(x['ie']);N=x['native'];n=len(x['basis']);assert n==139
if len(sys.argv)>3:
 pp=Path(sys.argv[3])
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

p=Path(sys.argv[2]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686'
Y=rd(p);yn=Y['native'];yr=dict(Y['ie']);n0=len(Y['basis']);assert n0==120
standard={'020','024','228','230','337'};pure=set(K)-{'018','125','127'};assert standard<=pure
for ix,r in enumerate(D['rec']):
 assert len(D['rec'])==4 and r['rank']==40
 absent=set(r['abs']);assert absent==(pure if ix==1 else standard)
 b=f(r['bound']);assert b==[F(216,19),-F(66406103,1772266),F(2096008433,660009276),F(2889,230)][ix]
 if ix<2:
  sn=1 if ix==0 else -1;terms=[(sn,vec(yn['W222'])),(-b,vec(yn['_o']))];assert r['obj']==('222' if sn==1 else '-222')
  for k,h in r['i']:
   h=f(h);assert h>0 and k.startswith('fix:');terms.append((-h,vec(yr[k[4:]])))
  for k,h in r['e']:
   h=f(h)
   if k=='affine':assert h==b;continue
   assert k.startswith('abs:')and k[4:]in absent;terms.append((-8*h,vec(yn['U'+k[4:]])))
  assert not comb(terms)
  if ix==0:
   vals={k[4:]:-152*f(v)for k,v in r['e']if k.startswith('abs:')}
   assert vals=={'020':16,'024':3,'228':3,'230':6,'337':2}
 else:
  assert r['obj']==('C222' if ix==2 else '222')
  terms=[(1,vec(N['C222' if ix==2 else 'G222']))]
  for t in 'ie':
   for k,h in r[t]:
    h=f(h);assert t=='e'or h>0
    if k in rows:assert t=='i';v=a(k)
    elif k.startswith('abs:'):assert t=='e'and k[4:]in absent;v=u(k[4:])
    elif k=='noZcap026':assert t=='e'and '337'in absent;v=a('atom3703')
    else:
     dep,tag=json.loads(k);assert dep=='unres' and tag[0]in ('color','cone')and G[k][0]==t
     v=comb([(f(z),a('atom'+i))for i,z in G[k][1].items()])
    terms.append((-h,v))
  assert comb(terms)=={n-1:b}
print('Per-H unconditioned: 152M+16N020+3N024+3N228+6N230+2N337 >= 1728; on 018/125/127 also M<=37.')
print('Rank40, no 020/024/228/230/337: original-native C222 >= 4 and all G222 >= 13. G222 includes native C222. Sum M = G222 + 49 C222 >= 600.')

# Independent check of the finite normalization. A nonsplit four-space is a
# hyperbolic plane plus an anisotropic plane; 3 is a nonsquare modulo 7.
def Q(v):
    x, y, z, w = v
    return (x*y + z*z - 3*w*w) % 7

def pair(v, u):
    x, y, z, w = v
    a, b, c, d = u
    return (x*b + y*a + 2*z*c - 6*w*d) % 7

V = list(itertools.product(range(7), repeat=4))
H = [v for v in V if next((x for x in v if x), 0) == 1 and Q(v) == 0]
assert len(H) == 50
for v in V:
    observed = sum(pair(v, h) == 0 for h in H)
    assert observed == (50 if not any(v) else 1 if Q(v) == 0 else 8)
print('Finite rank-40 check: all 2401 classes have the required 50/1/8 eligible-line counts.')
