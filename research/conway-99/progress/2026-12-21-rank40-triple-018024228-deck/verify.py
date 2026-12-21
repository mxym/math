"""Exact membership and dual replay, Python standard library. The optional argument is the public 120-coordinate joint input."""
import sys,itertools,hashlib,json,gzip
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).resolve().parent
def rd(n):return json.loads((p/n).read_text())
def dc(n):return json.loads(gzip.decompress(n.read_bytes()))
r=rd('upper.json'); raw=dc(p/'coordinate-rows.json.gz'); assert r['rank']==42 and r['obj']=='-228' and r['bound']=='-63'
# rank tag 42 was an inert run tag; no rank-dependent form or constraint below.
if len(sys.argv)>1:
 a=Path(sys.argv[1]);assert hashlib.sha256(a.read_bytes()).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686'
 z=dc(a);I=dict(z['ie']);assert all(I[k[4:]]==v for k,v in raw['i'].items());assert all(z['native'][k]==v for k,v in raw['n'].items())
C=[F(0)]*120
def ax(k,v):
 assert len(v)==len(C)
 for i,y in enumerate(v):C[i]+=F(k)*F(y)
for k,w in r['i']:assert F(w)>0;ax(w,raw['i'][k])
eq=dict(r['e']);assert eq.pop('affine')=='-63'
for k,w in eq.items():assert k.startswith('abs:') and k[4:]in r['abs'];ax(8*F(w),raw['n']['U'+k[4:]])
ax(-63,raw['n']['_o']);ax(8,raw['n']['U228']);assert not any(C)
print('13 nonnegative fixed-extension inequalities, 120 coordinates: actual 8U228 <=63.')
# Rebuild source rows with only the permitted 228 column reinserted.
ss=(p/'source.py').read_text().split('# Entries (matrix')[0];old='(2,26),(2,28),(2,30)';assert ss.count(old)==1
env={};exec(ss.replace(old,'(2,26),(2,30)'),env)
def rref(rows):
 B={}
 def reduce(v,add=False):
  v={s:F(k) for s,k in v.items()if k}
  while v:
   i=min(v);c=v[i]
   if i not in B:
    if add:B[i]={s:z/c for s,z in v.items()}
    return False
   for j,z in B[i].items():
    t=v.get(j,0)-c*z
    if t:v[j]=t
    else:v.pop(j,None)
  return True
 for rr in rows:reduce(rr,True)
 return reduce,len(B)
O=[((i,j),(-s*j%7,s*i%7)) for i,j in itertools.product(range(7),repeat=2)if (i*i+j*j)%7==1 for s in (1,-1)]
pts={h:list(env['pts'](h))for h in env['shifts']}
rows=[env['row'](o,h,ij,pts[h])for o in O for h in pts for ij in env['pairs']]
assert len(rows)==640;R,rank=rref(rows);assert rank==30
grp=defaultdict(set)
for rr in rows:
 for a,t,s in rr:grp[a,t].add((a,t,s))
grp={s:sorted(v)for s,v in grp.items()}
B18=[[7,-7,0],[0,0,-7],[7,-7,-7]]
B24=[[0,0,-34],[127,161,-161],[161,127,-161]]
B35=[[0,0,22],[-13,-35,35],[-35,-13,35]]
B32=[[0,0,206],[67,-139,139],[-139,67,139]]
Y=grp[2,28];assert len(Y)==4
for sk,den,m,s in [((0,18),96,B18,1),((0,24),192,B24,1),((3,35),32,B35,2),((2,32),16,B32,2)]:
 G=grp[sk];assert len(G)==4
 for i,coeff in enumerate(m,1):
  v=defaultdict(int);v[G[i]]+=den*s;v[G[0]]-=den*s
  for j,h in enumerate(coeff,1):v[Y[j]]-=2*h;v[Y[0]]+=2*h
  assert R(v),(sk,i)
Ylab=[y[-1]for y in Y];v=grp[0,24]
assert grp[3,35]==[(3,35,g[-1]) for g in v] and grp[2,32]==[(2,32,g[-1])for g in v]
assert [Ylab.index(env['anti'](tuple(3*z%7 for z in t[-1])) ) for t in v]==[0,3,1,2]
print('640 actual quadratics, rank 30; all 12 signed/projective residue identities and common scalar transport pass.')
keys,rows,unit=rd('short.json');P={(0,18),(0,24),(2,28)};out=set(map(tuple,unit))-P
q=[[ (tuple(s),v) for s,v in zip(keys,row)if tuple(s)not in out] for row in rows]
R,k=rref(dict(v)for v in q);assert k==9
O=(0,0);U=(1,23);M=(2,22);W=(2,28);A=(0,14);N=(0,18);D=(0,24);S=(3,35)
a=[
 {N:6,O:-93,A:-2,U:-2,M:-5,W:-3},
 {(2,34):1,O:-1080,A:-14,U:9,M:42,W:24},
 {D:6,S:-6,O:-45,A:-1,M:-34,U:-13,W:-3},
 {(2,32):2,O:-765,A:-15,M:-6,U:-7,W:-11},
]
assert all(R(v)for v in a)
print('9 universal short-shell identities; four consequences exact.')
# Check the pointwise hull once lower and upper bound for W have been proved.
hull=[(w,m,t,(291+5*m+2*t+3*w)//6)for w in range(1,8)for m in range(5)for t in range(22) if 42*m+9*t+24*w<=189 and (291+5*m+2*t+3*w)%6==0]
print('Actual allowed local (w,M,T,n) arithmetic rows:',len(hull),'; minima/maxima n',min(z[3]for z in hull),max(z[3]for z in hull));print('M by w:',[(w,sorted({z[1]for z in hull if z[0]==w}))for w in range(1,8)])
