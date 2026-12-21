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
@cache
def row(k,t):
 if k in rows:assert t=='i';return a(k)
 if k in G:
  dep,tag=json.loads(k);assert dep=='unres' and tag[0]in('color','cone')and G[k][0]==t
  return comb([(f(v),a('atom'+j))for j,v in G[k][1].items()])
 assert t=='i'
 if k=='Hof014':return comb([(1,vec(N['G222'])),(-1,vec(N['G014']))])
 assert k=='127from016';return comb([(1,u('127')),(-1,u('016'))])
seen=set();proofs=[]
for r in D['checked']:
 assert r['rank']==40 and r['abs']==[];oo=r['obj'].split('+');assert oo==sorted(set(oo))and len(oo)==9 and set(oo)<=set(K)
 cc=tuple(sorted(set(K)-set(oo)));assert cc not in seen;seen.add(cc);terms=[(1,u(k))for k in oo];bb=f(r['bound']);assert bb>0;proofs.append((bb,cc))
 for t in 'ie':
  assert len(dict(r[t]))==len(r[t])
  for k,w in r[t]:
   w=f(w);assert t=='e'or w>0;terms.append((-w,row(k,t)))
 assert comb(terms)=={n-1:bb}
universe=set(itertools.combinations(K,3));others=sorted(universe-seen);assert others==list(map(tuple,D['open'])) and len(others)==15 and len(seen)==205
others=[z for z in others if not ('016'in z and '127'not in z)]
assert len(others)==14 and [z for z in others if '018'not in z]==[('024','026','230')]
print('205 positive original nine-type identities, smallest =',min(proofs),'\n15 passed that relaxation; 14 remain after 016 to 127 and at least three.\n',others)
